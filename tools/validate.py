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
FI_WORKBOOKS = {
    'fi:election:european-parliament:1999': ('https://stat.fi/tk/he/vaalit/vaalit99euro/vaalit1999eur_aanisuuruusj.xls', 13, 152),
    'fi:election:parliament:1995': ('https://stat.fi/tk/he/vaalit/vaalit95/risvaa.xls', 15, 2825),
    'fi:election:parliament:1999': ('https://stat.fi/tk/he/vaalit/vaalit99/ehdokas.xls', 16, 3086),
}
DISTRICT_DECLARATIONS = {
    'be:election:european-parliament:1994': 'https://www.crisp.be/fr/index.php?controller=attachment&id_attachment=3892',
    'be:election:european-parliament:1999': 'https://www.dekamer.be/FLWB/PDF/50/0013/50K0013001.pdf',
    'it:election:european-parliament:1994': 'https://www.gazzettaufficiale.it/eli/id/1994/07/18/094A4660/sg',
    'it:election:european-parliament:1999': 'https://www.gazzettaufficiale.it/eli/gu/1999/07/16/165/sg/pdf',
    'it:election:european-parliament:2004': 'https://www.gazzettaufficiale.it/eli/gu/2004/07/16/165/sg/pdf',
    'it:election:european-parliament:2009': 'https://www.gazzettaufficiale.it/eli/gu/2009/07/10/158/sg/pdf',
    'it:election:european-parliament:2014': 'https://www.gazzettaufficiale.it/eli/gu/2014/06/19/140/sg/pdf',
    'it:election:european-parliament:2019': 'https://www.gazzettaufficiale.it/eli/gu/2019/06/25/147/sg/pdf',
    'it:election:european-parliament:2024': 'https://www.gazzettaufficiale.it/eli/gu/2024/07/06/157/sg/pdf',
}
NATIONAL_DECLARATIONS = {
    'gr:election:european-parliament:1994': 'https://ikarianews.gr/archives/47573',
    'gr:election:european-parliament:1999': 'https://ikarianews.gr/archives/47561',
    'pt:election:european-parliament:1994': 'https://www.cne.pt/sites/default/files/dl/resultados_pe_1994.pdf',
    'pt:election:european-parliament:1999': 'https://www.cne.pt/sites/default/files/dl/resultados_pe_1999.pdf',
    'ro:election:european-parliament:2009': 'https://www.ilegis.ro/oficiale/index/act/106941',
    'ro:election:european-parliament:2014': 'https://www.ilegis.ro/oficiale/index/act/158680',
}
EP_PREFERENCES = {
    'at:election:european-parliament:1996': 1,
    'at:election:european-parliament:1999': 1,
    'at:election:european-parliament:2004': 1,
    'at:election:european-parliament:2009': 1,
    'at:election:european-parliament:2014': 1,
    'at:election:european-parliament:2019': 1,
    'at:election:european-parliament:2024': 1,
    'bg:election:european-parliament:2009': 1,
    'bg:election:european-parliament:2014': 1,
    'bg:election:european-parliament:2019': 1,
    'bg:election:european-parliament:2024': 1,
    'cy:election:european-parliament:2004': 2,
    'cy:election:european-parliament:2009': 2,
    'cy:election:european-parliament:2014': 2,
    'cy:election:european-parliament:2019': 2,
    'cy:election:european-parliament:2024': 2,
    'cz:election:european-parliament:2004': 2,
    'cz:election:european-parliament:2009': 2,
    'cz:election:european-parliament:2014': 2,
    'cz:election:european-parliament:2019': 2,
    'cz:election:european-parliament:2024': 2,
    'dk:election:european-parliament:1994': 1,
    'dk:election:european-parliament:1999': 1,
    'dk:election:european-parliament:2004': 1,
    'dk:election:european-parliament:2009': 1,
    'dk:election:european-parliament:2014': 1,
    'dk:election:european-parliament:2019': 1,
    'dk:election:european-parliament:2024': 1,
    'es:election:european-parliament:1994': 0,
    'es:election:european-parliament:1999': 0,
    'es:election:european-parliament:2004': 0,
    'es:election:european-parliament:2009': 0,
    'es:election:european-parliament:2014': 0,
    'es:election:european-parliament:2019': 0,
    'es:election:european-parliament:2024': 0,
    'fr:election:european-parliament:1994': 0,
    'fr:election:european-parliament:1999': 0,
    'fr:election:european-parliament:2004': 0,
    'fr:election:european-parliament:2009': 0,
    'fr:election:european-parliament:2014': 0,
    'fr:election:european-parliament:2019': 0,
    'fr:election:european-parliament:2024': 0,
    'gr:election:european-parliament:2004': 0,
    'gr:election:european-parliament:2009': 0,
    'gr:election:european-parliament:2014': 4,
    'gr:election:european-parliament:2019': 4,
    'gr:election:european-parliament:2024': 4,
    'hr:election:european-parliament:2014': 1,
    'hr:election:european-parliament:2019': 1,
    'hr:election:european-parliament:2024': 1,
    'hu:election:european-parliament:2004': 0,
    'hu:election:european-parliament:2009': 0,
    'hu:election:european-parliament:2014': 0,
    'hu:election:european-parliament:2019': 0,
    'hu:election:european-parliament:2024': 0,
    'lt:election:european-parliament:2004': 5,
    'lt:election:european-parliament:2009': 5,
    'lt:election:european-parliament:2014': 5,
    'lt:election:european-parliament:2019': 5,
    'lt:election:european-parliament:2024': 5,
    'pt:election:european-parliament:2004': 0,
    'pt:election:european-parliament:2009': 0,
    'pt:election:european-parliament:2014': 0,
    'pt:election:european-parliament:2019': 0,
    'pt:election:european-parliament:2024': 0,
    'ro:election:european-parliament:2019': 0,
    'ro:election:european-parliament:2024': 0,
    'se:election:european-parliament:1995': 1,
    'se:election:european-parliament:1999': 1,
    'se:election:european-parliament:2004': 1,
    'se:election:european-parliament:2009': 1,
    'se:election:european-parliament:2014': 1,
    'se:election:european-parliament:2019': 1,
    'se:election:european-parliament:2024': 1,
    'si:election:european-parliament:2004': 1,
    'si:election:european-parliament:2009': 1,
    'si:election:european-parliament:2014': 1,
    'si:election:european-parliament:2019': 1,
    'si:election:european-parliament:2024': 1,
    'sk:election:european-parliament:2004': 1,
    'sk:election:european-parliament:2009': 2,
    'sk:election:european-parliament:2014': 2,
    'sk:election:european-parliament:2019': 2,
    'sk:election:european-parliament:2024': 2,
}
# These ballots also use list positions, with different rules for individual votes.
EP_TARGETS = {
    'be:election:european-parliament:2004': 'list',
    'be:election:european-parliament:2009': 'list',
    'be:election:european-parliament:2014': 'list',
    'be:election:european-parliament:2019': 'list',
    'be:election:european-parliament:2024': 'list',
    'lu:election:european-parliament:1994': 'list_or_candidates',
    'lu:election:european-parliament:1999': 'list_or_candidates',
    'lu:election:european-parliament:2004': 'list_or_candidates',
    'lu:election:european-parliament:2009': 'list_or_candidates',
    'lu:election:european-parliament:2014': 'list_or_candidates',
    'lu:election:european-parliament:2019': 'list_or_candidates',
    'lu:election:european-parliament:2024': 'list_or_candidates',
    'lv:election:european-parliament:2004': 'list',
    'lv:election:european-parliament:2009': 'list',
    'lv:election:european-parliament:2014': 'list',
    'lv:election:european-parliament:2019': 'list',
    'lv:election:european-parliament:2024': 'list',
    'mt:election:european-parliament:2004': 'candidate',
    'mt:election:european-parliament:2009': 'candidate',
    'mt:election:european-parliament:2014': 'candidate',
    'mt:election:european-parliament:2019': 'candidate',
    'mt:election:european-parliament:2024': 'candidate',
    'nl:election:european-parliament:1994': 'candidate',
    'nl:election:european-parliament:1999': 'candidate',
    'nl:election:european-parliament:2004': 'candidate',
    'nl:election:european-parliament:2009': 'candidate',
    'nl:election:european-parliament:2014': 'candidate',
    'nl:election:european-parliament:2019': 'candidate',
    'nl:election:european-parliament:2024': 'candidate',
    'pl:election:european-parliament:2004': 'candidate',
    'pl:election:european-parliament:2009': 'candidate',
    'pl:election:european-parliament:2014': 'candidate',
    'pl:election:european-parliament:2019': 'candidate',
    'pl:election:european-parliament:2024': 'candidate',
}
# Original positions survive withdrawals and ineligible entries.
EP_GAPS = {
    ('bg:election:european-parliament:2024', 29): {12},
    ('cz:election:european-parliament:2004', 10): {20, 30},
    ('cz:election:european-parliament:2004', 21): {21},
    ('cz:election:european-parliament:2009', 3): {1},
    ('cz:election:european-parliament:2009', 7): {20, 21},
    ('cz:election:european-parliament:2009', 8): {7},
    ('cz:election:european-parliament:2009', 13): {9, 12, 19},
    ('cz:election:european-parliament:2009', 15): {14, 24},
    ('cz:election:european-parliament:2009', 17): set(range(1, 19)),
    ('cz:election:european-parliament:2009', 18): {2, 9},
    ('cz:election:european-parliament:2009', 23): {4, 25},
    ('cz:election:european-parliament:2009', 33): {18},
    ('cz:election:european-parliament:2014', 2): {6},
    ('cz:election:european-parliament:2014', 16): {26},
    ('cz:election:european-parliament:2014', 21): {1, 3},
    ('cz:election:european-parliament:2014', 22): {1},
    ('cz:election:european-parliament:2014', 34): {8},
    ('cz:election:european-parliament:2014', 35): {8, 12, 19},
    ('cz:election:european-parliament:2014', 39): {5},
    ('cz:election:european-parliament:2019', 13): {3, 8},
    ('cz:election:european-parliament:2019', 18): {2},
    ('cz:election:european-parliament:2024', 10): {6},
    ('lt:election:european-parliament:2004', 3): {5},
    ('lt:election:european-parliament:2004', 12): {19},
    ('lt:election:european-parliament:2009', 2): {8, 12},
    ('lt:election:european-parliament:2009', 5): {8},
    ('lt:election:european-parliament:2019', 14): {9},
    ('lt:election:european-parliament:2024', 11): {15},
    ('pl:election:european-parliament:2004', '8', 3): {3},
    ('pl:election:european-parliament:2009', '4', 3): {4, 10},
    ('pl:election:european-parliament:2009', '6', 4): {1},
    ('pl:election:european-parliament:2009', '10', 8): {7},
    ('pl:election:european-parliament:2014', '7', 2): {3},
    ('pl:election:european-parliament:2014', '9', 5): {9},
    ('pl:election:european-parliament:2024', '3', 8): {7},
    ('se:election:european-parliament:2019', 'Sverigedemokraterna'): {4},
    ('se:election:european-parliament:2024', 'Sverigedemokraterna'): {12, 37},
    ('se:election:european-parliament:2024', 'Liberalerna (tidigare Folkpartiet)'): {42},
    ('sk:election:european-parliament:2014', 11): {6},
    ('sk:election:european-parliament:2019', 3): {13},
    ('sk:election:european-parliament:2019', 7): {1},
    ('sk:election:european-parliament:2019', 10): {2},
    ('sk:election:european-parliament:2019', 18): {1},
    ('sk:election:european-parliament:2019', 22): {8},
    ('sk:election:european-parliament:2019', 24): {2, 5, 11, 12},
    ('sk:election:european-parliament:2019', 25): {7},
    ('sk:election:european-parliament:2019', 26): {8},
    ('sk:election:european-parliament:2019', 28): {6},
    ('sk:election:european-parliament:2024', 1): {15},
}
LV_EXCLUSIONS = {
    ('lv:election:parliament:2010', 13, '4'): 9,
    ('lv:election:parliament:2022', 9, '3'): 7,
    ('lv:election:parliament:2022', 9, '4'): 14,
    ('lv:election:parliament:2022', 17, '1'): 11,
}
# Original VRK positions skipped in the published registers. Final ranks are consecutive.
LT_GAPS = {
    '1996': {'17': {76}},
    '2000': {'1': {30}},
    '2004': {'3': {89}, '4': {27}, '5': {77}, '7': {67}, '8': {82, 118}, '9': {19},
             '10': {27}, '15': {63, 70}},
    '2008': {'4': {35, 40}, '7': {30}, '9': {14}, '10': {67}, '13': {132}, '16': {12}},
    '2012': {'2': {53, 55}, '4': {6, 13, 30, 32, 43, 44, 47, 48, 53, 57, 59, 69, 84, 85, 86, 87},
             '6': {60, 72}, '10': {105}, '12': {30, 32}, '16': {111}},
    '2016': {'1': {101}, '2': {96}, '4': {42, 60}, '5': {66, 79, 94, 115},
             '6': {74, 98, 133}, '8': {45, 64, 79, 137}, '9': {4}},
    '2020': {'1': {1, 5}, '2': {71, 74}, '4': {9, 13, 27}, '6': {56, 62, 73, 82},
             '7': {45}, '8': {75}, '9': {69, 80, 81, 107, 129}, '11': {19, 38, 40},
             '14': {94}, '15': {17, 27, 87, 98, 101}, '16': {79}, '17': {91, 94}},
    '2024': {'1': {55, 98, 102}, '3': {96}, '5': {22, 36}, '6': {4, 124}, '9': {2, 5},
             '10': {14}, '11': {132}, '12': {8}, '16': {106}, '17': {88}},
}
# Sums of individual votes minus the printed valid totals in the 1996 VRK returns.
LT_1996_DIFFERENCES = {
    'first_round': {'3': -5, '34': -13, '51': -9},
    'runoff': {'7': 2, '8': 1, '31': 6, '39': 1, '41': -473, '48': 4, '49': 13,
               '50': 3, '51': 4, '55': 7, '61': 3, '63': 9, '71': 3},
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


def check_seimas_winner(row, election, sources, counts, winners):
    eid = row['election_id']
    year = eid.rsplit(':', 1)[1]
    mixed = election.get('mixed_member', {})
    on_list = row['winning_tier'] == 'list'
    if 'list_ballot' in row:
        entry = row['list_ballot']
        number = entry.get('list_number', entry.get('list_source_order'))
        if ('list_source_order' in entry) != (mixed.get('list_number_basis') == 'source_order'):
            raise ValueError('Wrong Seimas list reference')
        group = mixed.get('list_results', {}).get(number)
        if not group or not {entry['source'], entry['registration_source']} <= sources:
            raise ValueError('Unknown Seimas list or unlisted evidence')
        gaps = LT_GAPS[year].get(number, set())
        unranked = year == '1996' and number in ('2', '10', '14', '16', '22')
        if unranked == ('final_rank' in entry):
            raise ValueError('Unexpected or missing Seimas final rank')
        for field in ('position', 'final_rank'):
            if field not in entry:
                continue
            value = entry[field]
            skipped = gaps if field == 'position' else set()
            counts[eid, number, field, value] += 1
            limit = group['candidates'] + len(skipped)
            if (year, number, field) == ('2012', '3', 'final_rank'):
                limit -= 5  # Five registered entries were unranked.
            if (value in skipped or value > limit
                    or counts[eid, number, field, value] > 1):
                raise ValueError('Invalid or duplicate Seimas list position or rank')
        if 'preference_votes' in entry and entry['preference_votes'] > group['votes']:
            raise ValueError('Preference votes exceed list votes')
        if on_list:
            winners[eid, 'list', number] += 1
            if winners[eid, 'list', number] > group['seats']:
                raise ValueError('Seimas list seat limit exceeded')
    if 'single_member_ballot' in row:
        entry = row['single_member_ballot']
        code = entry['district_code']
        district = mixed.get('single_member_results', {}).get(code)
        if not district:
            raise ValueError('Unknown Seimas district')
        for stage, source in [('first_round', 'source'), ('runoff', 'runoff_source')]:
            if source not in entry:
                continue
            if entry[source] not in sources or stage not in district:
                raise ValueError('Unknown round or unlisted evidence')
            key = (eid, code, stage)
            counts[key] += 1
            counts[key, 'votes'] += entry[stage + '_votes']
            total = district[stage]['valid_ballots']
            if year == '1996':
                total += LT_1996_DIFFERENCES[stage].get(code, 0)
            if counts[key] > district[stage]['candidates'] or counts[key, 'votes'] > total:
                raise ValueError('Seimas district round total exceeded')
            if stage == 'runoff':
                if counts[key] == 2 and counts[key, 'votes'] != total:
                    raise ValueError('Incomplete Seimas runoff vote total')
                margin = 2 * entry['runoff_votes'] - total
                if not district.get('annulled') and ((on_list and margin > 0) or (not on_list and margin < 0)):
                    raise ValueError('Inconsistent Seimas district win or runoff result')
        if not on_list:
            winners[eid, 'district', code] += 1
            nomination = district.get('winning_nomination')
            if (year, code) in {('2008', '61'), ('2012', '19')} and nomination:
                nomination += ', išsikėlė pats'
            if district.get('independent'):
                nomination = 'Išsikėlė pats'
                if year == '2004' and code in ('18', '58'):
                    nomination = 'Išsikėlė pati'
                elif year == '2008':
                    nomination = 'išsikėlė pats'
                elif (year, code) == ('2016', '23'):
                    nomination = 'Lietuvos centro partija, išsikėlė pats'
            if (district.get('annulled') or district.get('failed') or winners[eid, 'district', code] > 1
                    or entry['nomination'] != nomination
                    or ('runoff' in district) != ('runoff_votes' in entry)):
                raise ValueError('Inconsistent Seimas district win')
    winners[eid] += 1
    if winners[eid] > election['seats']:
        raise ValueError('Seimas seat limit exceeded')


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
        if 'winning_tier' in row:
            check_seimas_winner(row, election, sources, counts, winners)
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
        if eid in FI_WORKBOOKS:
            url, first, last = FI_WORKBOOKS[eid]
            position = row['result_row']
            if row['source'] != url or row['elected_source'] != url or not first <= position <= last:
                raise ValueError('Invalid Finnish worksheet or result row')
            if (eid, position) in list_rows:
                raise ValueError('Duplicate Finnish result row')
            list_rows.add((eid, position))
        if eid in ('fi:election:parliament:2003', 'fi:election:parliament:2007', 'fi:election:parliament:2011',
                   'fi:election:parliament:2015', 'fi:election:parliament:2019', 'fi:election:parliament:2023',
                   'fi:election:european-parliament:1996', 'fi:election:european-parliament:2004',
                   'fi:election:european-parliament:2009', 'fi:election:european-parliament:2014',
                   'fi:election:european-parliament:2019', 'fi:election:european-parliament:2024'):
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
        elif 'combined_nominations' in row:
            group = results.get('combined_nominations')
        elif 'other_list_name' in row:
            matches = [r for r in results.get('other_lists', []) if r['name'] == row['other_list_name']]
            if len(matches) > 1 and eid == 'fi:election:parliament:2019':
                matches = [g for g in matches if g.get('district_candidates', {}).get(code, 0)]
            group = matches[0] if len(matches) == 1 else None
        else:
            group = results.get('independents')
        if group is None:
            raise ValueError('Unknown or ambiguous electoral list')
        if eid in DISTRICT_DECLARATIONS or (eid in NATIONAL_DECLARATIONS and not row.get('independent')):
            if eid in DISTRICT_DECLARATIONS:
                country = 'Belgian' if eid.startswith('be:') else 'Italian'
                declaration = DISTRICT_DECLARATIONS[eid]
                # After the district choice, a second notice filled two vacancies.
                if (eid == 'it:election:european-parliament:1994' and code in ('I', 'III')
                        and row['other_list_name'] == 'Partito Democratico della Sinistra' and row['result_row'] == 1):
                    declaration = 'https://www.gazzettaufficiale.it/eli/id/1994/07/21/094A4688/sg'
                seats = group.get('district_seats', {}).get(code, 0)
            else:
                country = {'gr': 'Greek', 'pt': 'Portuguese', 'ro': 'Romanian'}[eid[:2]]
                declaration = NATIONAL_DECLARATIONS[eid]
                seats = group['seats']
            label = 'result' if country == 'Greek' or eid == 'be:election:european-parliament:1994' else 'proclamation'
            position = row['result_row']
            if (election.get('list_vote_target') != 'list' or row['source'] != declaration
                    or row['elected_source'] != declaration or position > seats):
                raise ValueError(f'Invalid {country} {label} row')
            entry = (eid, code, row['other_list_name'], position)
            if entry in list_rows:
                raise ValueError(f'Duplicate {country} {label} row')
            list_rows.add(entry)
        target = district.get('list_vote_target', election.get('list_vote_target'))
        if eid == 'gb:election:european-parliament:1994':
            if target != 'candidate' or 'votes' not in row or 'ballot_number' in row:
                raise ValueError('Expected UK candidate votes without ballot positions')
        if eid in ('gb:election:european-parliament:1999',
                   'gb:election:european-parliament:2004', 'gb:election:european-parliament:2009',
                   'gb:election:european-parliament:2014', 'gb:election:european-parliament:2019'):
            if 'list_vote_target' in election or target != ('candidate' if code == 'NI' else 'list'):
                raise ValueError('Invalid UK regional ballot type')
            number_scope = code
            ballot = row.get('ballot_number', '0')
            positions_only = eid.endswith((':1999', ':2004', ':2009'))
            if code == 'NI':
                if positions_only:
                    if 'ballot_number' in row or 'votes' not in row:
                        raise ValueError('Expected Northern Ireland first preferences without ballot positions')
                elif ballot.startswith('0') or int(ballot) > district.get('candidates', 0):
                    raise ValueError('Invalid Northern Ireland ballot position')
            elif 'other_list_name' in row:
                number_scope = (code, row['other_list_name'])
                # Only winning positions are verified in the 1999, 2004 and 2009 regional returns.
                field = 'district_seats' if positions_only else 'district_candidates'
                if ballot.startswith('0') or int(ballot) > group.get(field, {}).get(code, 0):
                    raise ValueError('Invalid UK regional list position')
                if 'elected' in row and row['elected'] != (int(ballot) <= group.get('district_seats', {}).get(code, 0)):
                    raise ValueError('Outcome conflicts with regional closed list order')
        if eid in ('ie:election:european-parliament:1994',
                   'ie:election:european-parliament:1999', 'ie:election:european-parliament:2004',
                   'ie:election:european-parliament:2009', 'ie:election:european-parliament:2014',
                   'ie:election:european-parliament:2019', 'ie:election:european-parliament:2024'):
            number_scope = code
            ballot = row.get('ballot_number', '0')
            if (election.get('list_vote_target') != 'candidate' or ballot.startswith('0')
                    or int(ballot) > district['candidates']):
                raise ValueError('Invalid Irish constituency ballot position')
        cyprus = eid in ('cy:election:european-parliament:2004', 'cy:election:european-parliament:2009',
                         'cy:election:european-parliament:2014', 'cy:election:european-parliament:2024')
        # In 2009 two overseas section winners were not the heads of their French lists.
        section_only = (eid == 'fr:election:european-parliament:2009' and code == '8'
                        and group.get('district_votes', {}).get(code) in (70514, 103247))
        # These Swedish lists had different positions or shared numbers across ballot versions.
        multiple_ballots = (eid == 'se:election:european-parliament:1995'
                            and row.get('other_list_name') in ('Centerpartiet', 'Folkpartiet', 'Socialdemokraterna'))
        position_unknown = cyprus or section_only or multiple_ballots or eid in (
            'dk:election:european-parliament:1994', 'dk:election:european-parliament:1999',
            'dk:election:european-parliament:2004', 'dk:election:european-parliament:2009')
        if position_unknown and 'ballot_number' in row:
            raise ValueError('Result order does not establish ballot positions')
        if cyprus and row.get('independent'):
            if election.get('list_vote_target') != 'list' or 'votes' not in row:
                raise ValueError('Expected Cypriot independent votes')
        elif eid in ('ro:election:european-parliament:2009', 'ro:election:european-parliament:2014',
                     'ro:election:european-parliament:2019', 'ro:election:european-parliament:2024') and row.get('independent'):
            ballot = row.get('ballot_number')
            first, last, winner = {'2009': (8, 9, '8'), '2014': (16, 23, '22'),
                                   '2019': (14, 16, None), '2024': (13, 16, '15')}[eid[-4:]]
            options = {str(n) for n in range(first, last + 1)}
            won = ballot == winner
            if (election.get('list_vote_target') != 'list' or ballot not in options
                    or ('elected' in row and row['elected'] != won)):
                raise ValueError('Invalid Romanian independent ballot option or outcome')
        elif eid in EP_PREFERENCES or eid in EP_TARGETS:
            if target != EP_TARGETS.get(eid, 'list') or 'other_list_name' not in row:
                raise ValueError('Expected a European Parliament list ballot')
            number_scope = (code, row['other_list_name'])
            list_id = group.get('list_number', row['other_list_name'])
            gaps = EP_GAPS.get((eid, code, list_id), EP_GAPS.get((eid, list_id), ()))
            size = group['district_candidates'].get(code, 0) if 'district_candidates' in group else group.get('candidates', 0)
            if (eid in ('gr:election:european-parliament:2004', 'hu:election:european-parliament:2004')
                    and election.get('candidate_basis') == 'unverified'):
                # Only the winning positions are verified.
                if not row.get('elected'):
                    raise ValueError('Expected a declared closed-list winner')
                size = group['seats']
            ballot = row.get('ballot_number', '0')
            if not position_unknown and (ballot.startswith('0') or int(ballot) in gaps or int(ballot) > size + len(gaps)):
                raise ValueError('Invalid European Parliament list position')
            limit = EP_PREFERENCES.get(eid)
            if limit == 0 and 'elected' in row and not section_only:
                seats = group['district_seats'][code] if 'district_seats' in group else group['seats']
                won = int(ballot) <= seats
                # France split the overseas seats by section. The Atlantic winner was third on this list.
                if eid == 'fr:election:european-parliament:2014' and code == '8' and list_id == 'CHOISIR NOTRE EUROPE':
                    won = ballot == '3'
                if row['elected'] != won:
                    raise ValueError('Outcome conflicts with closed list order')
            if 'preference_votes' in row:
                votes = row['preference_votes']
                bucket = (eid, number_scope, 'preferences')
                counts[bucket] += votes
                total = group['votes']
                if eid in ('be:election:european-parliament:2004',
                           'be:election:european-parliament:2009', 'be:election:european-parliament:2014',
                           'be:election:european-parliament:2019', 'be:election:european-parliament:2024'):
                    # A voter can mark every principal candidate once on the selected college list.
                    limit, total = size, group['district_votes'][code]
                if target == 'list_or_candidates':
                    counts[eid, 'marks'] += votes
                    # Article 299 allowed two marks per candidate from the 2008 amendment.
                    per_candidate = 1 if eid.endswith((':1994', ':1999', ':2004')) else 2
                    if votes > per_candidate * election['valid_ballots'] or counts[eid, 'marks'] > 6 * election['valid_ballots']:
                        raise ValueError('Excess Luxembourg preference votes')
                    limit = 1  # The list total already includes every individual mark.
                if not limit or votes > total or counts[bucket] > limit * total:
                    raise ValueError('Excess preference votes')
        elif 'preference_votes' in row:
            raise ValueError('Unexpected preference votes')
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
            if not row.get('independent') and target in ('list', 'list_or_candidates'):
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
