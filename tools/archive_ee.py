"""Stage Estonian parliamentary results for private identity review, not publication."""

import argparse
from collections import Counter
from datetime import date
import html
import json
from pathlib import Path
import re
import sys
from time import sleep
from urllib.request import urlopen
from uuid import uuid4

sys.path.insert(0, str(Path(__file__).resolve().parent))
from validate import ROOT, load, validate


SOURCES = {
    2019: 'https://rk2019.valimised.ee/et/voting-result/district-{}-voting-result.html',
    2015: 'https://rk2015.vvk.ee/detailed-{}.html',
    2011: 'https://www.vvk.ee/varasemad/rk2011/election_result_di_{}.html',
}
LIMIT = 4_000_000


def text(markup):
    return ' '.join(html.unescape(re.sub('<[^>]+>', ' ', markup)).split())


def district(raw, year, code, election, source):
    if len(raw) > LIMIT:
        raise ValueError('Oversized results')
    page = raw.decode('utf-8')
    parties = election['results']['parties']
    labels = {p['name'].casefold(): key for key, p in parties.items()}
    found = set()
    marker = {2019: 'table details ', 2015: 'mandates detailed-party', 2011: 'dataTable'}[year]
    for match in re.finditer(r'<table\b[^>]*>.*?</table>', page, re.S | re.I):
        table = match.group()
        if 'class="' + marker not in table.split('>', 1)[0]:
            continue
        rows = [[text(c) for c in re.findall(r'<t[hd]\b[^>]*>(.*?)</t[hd]>', r, re.S | re.I)]
                for r in re.findall(r'<tr\b[^>]*>(.*?)</tr>', table, re.S | re.I)]
        if year == 2019:
            if rows[0][:3] != ['Reg nr', 'Kandidaadi nimi', 'Hääli kokku']:
                continue
            prefix = page[max(0, match.start() - 512):match.start()]
            label = text(re.findall(r'<p\b[^>]*>([^<>]+)</p>', prefix, re.S)[-1])
        elif year == 2015:
            label, = rows.pop(0)
            if rows[0][:4] != ['Jrk nr', 'Reg nr', 'Kandidaat', 'Kokku']:
                raise ValueError('Unexpected 2015 header')
        else:
            if rows[0][1] != 'Hääli':
                continue
            label = rows[0][0]
        label = label.casefold()
        if label in ('üksikkandidaat', 'üksikkandidaadid'):
            party = None
        elif label in labels:
            party = labels[label]
        else:
            raise ValueError('Unknown group label')
        if party in found:
            raise ValueError('Duplicate group')
        found.add(party)
        start = 0 if year == 2019 else 1
        for cells in rows[1:]:
            if cells[0].casefold().startswith('nimekiri kokku'):
                continue
            number, name, count = cells[start:start + 3]
            if year == 2011:
                count = count.removesuffix(' =')
            if (not re.fullmatch('[1-9][0-9]{0,3}', number) or not re.fullmatch('[0-9]+(?: [0-9]{3})*', count)
                    or not name or not name[0].isalpha() or not all(c.isalpha() or c in " -’'.‐‑" for c in name)):
                raise ValueError('Unexpected result field')
            group = {'party_id': party} if party else {'independent': True}
            yield dict(election_id=f'ee:election:parliament:{year}', district_code=code, ballot_number=number,
                       ballot_name=name, votes=int(count.replace(' ', '')), source=source, **group)
    if not found:
        raise ValueError('No result groups')


def fetch(source):
    with urlopen(source, timeout=30) as response:
        if response.url != source:
            raise ValueError('Unexpected redirect')
        return response.read(LIMIT + 1)


def collect(year, elections, read=fetch):
    eid = f'ee:election:parliament:{year}'
    election = elections['elections'][eid]
    records, sources = {}, []
    for code in election['districts']:
        source = SOURCES[year].format(int(code) + (5375 if year == 2011 else 0))
        if sources and read is fetch:
            sleep(1)
        sources.append(source)
        for row in district(read(source), year, code, election, source):
            number = row['ballot_number']
            if number in records:
                raise ValueError('Duplicate ballot number')
            records[number] = row
    if len(records) != election['candidates'] or sum(r['votes'] for r in records.values()) != election['valid_ballots']:
        raise ValueError('Incomplete results')
    # Validate district and list limits using disposable, unlinked placeholders only in memory.
    check = {f'ee:candidacy:{uuid4()}': dict(row, person_id=str(uuid4())) for row in records.values()}
    meta = dict(country_code='ee', retrieved_on=date.today().isoformat(), sources=sources)
    validate(dict(meta, candidacies=check), elections)
    return dict(meta, pending=records)


def stage(data, path):
    parent = path.parent
    if (parent.is_symlink() or parent.stat().st_mode & 0o077 or path.is_symlink()
            or any((p / '.git').exists() for p in (parent.resolve(), *parent.resolve().parents))):
        raise ValueError('Unsafe review destination')
    if path.exists():
        if path.stat().st_mode & 0o077:
            raise ValueError('Unsafe file permissions')
        previous = load(path)
        if previous != {**data, 'retrieved_on': previous['retrieved_on']}:
            raise ValueError('Review changes privately')
    else:
        with path.open('x', encoding='utf-8') as f:
            path.chmod(0o600)
            json.dump(data, f, ensure_ascii=False, indent=2)
            f.write('\n')
    rows = data['pending'].values()
    return dict(candidacies=len(rows), votes=sum(r['votes'] for r in rows),
                district_candidates=dict(Counter(r['district_code'] for r in rows)))


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('year', type=int, choices=SOURCES)
    parser.add_argument('directory', type=Path)
    args = parser.parse_args()
    try:
        result = collect(args.year, load(ROOT.parent / 'elections/data/ee.json'))
        print(json.dumps(stage(result, args.directory / f'rk{args.year}-pending.json')))
    except (OSError, ValueError, IndexError, TypeError, KeyError) as error:
        sys.exit(f'Archive check failed ({type(error).__name__}); no existing files replaced.')
