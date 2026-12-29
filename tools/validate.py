"""Check candidacy evidence and links against a local election snapshot."""

import argparse
import json
from collections import Counter
from datetime import date
from pathlib import Path

from jsonschema import Draft202012Validator, FormatChecker


ROOT = Path(__file__).resolve().parents[1]
SCHEMA = json.loads((ROOT / 'candidacies.schema.json').read_text(encoding='utf-8'))
VALIDATOR = Draft202012Validator(SCHEMA, format_checker=FormatChecker())
LV_EXCLUSIONS = {
    ('lv:election:parliament:2010', 13, '4'): 9,
    ('lv:election:parliament:2022', 9, '3'): 7,
    ('lv:election:parliament:2022', 9, '4'): 14,
    ('lv:election:parliament:2022', 17, '1'): 11,
}
CANDIDATE_LISTS = {
    'ee:election:municipal:2013': 'https://www.valimised.ee/sites/default/files/2023-05/KOV_2013_CANDIDATE_LIST.csv',
    'ee:election:municipal:2021': 'https://opendata.valimised.ee/api/KOV_2021/ELECTION_CANDIDATES.xml',
    'ee:election:municipal:2025': 'https://opendata.valimised.ee/api/KOV_2025/ELECTION_CANDIDATES.xml',
    'ee:election:european-parliament:2024': 'https://opendata.valimised.ee/api/EP_2024/ELECTION_CANDIDATES.xml',
}


def load(path):
    def unique(pairs):
        obj = dict(pairs)
        if len(obj) != len(pairs):
            raise ValueError('Duplicate JSON key')
        return obj

    return json.loads(path.read_text(encoding='utf-8'), object_pairs_hook=unique)


