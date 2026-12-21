"""Stage Estonian parliamentary results for private identity review, not publication."""

import argparse
from collections import Counter
from datetime import date
from hashlib import sha256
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
    2007: 'https://www.vvk.ee/varasemad/r07/tulemus/{}0000.html',
    2003: 'https://www.vvk.ee/varasemad/r03/tulemus/{}0000.html',
    1999: 'https://www.vvk.ee/varasemad/r99/htl_{}0000.stm',
    1995: 'https://www.vvk.ee/varasemad/r95/htl_{}0000.stm',
    1992: 'https://www.vvk.ee/varasemad/r92/htl_{}0000.stm',
}
REPORT = 'https://www.valimised.ee/sites/default/files/uploads/misc/Valimised_Eestis_1992-2015.pdf'
LISTS_1992 = {
    'Halastus': 'Halastus', 'EEttevE': 'Eesti Ettevõtjate Erakond', 'Mõõduk': 'VL Mõõdukad', 'Isamaa': 'VL Isamaa',
    'EPL': 'Eesti Pensionäride Liit', 'VasakV': 'Vasakvõimalus', 'EInvaLiit': 'Eesti Invaühingute Liit',
    'Demokr': 'VL Demokraadid', 'ÕRRE': 'Õigusvastaselt Represseeritute Rahvuslik Erakond',
    'KindKo': 'VL Kindel Kodu', 'RahvaR': 'VL Rahvarinne', 'Rohel': 'VL Rohelised',
    'ERSP': 'Eesti Rahvusliku Sõltumatuse Partei', 'EKodan': 'VL Eesti Kodanik', 'LoodusP': 'Loodusseaduse Partei',
    'SõlKun': 'VL Sõltumatud Kuningriiklased', 'PõllumK': 'Põllumeeste Kogu',
}
# The 1995 archive uses short labels. Each expansion was checked against all 11 district vote totals.
LISTS_1995 = {
    'Mõõdukad': 'VL Mõõdukad', 'Parem': 'Parempoolsed', 'KMÜ': 'VL Koonderakond ja Maarahva Ühendus',
    'Kesk': 'Keskerakond', 'Õiglus': 'VL Õiglus', 'ETRE': 'Eesti Talurahva Erakond',
    'ERKL': 'Eesti Rahvuslaste Keskliit', 'TEE': 'Tuleviku Eesti Erakond', 'I\\ERSP': 'VL Isamaa ja ERSP Liit',
    'Metsa': 'Metsaerakond', 'MKOE': 'VL Meie Kodu On Eestimaa', 'EDL': 'Eesti Demokraatlik Liit',
    'Sinine': 'Eesti Sinine Erakond', 'Reform': 'Eesti Reformierakond', 'PE\\EK': 'VL Parem Eesti/Eesti Kodanik',
    'KunRoh': 'VL Neljas Jõud',
}
LIMIT = 4_000_000


def text(markup):
    return ' '.join(html.unescape(re.sub('<[^>]+>', ' ', markup)).split())


def district_url(year, code):
    n = int(code)
    if year == 2011:
        n += 5375
    elif year <= 2007:
        tallinn = 4 if year == 1992 else 3
        if n <= tallinn:
            n = 100 + (2 * n - 1 if year == 1999 else n)
        else:
            n = 100 * (n - tallinn + 1)
    return SOURCES[year].format(n)


def tables(page, year):
    if year <= 2007:
        label, rows = None, []
        for tr in re.findall(r'<tr\b[^>]*>(.*?)</tr>', page, re.S | re.I):
            cells = [text(c) for c in re.findall(r'<td\b[^>]*>(.*?)</td>', tr, re.S | re.I)]
            if len(cells) > 1 and cells[1] == 'I':
                if label is not None:
                    yield label, rows
                label, rows = cells[0], []
            elif len(cells) > 5 and cells[3] == ':':
                if not label or not cells[0].endswith('nr.') or cells[5] != '=':
                    raise ValueError('Unexpected archive result layout')
                rows.append([cells[1], cells[2], cells[4]])
        if label is not None:
            yield label, rows
        return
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
        start = 0 if year == 2019 else 1
        yield label, [c[start:start + 3] for c in rows[1:] if not c[0].casefold().startswith('nimekiri kokku')]


def district(raw, year, code, election, source):
    if len(raw) > LIMIT:
        raise ValueError('Oversized results')
    page = raw.decode('utf-8' if year >= 2007 else 'latin1')
    labels = {p['name'].casefold(): key for key, p in election['results']['parties'].items()}
    other = {1992: LISTS_1992, 1995: LISTS_1995}.get(year, {})
    found = set()
    for label, rows in tables(page, year):
        if label.casefold() in ('üksikkandidaat', 'üksikkandidaadid'):
            group = {'independent': True}
        elif label.casefold() in labels:
            group = {'party_id': labels[label.casefold()]}
        elif label in other:
            group = {'other_list_name': other[label]}
        else:
            raise ValueError('Unknown group label')
        key = tuple(group.items())
        if key in found:
            raise ValueError('Duplicate group')
        found.add(key)
        for number, name, count in rows:
            if year == 2011:
                count = count.removesuffix(' =')
            if (not re.fullmatch('[1-9][0-9]{0,3}', number) or not re.fullmatch('[0-9]+(?: [0-9]{3})*', count)
                    or not name or not name[0].isalpha() or not all(c.isalpha() or c in " -’'.‐‑" for c in name)):
                raise ValueError('Unexpected result field')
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
        source = district_url(year, code)
        if sources and read is fetch:
            sleep(1)
        sources.append(source)
        raw = read(source)
        if year == 1992 and code == '12' and sha256(raw).hexdigest() != '81bde1dd4a22f23705c6dd6e09298cec70223f48e9d5436ea4182eab6ae2c167':
            raise ValueError('Recheck 1992 independents against report p. 38')
        for row in district(raw, year, code, election, source):
            number = row['ballot_number']
            if number in records:
                raise ValueError('Duplicate ballot number')
            records[number] = row
    expected = election['candidates']
    review = {}
    if year == 1992 and expected == 628:
        # Only this district's extra row is absent from the 25 independents on report p. 38.
        extra, = [n for n, r in records.items() if r.get('independent') and r['district_code'] == '12' and r['votes'] == 0]
        del records[extra]
        sources.append(REPORT + '#page=38')
        review['excluded'] = 1
    if year == 1999 and expected == 1885:
        party = 'ee:reg:80040344'
        size = sum(r.get('party_id') == party for r in records.values())
        if size != 166 or election['results']['parties'][party]['candidates'] != 167:
            raise ValueError('Review 1999 list coverage')
        expected -= 1
        sources.append(REPORT + '#page=50')
        review['shortfall'] = 1
    if len(records) != expected or sum(r['votes'] for r in records.values()) != election['valid_ballots']:
        raise ValueError('Incomplete results')
    # Validate district and list limits using disposable, unlinked placeholders only in memory.
    check = {f'ee:candidacy:{uuid4()}': dict(row, person_id=str(uuid4())) for row in records.values()}
    meta = dict(country_code='ee', retrieved_on=date.today().isoformat(), sources=sources)
    validate(dict(meta, candidacies=check), elections)
    return dict(meta, pending=records, **review)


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
                district_candidates=dict(Counter(r['district_code'] for r in rows)),
                **{k: data[k] for k in ('excluded', 'shortfall') if k in data})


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