def validate(data, elections):
    if not VALIDATOR.is_valid(data):
        raise ValueError('Invalid candidacy snapshot')
    prefix = data['country_code'] + ':'
    if elections['country_code'] != data['country_code']:
        raise ValueError('Country mismatch')
    sources = set(data['sources'])
    candidacy_ids = {key.split(':')[-1] for key in data['candidacies']}
    seen = set()
    ballot_numbers = set()
    list_rows = set()
    counts = Counter()
    winners = Counter()
    mandates = Counter()
    outcomes = Counter()
    group_votes = {}
    for key, row in data['candidacies'].items():
        eid = row['election_id']
        if not key.startswith(prefix) or not eid.startswith(prefix) or eid not in elections['elections']:
            raise ValueError('Invalid candidacy or election link')
        if row['source'] not in sources or ('elected_source' in row and row['elected_source'] not in sources):
            raise ValueError('Unlisted candidacy evidence')
        for flag in row.get('flags', []):
            if flag['source'] not in sources or date.fromisoformat(flag['checked_on']) > date.today():
                raise ValueError('Invalid flag evidence or date')
            if 'field' in flag and flag['field'] not in row:
                raise ValueError('Flag refers to a missing field')
        election = elections['elections'][eid]
        counts[eid] += 1
        if 'candidates' in election and counts[eid] > election['candidates']:
            raise ValueError('Published candidate count exceeded')
        if 'person_id' in row:
            if row['person_id'] in candidacy_ids:
                raise ValueError('Person and candidacy UUIDs must be separate')
            identity = (eid, row['person_id'])
            if identity in seen:
                raise ValueError('Duplicate person in election')
            seen.add(identity)
        if 'candidate_list_row' in row:
            position = row['candidate_list_row']
            if CANDIDATE_LISTS.get(eid) != row['source'] or position > election.get('candidates', 0):
                raise ValueError('Invalid candidate list source or row')
            if (eid, position) in list_rows:
                raise ValueError('Duplicate candidate list row')
            list_rows.add((eid, position))
            continue
        code = row['district_code']
        council_code = row.get('council_code')
        local = election.get('municipal')
        if local is not None:
            council = local.get('councils', {}).get(council_code)
            if not council or code not in council['district_candidates']:
                raise ValueError('Unknown council or local district')
            results = local.get('results', {})
            district = {'candidates': council['district_candidates'][code]}
            seat_scope, seat_limit = (eid, council_code), council['seats']
        else:
            if council_code or code not in election.get('districts', {}):
                raise ValueError('Unknown district for election')
            results = election.get('results', {})
            district = election['districts'][code]
            seat_scope, seat_limit = (eid, code), district.get('elected_candidates')
        number_scope = council_code
        if eid in ('fi:election:parliament:2003', 'fi:election:parliament:2007', 'fi:election:parliament:2011',
                   'fi:election:parliament:2015', 'fi:election:parliament:2019', 'fi:election:parliament:2023'):
            # Ballot numbers restart at 2 in each constituency without gaps.
            number_scope = code
            ballot = row.get('ballot_number', '')
            if (not ballot.isdecimal() or ballot.startswith('0')
                    or not 2 <= int(ballot) <= district.get('candidates', 0) + 1):
                raise ValueError('Invalid Finnish constituency ballot number')
        if 'party_id' in row:
            group = results.get('parties', {}).get(row['party_id'])
        elif 'alliance' in row:
            group = results.get('alliances')
        elif 'other_list_name' in row:
            matches = [r for r in results.get('other_lists', []) if r['name'] == row['other_list_name']]
            if len(matches) > 1 and eid == 'fi:election:parliament:2019':
                matches = [g for g in matches if g.get('district_candidates', {}).get(code, 0)]
            group = matches[0] if len(matches) == 1 else None
        else:
            group = results.get('independents')
        if group is None:
            raise ValueError('Unknown or ambiguous electoral list')
        if eid in ('lv:election:parliament:2010', 'lv:election:parliament:2011', 'lv:election:parliament:2014',
                   'lv:election:parliament:2018', 'lv:election:parliament:2022', 'lv:election:parliament:2026'):
            # CVK kept the original positions after exclusions.
            excluded = LV_EXCLUSIONS.get((eid, group.get('list_number'), code))
            limit = group.get('district_candidates', {}).get(code, 0) + (excluded is not None)
            ballot = row.get('ballot_number', '0')
            if ('other_list_name' not in row or ballot.startswith('0')
                    or int(ballot) == excluded or int(ballot) > limit):
                raise ValueError('Invalid Latvian district list position')
            number_scope = (code, row['other_list_name'])
        if 'ballot_number' in row:
            number = (eid, number_scope, row['ballot_number'])
            if number in ballot_numbers:
                raise ValueError('Duplicate ballot number in election')
            ballot_numbers.add(number)
        group_key = (eid, row.get('party_id'), row.get('other_list_name'),
                     row.get('alliance'), group.get('list_number'))
        if 'elected' in row:
            outcomes[eid] += 1
        if row.get('elected'):
            for bucket, limit in [(eid, election['seats']), (group_key, group['seats']),
                                  (seat_scope, seat_limit),
                                  ((group_key, code), group.get('district_seats', {}).get(code))]:
                winners[bucket] += 1
                if limit is not None and winners[bucket] > limit:
                    raise ValueError('Elected candidates exceed published total')
            types = election.get('mandates_by_type', {})
            kind = row.get('mandate_type')
            if types or kind:
                mandates[eid, kind] += 1
                if mandates[eid, kind] > types.get(kind, 0):
                    raise ValueError('Missing or inconsistent mandate type')
        for bucket, limit in [((eid, council_code, code), district.get('candidates')),
                              (group_key, group.get('candidates')),
                              ((group_key, code), group.get('district_candidates', {}).get(code))]:
            counts[bucket] += 1
            if limit is not None and counts[bucket] > limit:
                raise ValueError('Published candidate count exceeded')
        if 'votes' in row:
            if not row.get('independent') and election.get('list_vote_target') == 'list':
                raise ValueError('List-only ballots have no individual vote counts')
            for scope, limit in [(None, group['votes']), (code, group.get('district_votes', {}).get(code))]:
                if limit is not None:
                    bucket = (group_key, scope)
                    group_votes[bucket] = group_votes.get(bucket, 0) + row['votes']
                    if group_votes[bucket] > limit:
                        raise ValueError('Candidate votes exceed group total')
    for eid, count in outcomes.items():
        election = elections['elections'][eid]
        if count == election.get('candidates') and winners[eid] != election['seats']:
            raise ValueError('Complete outcomes must account for every seat')


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('snapshot', type=Path)
    parser.add_argument('elections', type=Path)
    args = parser.parse_args()
    validate(load(args.snapshot), load(args.elections))
