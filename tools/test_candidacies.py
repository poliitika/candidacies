import unittest
from unittest.mock import patch
from uuid import uuid4

from validate import FI_WORKBOOKS, DISTRICT_DECLARATIONS, NATIONAL_DECLARATIONS, ROOT, SCHEMA, Draft202012Validator, load, validate


ELECTIONS = ROOT.parent / 'elections/data/ee.json'
SOURCE = 'https://example.org/evidence'
ELECTION = 'ee:election:parliament:2023'
PARTY = 'ee:reg:80043147'


def candidate(**fields):
    return dict(person_id=str(uuid4()), election_id=ELECTION, district_code='4',
                source=SOURCE, **fields)


def snapshot(*rows):
    return {'country_code': 'ee', 'retrieved_on': '2026-12-21', 'sources': [SOURCE],
            'candidacies': {f'ee:candidacy:{uuid4()}': row for row in rows}}


class CandidacyTest(unittest.TestCase):
    def setUp(self):
        group = {'votes': 10, 'district_votes': {'4': 8, '5': 2}}
        self.election = {'districts': {'4': {}, '5': {}}, 'results': {
            'parties': {PARTY: group}, 'other_lists': [{'name': 'List A', **group}],
            'independents': group}}
        self.data = {'country_code': 'ee', 'elections': {ELECTION: self.election}}

    def test_schema_and_group_types(self):
        Draft202012Validator.check_schema(SCHEMA)
        validate(snapshot(candidate(party_id=PARTY, votes=8), candidate(other_list_name='List A', votes=8),
                          candidate(independent=True, votes=0)), self.data)

    def test_reject_invalid_records(self):
        row = candidate(independent=True)
        for patch in [{'person_id': 'not-a-uuid'}, {'person_id': '00000000-0000-1000-8000-000000000000'},
                      {'national_id': 'forbidden'}, {'membership': True}, {'party_id': PARTY},
                      {'independent': False}, {'source': 'https://example.org/unlisted'},
                      {'district_code': '8'}, {'election_id': 'lv:election:parliament:2023'},
                      {'votes': -1}, {'votes': 9}, {'flags': [{'field': 'votes', 'comment': 'Check',
                      'source': SOURCE, 'checked_on': '2020-01-01'}]}]:
            with self.subTest(patch=patch), self.assertRaises(ValueError):
                validate(snapshot({**row, **patch}), self.data)
        for invalid in [candidate(), candidate(party_id='ee:reg:00000000'), candidate(other_list_name='List B')]:
            with self.assertRaises(ValueError):
                validate(snapshot(invalid), self.data)

    def test_person_id_spans_elections_not_two_entries_in_one(self):
        row = candidate(independent=True)
        with self.assertRaises(ValueError):
            validate(snapshot(row, {**row, 'district_code': '5'}), self.data)
        other = 'ee:election:parliament:2019'
        self.data['elections'][other] = self.election
        validate(snapshot(row, {**row, 'election_id': other}), self.data)

    def test_unlinked_results_need_a_distinct_ballot_number(self):
        row = candidate(independent=True, ballot_name='Example')
        with self.assertRaises(ValueError):
            validate(snapshot(row), self.data)
        del row['person_id']
        with self.assertRaises(ValueError):
            validate(snapshot(row), self.data)
        with self.assertRaises(ValueError):
            validate(snapshot({**row, 'ballot_number': '101', 'ballot_name': ' '}), self.data)
        first = dict(row, ballot_number='101')
        validate(snapshot(first, dict(row, ballot_number='102')), self.data)
        with self.assertRaisesRegex(ValueError, 'Duplicate ballot'):
            validate(snapshot(first, candidate(independent=True, ballot_number='101')), self.data)

    def test_ballot_number_is_election_scoped(self):
        a, b = [candidate(independent=True, ballot_number='101') for _ in range(2)]
        b['district_code'] = '5'
        with self.assertRaisesRegex(ValueError, 'Duplicate ballot'):
            validate(snapshot(a, b), self.data)
        b['election_id'] = 'ee:election:parliament:2019'
        self.data['elections'][b['election_id']] = self.election
        validate(snapshot(a, b), self.data)
        for value in (101, '1234567', '', 'A'):
            with self.assertRaises(ValueError):
                validate(snapshot({**a, 'ballot_number': value}), self.data)

    def test_finnish_numbers_restart_at_two_in_each_constituency(self):
        for year in (1996, 2004, 2009, 2014, 2019, 2024):
            self.check_constituency_numbers(f'fi:election:european-parliament:{year}')
        for year in (2003, 2007, 2011, 2015, 2019, 2023):
            with self.subTest(year=year):
                self.check_constituency_numbers(f'fi:election:parliament:{year}')

    def test_finnish_workbook_row_is_a_source_locator(self):
        group = dict(seats=1, votes=10, district_seats={'05': 1})
        election = dict(seats=2, districts={'05': {}}, results={
            'combined_nominations': group, 'other_lists': [dict(group, name='List'), dict(group, name='Other')]})
        for eid, (url, first, last) in FI_WORKBOOKS.items():
            elections = dict(country_code='fi', elections={eid: election})
            row = dict(election_id=eid, district_code='05', ballot_name='Example',
                       source=url, result_row=first, combined_nominations=True,
                       votes=7, elected=True, elected_source=url)
            data = dict(snapshot(), country_code='fi', sources=[SOURCE, url],
                        candidacies={f'fi:candidacy:{uuid4()}': row})
            if eid == 'fi:election:european-parliament:1999':
                with self.assertRaises(ValueError):
                    validate(data, elections)
                del row['combined_nominations']
                row['other_list_name'] = 'Other'
            validate(data, elections)
            for change in [dict(result_row=first-1), dict(result_row=last+1), dict(votes=11),
                           dict(source=SOURCE), dict(elected_source=SOURCE),
                           dict(ballot_number='2'), dict(elected=False), dict(independent=True)]:
                with self.assertRaises(ValueError):
                    validate(dict(data, candidacies={f'fi:candidacy:{uuid4()}': dict(row, **change)}), elections)
            other = dict(row, other_list_name='List')
            other.pop('combined_nominations', None)
            data['candidacies'][f'fi:candidacy:{uuid4()}'] = other
            with self.assertRaisesRegex(ValueError, 'Duplicate Finnish'):
                validate(data, elections)
            other['result_row'] = last
            validate(data, elections)
        with self.assertRaises(ValueError):
            validate(snapshot(candidate(independent=True, result_row=15)), self.data)

    def test_seimas_counts_each_contested_ballot_but_only_one_seat(self):
        eid = 'lt:election:parliament:2024'
        district = dict(winning_nomination='A', first_round=dict(candidates=4, valid_ballots=20),
                        runoff=dict(candidates=2, valid_ballots=17))
        group = dict(candidates=139, votes=30, seats=1)
        election = dict(seats=2, candidates=4, mixed_member={
            'list_results': {'3': group}, 'single_member_results': {'1': district}})
        elections = dict(country_code='lt', elections={eid: election})
        def check(*rows):
            validate(dict(snapshot(), country_code='lt', candidacies={
                f'lt:candidacy:{uuid4()}': row for row in rows}), elections)

        listing = dict(list_number='3', position=140, final_rank=1, preference_votes=17,
                       source=SOURCE, registration_source=SOURCE)
        single = dict(district_code='1', nomination='A', first_round_votes=7, runoff_votes=10,
                      source=SOURCE, runoff_source=SOURCE)
        a = dict(election_id=eid, person_id=str(uuid4()), source=SOURCE, elected=True,
                 elected_source=SOURCE, winning_tier='single_member', single_member_ballot=single)
        b = dict(election_id=eid, ballot_name='Example', source=SOURCE, elected=True,
                 elected_source=SOURCE, winning_tier='list', list_ballot=listing)
        check(a, b)
        dual = dict(a, list_ballot=listing)
        second = dict(b, list_ballot=dict(listing, position=5, final_rank=2),
                      single_member_ballot=dict(single, nomination='B', runoff_votes=7))
        check(dual, second)
        for change in [dict(winning_tier='list'), dict(elected=False), dict(ballot_name='Example'),
                       dict(votes=10), dict(election_id=ELECTION)]:
            with self.assertRaises(ValueError):
                check(dict(a, **change))
        for change in [dict(position=96), dict(position=141), dict(final_rank=140),
                       dict(preference_votes=31), dict(list_number='4'), dict(source='https://example.org/no')]:
            with self.assertRaises(ValueError):
                check(dict(b, list_ballot=dict(listing, **change)))
        for change in [dict(nomination='B'), dict(district_code='2'), dict(first_round_votes=21),
                       dict(runoff_source='https://example.org/no'), dict(runoff_votes=-1)]:
            with self.assertRaises(ValueError):
                check(dict(a, single_member_ballot=dict(single, **change)))
        for change in [dict(position=140), dict(final_rank=1)]:
            with self.assertRaisesRegex(ValueError, 'duplicate Seimas'):
                check(dual, dict(second, list_ballot=dict(second['list_ballot'], **change)))
        with self.assertRaisesRegex(ValueError, 'round total'):
            check(a, dict(second, single_member_ballot=dict(single, runoff_votes=8)))
        with self.assertRaisesRegex(ValueError, 'Incomplete Seimas runoff'):
            check(a, dict(second, single_member_ballot=dict(single, runoff_votes=6)))
        with self.assertRaisesRegex(ValueError, 'runoff result'):
            check(dict(a, single_member_ballot=dict(single, runoff_votes=7)))
        with self.assertRaisesRegex(ValueError, 'runoff result'):
            check(dict(second, single_member_ballot=single))
        with self.assertRaisesRegex(ValueError, 'district win'):
            check(a, dict(a, person_id=str(uuid4()), single_member_ballot=dict(single, runoff_votes=7)))
        with self.assertRaisesRegex(ValueError, 'list seat'):
            check(b, second)
        early = {k: v for k, v in single.items() if not k.startswith('runoff')}
        with self.assertRaises(ValueError):
            check(dict(a, single_member_ballot=early))
        del district['runoff']
        with self.assertRaises(ValueError):
            check(a)
        check(dict(a, single_member_ballot=early))
        del district['winning_nomination']
        district['annulled'] = True
        check(dict(b, single_member_ballot=early))
        with self.assertRaises(ValueError):
            check(dict(a, single_member_ballot=early))

    def test_seimas_1996_source_order_and_candidate_vote_totals(self):
        district = dict(winning_nomination='A', first_round=dict(candidates=3, valid_ballots=10),
                        runoff=dict(candidates=2, valid_ballots=9))
        group = dict(candidates=94, seats=1)
        mixed = dict(list_number_basis='source_order', list_results={'2': dict(group, seats=0), '17': group},
                     single_member_results={'7': district})
        eid = 'lt:election:parliament:1996'
        elections = dict(country_code='lt', elections={eid: dict(seats=2, mixed_member=mixed)})
        first = dict(district_code='7', nomination='A', first_round_votes=5,
                     runoff_votes=6, source=SOURCE, runoff_source=SOURCE)
        listing = dict(list_source_order='2', position=1, source=SOURCE, registration_source=SOURCE)
        winner = dict(election_id=eid, ballot_name='Example', source=SOURCE, elected=True,
                      elected_source=SOURCE, winning_tier='single_member', single_member_ballot=first)
        second = dict(winner, ballot_name='Second', winning_tier='list',
                      single_member_ballot=dict(first, nomination='B', first_round_votes=4, runoff_votes=5),
                      list_ballot=dict(listing, list_source_order='17', position=95, final_rank=1))

        def check(entry):
            validate(dict(snapshot(), country_code='lt', candidacies={
                f'lt:candidacy:{uuid4()}': row for row in (dict(winner, list_ballot=entry), second)}), elections)

        check(listing)
        for change in [dict(list_number='2'), dict(final_rank=1), dict(preference_votes=1),
                       dict(list_source_order='17'), dict(list_source_order='17', position=76, final_rank=2)]:
            with self.assertRaises(ValueError):
                check(dict(listing, **change))
        district['failed'] = True
        with self.assertRaisesRegex(ValueError, 'district win'):
            check(listing)

    def check_constituency_numbers(self, eid):
        election = {'districts': {'01': {'candidates': 2}, '02': {'candidates': 1}},
                    'results': {'independents': {'votes': 10}}}
        elections = {'country_code': 'fi', 'elections': {eid: election}}
        rows = [dict(candidate(independent=True, ballot_number='2'),
                     election_id=eid, district_code=d) for d in ('01', '02')]
        data = dict(snapshot(), country_code='fi',
                    candidacies={f'fi:candidacy:{uuid4()}': row for row in rows})
        validate(data, elections)
        rows[1]['district_code'] = '01'
        with self.assertRaisesRegex(ValueError, 'Duplicate ballot'):
            validate(data, elections)
        rows[1]['ballot_number'] = '3'
        validate(data, elections)
        rows[1]['district_code'] = '02'
        for value in ('3', '02', '1', None):
            if value is None:
                del rows[1]['ballot_number']
            else:
                rows[1]['ballot_number'] = value
            with self.assertRaisesRegex(ValueError, 'constituency ballot'):
                validate(data, elections)

    def test_same_finnish_joint_list_label_in_distinct_constituencies(self):
        eid = 'fi:election:parliament:2019'
        lists = [dict(name='List', list_number=n, candidates=1, district_candidates={code: 1})
                 for n, code in [(20, '02'), (17, '06')]]
        election = dict(districts={d: {'candidates': 1} for d in ('02', '06')}, results={'other_lists': lists})
        elections = {'country_code': 'fi', 'elections': {eid: election}}
        data = dict(snapshot(), country_code='fi', candidacies={
            f'fi:candidacy:{uuid4()}': dict(candidate(other_list_name='List', ballot_number='2'),
                                            election_id=eid, district_code=d) for d in ('02', '06')})
        validate(data, elections)
        lists[0]['district_candidates']['06'] = 1
        with self.assertRaisesRegex(ValueError, 'ambiguous'):
            validate(data, elections)

    def test_european_list_positions_and_preference_limits(self):
        countries = ('at', 'bg', 'cz', 'dk', 'es', 'fr', 'gr', 'hr', 'hu', 'lt', 'pt', 'ro', 'se', 'si', 'sk')
        contests = [(cc, year) for cc in countries for year in (2019, 2024)]
        contests.extend((cc, 2014) for cc in countries if cc != 'ro')
        contests.extend((cc, 2009) for cc in ('at', 'bg', 'cz', 'dk', 'es', 'fr', 'gr', 'hu', 'lt', 'pt', 'se', 'si', 'sk'))
        contests.extend((cc, 2004) for cc in ('at', 'cz', 'dk', 'es', 'fr', 'gr', 'hu', 'lt', 'pt', 'se', 'si', 'sk'))
        contests.extend((cc, 1999) for cc in ('at', 'dk', 'es', 'fr', 'se'))
        contests.extend((cc, 1994) for cc in ('dk', 'es', 'fr'))
        contests.extend([('se', 1995), ('at', 1996), ('cy', 2019)])
        for cc, year in contests:
            eid = f'{cc}:election:european-parliament:{year}'
            lists = [dict(name=name, candidates=3, votes=10, seats=1) for name in ('A', 'B')]
            election = dict(districts={'1': {}}, list_vote_target='list', seats=2, results={'other_lists': lists})
            elections = dict(country_code=cc, elections={eid: election})

            def check(*rows):
                data = dict(snapshot(), country_code=cc, candidacies={
                    f'{cc}:candidacy:{uuid4()}': row for row in rows})
                validate(data, elections)

            a, b = [dict(candidate(other_list_name=name, ballot_number='1'),
                         election_id=eid, district_code='1') for name in ('A', 'B')]
            if cc == 'se' and year == 1995:
                lists[0]['name'] = 'Centerpartiet'
                a['other_list_name'] = 'Centerpartiet'
                with self.assertRaisesRegex(ValueError, 'ballot positions'):
                    check(a)
                del a['ballot_number']
                check(dict(a, preference_votes=10), b)
                with self.assertRaisesRegex(ValueError, 'preference votes'):
                    check(dict(a, preference_votes=11))
                with self.assertRaisesRegex(ValueError, 'list position'):
                    check(dict(a, other_list_name='B', preference_votes=1))
                continue
            if cc == 'dk' and year in (1994, 1999, 2004, 2009):
                with self.assertRaisesRegex(ValueError, 'ballot positions'):
                    check(a)
                del a['ballot_number']
                check(dict(a, preference_votes=10))
                with self.assertRaisesRegex(ValueError, 'preference votes'):
                    check(dict(a, preference_votes=11))
                continue
            check(a, b)
            if cc in ('es', 'fr', 'hu', 'pt', 'ro') or (cc == 'gr' and year in (2004, 2009)):
                with self.assertRaisesRegex(ValueError, 'preference votes'):
                    check(dict(a, preference_votes=0))
                winner = dict(a, elected=True, elected_source=SOURCE)
                check(winner)
                with self.assertRaisesRegex(ValueError, 'closed list order'):
                    check(dict(winner, ballot_number='2'))
                with self.assertRaisesRegex(ValueError, 'closed list order'):
                    check(dict(winner, elected=False))
                if cc in ('gr', 'hu') and year == 2004:
                    election['candidate_basis'] = 'unverified'
                    del lists[0]['candidates']
                    check(winner)
                    with self.assertRaisesRegex(ValueError, 'closed-list winner'):
                        check(a)
                    with self.assertRaisesRegex(ValueError, 'list position'):
                        check(dict(winner, ballot_number='2'))
                continue
            a['preference_votes'] = b['preference_votes'] = 10
            check(a, b)
            with self.assertRaises(ValueError):
                check({k: v for k, v in a.items() if k != 'ballot_number'})
            for change in (dict(ballot_number='0'), dict(ballot_number='01'), dict(ballot_number='4'),
                           dict(preference_votes=11), dict(preference_votes=-1), dict(votes=1)):
                with self.assertRaises(ValueError):
                    check(dict(a, **change))
            with self.assertRaisesRegex(ValueError, 'Duplicate ballot'):
                check(a, dict(b, other_list_name='A', preference_votes=0))
            limit = {'cy': 2, 'cz': 2, 'gr': 4, 'lt': 5, 'sk': 1 if year == 2004 else 2}.get(cc, 1)
            lists[0]['candidates'] = limit + 1
            full = [dict(a, person_id=str(uuid4()), ballot_number=str(i + 1)) for i in range(limit)]
            check(*full)
            with self.assertRaisesRegex(ValueError, 'preference votes'):
                check(*full, dict(b, other_list_name='A', ballot_number=str(limit + 1), preference_votes=1))
            if cc == 'se' and year in (2019, 2024):
                lists[0].update(name='Sverigedemokraterna', candidates=28)
                entry = dict(a, other_list_name=lists[0]['name'])
                check(dict(entry, ballot_number='29'))
                with self.assertRaisesRegex(ValueError, 'list position'):
                    check(dict(entry, ballot_number='4' if year == 2019 else '12'))
                check(dict(entry, ballot_number='12' if year == 2019 else '4'))
            if year == 2024 and cc in ('bg', 'cz', 'lt'):
                number, gap = {'bg': (29, 12), 'cz': (10, 6), 'lt': (11, 15)}[cc]
                lists[0].update(list_number=number, candidates=gap)
                check(dict(a, ballot_number=str(gap + 1)))
                with self.assertRaisesRegex(ValueError, 'list position'):
                    check(dict(a, ballot_number=str(gap)))

    def test_french_section_order_does_not_establish_a_ballot_number(self):
        eid = 'fr:election:european-parliament:2009'
        for votes in (70514, 103247, 73110):
            group = dict(name='A', district_votes={'8': votes}, district_candidates={'8': 9},
                         district_seats={'8': 1}, seats=1)
            election = dict(districts={'8': {}}, list_vote_target='list', seats=1, results={'other_lists': [group]})
            elections = dict(country_code='fr', elections={eid: election})
            row = dict(candidate(other_list_name='A', elected=True, elected_source=SOURCE),
                       election_id=eid, district_code='8')
            data = dict(snapshot(), country_code='fr', candidacies={f'fr:candidacy:{uuid4()}': row})
            if votes == 73110:
                row['ballot_number'] = '1'
            validate(data, elections)
            row['ballot_number'] = '2'
            with self.assertRaisesRegex(ValueError, 'ballot positions|closed list order'):
                validate(data, elections)

    def test_french_closed_lists_by_district_and_overseas_section(self):
        eid = 'fr:election:european-parliament:2014'
        group = dict(name='CHOISIR NOTRE EUROPE', candidates=15, seats=2,
                     district_candidates={'1': 6, '8': 9}, district_seats={'1': 1, '8': 1})
        election = dict(districts={'1': {}, '8': {}}, list_vote_target='list', seats=2,
                        results={'other_lists': [group]})
        elections = dict(country_code='fr', elections={eid: election})
        for code, position in [('1', '1'), ('8', '3')]:
            row = dict(candidate(other_list_name=group['name'], elected=True, elected_source=SOURCE),
                       election_id=eid, district_code=code, ballot_number=position)
            data = dict(snapshot(), country_code='fr', candidacies={f'fr:candidacy:{uuid4()}': row})
            validate(data, elections)
            for other in {'1', '2', '3'} - {position}:
                row['ballot_number'] = other
                with self.assertRaisesRegex(ValueError, 'closed list order'):
                    validate(data, elections)
                validate(dict(data, candidacies={f'fr:candidacy:{uuid4()}': dict(row, elected=False)}), elections)

    def test_polish_list_gaps_are_local_to_a_district(self):
        for year, code, number, gaps, valid in [
                (2004, '8', 3, ('3',), '10'),
                (2009, '4', 3, ('4', '10'), '9'), (2009, '6', 4, ('1',), '10'),
                (2009, '10', 8, ('7',), '10'), (2014, '7', 2, ('3',), '10'), (2014, '9', 5, ('9',), '10')]:
            eid = f'pl:election:european-parliament:{year}'
            group = dict(name='A', list_number=number, district_candidates={code: 10 - len(gaps), '1': 10})
            election = dict(districts={code: {}, '1': {}}, list_vote_target='candidate',
                            results={'other_lists': [group]})
            elections = dict(country_code='pl', elections={eid: election})
            row = dict(candidate(other_list_name='A', ballot_number=valid), election_id=eid, district_code=code)
            data = dict(snapshot(), country_code='pl', candidacies={f'pl:candidacy:{uuid4()}': row})
            validate(data, elections)
            for gap in gaps:
                row.update(district_code=code, ballot_number=gap)
                with self.assertRaisesRegex(ValueError, 'list position'):
                    validate(data, elections)
                row['district_code'] = '1'
                validate(data, elections)

    def test_european_list_gaps_apply_only_to_their_list_and_election(self):
        for cc, year, number, gaps, valid in [
                ('lt', 2004, 3, [5], 4), ('lt', 2004, 12, [19], 11),
                ('lt', 2009, 2, [8, 12], 11), ('lt', 2009, 5, [8], 7),
                ('lt', 2019, 14, [9], 11), ('lt', 2024, 11, [15], 14),
                ('cz', 2004, 10, [20, 30], 6), ('cz', 2004, 21, [21], 6),
                ('cz', 2009, 13, [9, 12, 19], 16), ('cz', 2009, 33, [18], 16),
                ('cz', 2014, 21, [1, 3], 16), ('cz', 2014, 35, [8, 12, 19], 16),
                ('cz', 2019, 13, [3, 8], 18), ('cz', 2019, 18, [2], 13),
                ('cz', 2024, 10, [6], 13), ('sk', 2014, 11, [6], 4), ('sk', 2019, 3, [13], 4),
                ('sk', 2019, 24, [2, 5, 11, 12], 23), ('sk', 2024, 1, [15], 2)]:
            eid = f'{cc}:election:european-parliament:{year}'
            group = dict(name='A', list_number=number, candidates=max(20, max(gaps)), votes=10)
            election = dict(districts={'1': {}}, list_vote_target='list', results={'other_lists': [group]})
            elections = dict(country_code=cc, elections={eid: election})
            row = dict(candidate(other_list_name='A', preference_votes=10),
                       election_id=eid, district_code='1')
            data = dict(snapshot(), country_code=cc, candidacies={f'{cc}:candidacy:{uuid4()}': row})
            for gap in gaps:
                row['ballot_number'] = str(gap)
                with self.assertRaisesRegex(ValueError, 'list position'):
                    validate(data, elections)
                group['list_number'] = valid
                validate(data, elections)
                group['list_number'] = number
            row['ballot_number'] = str(group['candidates'] + len(gaps))
            validate(data, elections)
            row['ballot_number'] = str(gaps[0])
            row['election_id'] = eid[:-4] + ('2024' if year == 2019 else '2019')
            elections['elections'] = {row['election_id']: election}
            validate(data, elections)

    def test_romanian_independent_options_and_outcomes(self):
        for year, first, last, winner in [(2009, 8, 9, '8'), (2014, 16, 23, '22'),
                                          (2019, 14, 16, None), (2024, 13, 16, '15')]:
            eid = f'ro:election:european-parliament:{year}'
            election = dict(districts={'1': {}}, list_vote_target='list', seats=1,
                            results={'independents': dict(seats=int(winner is not None))})
            elections = dict(country_code='ro', elections={eid: election})
            row = dict(candidate(independent=True, elected_source=SOURCE), election_id=eid, district_code='1')
            data = dict(snapshot(), country_code='ro', candidacies={f'ro:candidacy:{uuid4()}': row})
            for number in range(first - 1, last + 2):
                row.update(ballot_number=str(number), elected=str(number) == winner)
                if number < first or number > last:
                    with self.assertRaisesRegex(ValueError, 'Romanian independent'):
                        validate(data, elections)
                    continue
                validate(data, elections)
                row['elected'] = not row['elected']
                with self.assertRaisesRegex(ValueError, 'Romanian independent'):
                    validate(data, elections)

    def test_cypriot_preferences_and_independent_votes_without_positions(self):
        election = dict(districts={'0': {}}, list_vote_target='list', results={
            'other_lists': [dict(name='A', candidates=3, votes=10)], 'independents': dict(votes=5)})

        def check(*rows):
            data = dict(snapshot(), country_code='cy', candidacies={
                f'cy:candidacy:{uuid4()}': dict(candidate(**row), election_id=eid, district_code='0')
                for row in rows})
            validate(data, dict(country_code='cy', elections={eid: election}))

        marks = dict(other_list_name='A', preference_votes=10)
        independent = dict(independent=True, votes=5)
        for year in (2004, 2009, 2014, 2024):
            eid = f'cy:election:european-parliament:{year}'
            check(marks, marks, independent)
            for row in (dict(marks, preference_votes=11), dict(marks, ballot_number='1'),
                        dict(independent, votes=6), dict(independent, ballot_number='13'),
                        dict(independent=True), dict(independent=True, preference_votes=1)):
                with self.assertRaises(ValueError):
                    check(row)
            with self.assertRaisesRegex(ValueError, 'preference votes'):
                check(marks, marks, dict(marks, preference_votes=1))

    def test_european_positions_and_types_of_personal_votes(self):
        for cc, year, target in [('lv', 2004, 'list'), ('lv', 2009, 'list'), ('lv', 2014, 'list'),
                                 ('lv', 2019, 'list'), ('lv', 2024, 'list'),
                                 ('mt', 2004, 'candidate'),
                                 ('mt', 2009, 'candidate'), ('mt', 2014, 'candidate'),
                                 ('mt', 2019, 'candidate'), ('mt', 2024, 'candidate'),
                                 ('nl', 1994, 'candidate'), ('nl', 1999, 'candidate'), ('nl', 2004, 'candidate'),
                                 ('nl', 2009, 'candidate'), ('nl', 2014, 'candidate'),
                                 ('nl', 2019, 'candidate'), ('nl', 2024, 'candidate'),
                                 ('pl', 2004, 'candidate'),
                                 ('pl', 2009, 'candidate'), ('pl', 2014, 'candidate'),
                                 ('pl', 2019, 'candidate'), ('pl', 2024, 'candidate'),
                                 ('lu', 1994, 'list_or_candidates'), ('lu', 1999, 'list_or_candidates'),
                                 ('lu', 2004, 'list_or_candidates'), ('lu', 2009, 'list_or_candidates'),
                                 ('lu', 2014, 'list_or_candidates'),
                                 ('lu', 2019, 'list_or_candidates'), ('lu', 2024, 'list_or_candidates')]:
            eid = f'{cc}:election:european-parliament:{year}'
            lists = [dict(name=name, list_number=n, candidates=10, votes=10)
                     for n, name in [(8, 'A'), (9, 'B')]]
            election = dict(districts={'1': {}, '3': {}}, list_vote_target=target,
                            results={'other_lists': lists}, valid_ballots=2)
            elections = dict(country_code=cc, elections={eid: election})

            def check(*rows):
                data = dict(snapshot(), country_code=cc, candidacies={
                    f'{cc}:candidacy:{uuid4()}': row for row in rows})
                validate(data, elections)

            a, b = [dict(candidate(other_list_name=name, ballot_number='1'),
                         election_id=eid, district_code='1') for name in ('A', 'B')]
            if cc == 'pl':
                lists[0].update(district_candidates={'1': 1, '3': 9})
                lists[1].update(district_candidates={'1': 10, '3': 0})
                check(a, dict(b, other_list_name='A', district_code='3'))
                gap = year == 2024
                check(dict(a, district_code='3', ballot_number='10' if gap else '7'))
                for code, number in [('3', '7' if gap else '10'), ('3', '11'), ('1', '2')]:
                    with self.assertRaisesRegex(ValueError, 'list position'):
                        check(dict(a, district_code=code, ballot_number=number))
            check(a, b)
            with self.assertRaisesRegex(ValueError, 'list position'):
                check(dict(a, ballot_number='11'))
            if target == 'candidate':
                check(dict(a, votes=10))
            else:
                with self.assertRaisesRegex(ValueError, 'individual vote'):
                    check(dict(a, votes=1))
            if cc != 'lu':
                with self.assertRaisesRegex(ValueError, 'preference votes'):
                    check(dict(a, preference_votes=1))
                continue
            maximum = 2 if year in (1994, 1999, 2004) else 4
            marks = [dict(a, person_id=str(uuid4()), ballot_number=str(i), preference_votes=maximum)
                     for i in range(1, 12 // maximum + 1)]
            check(*marks[:-1], dict(b, preference_votes=maximum))
            with self.assertRaisesRegex(ValueError, 'preference votes'):
                check(dict(a, preference_votes=maximum + 1))
            with self.assertRaisesRegex(ValueError, 'preference votes'):
                check(*marks)
            with self.assertRaisesRegex(ValueError, 'preference votes'):
                check(*marks[:-1], dict(b, preference_votes=maximum),
                      dict(b, person_id=str(uuid4()), ballot_number='2', preference_votes=1))

    def test_college_preferences_constituency_order_and_independent_options(self):
        for cc, year in [('be', 2004), ('be', 2009), ('be', 2014), ('be', 2019), ('be', 2024),
                         ('ie', 1994), ('ie', 1999), ('ie', 2004), ('ie', 2009), ('ie', 2014), ('ie', 2019), ('ie', 2024), ('ro', 2024)]:
            eid = f'{cc}:election:european-parliament:{year}'
            group = dict(name='A', candidates=5, votes=30, district_candidates={'1': 2, '2': 3},
                         district_votes={'1': 10, '2': 20})
            election = dict(districts={'1': {'candidates': 3}, '2': {'candidates': 4}}, seats=1,
                            list_vote_target='candidate' if cc == 'ie' else 'list',
                            results={'other_lists': [group], 'independents': dict(votes=10, seats=1)})
            elections = dict(country_code=cc, elections={eid: election})

            def check(*rows):
                data = dict(snapshot(), country_code=cc, candidacies={
                    f'{cc}:candidacy:{uuid4()}': row for row in rows})
                validate(data, elections)

            a = dict(candidate(other_list_name='A', ballot_number='1'), election_id=eid, district_code='1')
            b = dict(candidate(independent=True, ballot_number='1'), election_id=eid, district_code='1')
            if cc == 'be':
                first = dict(a, preference_votes=10)
                check(first, dict(first, ballot_number='2', person_id=str(uuid4())),
                      dict(first, district_code='2', person_id=str(uuid4()), preference_votes=20))
                with self.assertRaisesRegex(ValueError, 'preference votes'):
                    check(dict(a, preference_votes=11))
                with self.assertRaisesRegex(ValueError, 'list position'):
                    check(dict(a, ballot_number='3'))
            elif cc == 'ie':
                check(a, dict(b, district_code='2', votes=10))
                with self.assertRaisesRegex(ValueError, 'Duplicate ballot'):
                    check(a, b)
                for pos in ('01', '0', '4'):
                    with self.assertRaisesRegex(ValueError, 'Irish'):
                        check(dict(b, ballot_number=pos))
            else:
                win = dict(b, ballot_number='15', votes=10, elected=True, elected_source=SOURCE)
                check(win)
                check(dict(win, ballot_number='16', elected=False))
                for pos in ('12', '13', '17', '015'):
                    with self.assertRaisesRegex(ValueError, 'Romanian'):
                        check(dict(win, ballot_number=pos))

    def test_uk_candidate_votes_in_1994(self):
        eid = 'gb:election:european-parliament:1994'
        election = dict(districts={'01': {}, 'NI': {}}, list_vote_target='candidate',
                        results={'other_lists': [dict(name='A', votes=10, district_votes={'01': 7, 'NI': 3})]})
        elections = dict(country_code='gb', elections={eid: election})

        def check(row):
            validate(dict(snapshot(), country_code='gb', candidacies={f'gb:candidacy:{uuid4()}': row}), elections)

        row = dict(candidate(other_list_name='A', votes=7), election_id=eid, district_code='01')
        check(row)
        check(dict(row, district_code='NI', votes=3))
        with self.assertRaisesRegex(ValueError, 'exceed group'):
            check(dict(row, district_code='NI'))
        with self.assertRaisesRegex(ValueError, 'UK candidate votes'):
            check(dict(row, ballot_number='1'))
        with self.assertRaisesRegex(ValueError, 'UK candidate votes'):
            check({k: v for k, v in row.items() if k != 'votes'})
        election['list_vote_target'] = 'list'
        with self.assertRaisesRegex(ValueError, 'UK candidate votes'):
            check(row)

    def test_uk_regional_lists_and_northern_ireland_first_preferences(self):
        for year in (1999, 2004, 2009, 2014, 2019):
            with self.subTest(year=year):
                self.check_uk_ballots(f'gb:election:european-parliament:{year}')

    def check_uk_ballots(self, eid):
        groups = [dict(name=name, seats=2, votes=10, district_candidates={'L': 3, 'NI': 1},
                       district_seats={'L': 1, 'NI': 1}) for name in ('A', 'B')]
        districts = {'L': dict(list_vote_target='list'), 'NI': dict(list_vote_target='candidate', candidates=2)}
        election = dict(seats=4, districts=districts, results={'other_lists': groups})
        elections = dict(country_code='gb', elections={eid: election})

        def check(*rows):
            data = dict(snapshot(), country_code='gb', candidacies={
                f'gb:candidacy:{uuid4()}': row for row in rows})
            validate(data, elections)

        a = dict(candidate(other_list_name='A', ballot_number='1', elected=True, elected_source=SOURCE),
                 election_id=eid, district_code='L')
        b = dict(a, other_list_name='B', person_id=str(uuid4()))
        ni = dict(a, district_code='NI', votes=10, person_id=str(uuid4()))
        if eid.endswith((':1999', ':2004', ':2009')):
            with self.assertRaisesRegex(ValueError, 'Northern Ireland'):
                check(ni)
            del ni['ballot_number']
            with self.assertRaisesRegex(ValueError, 'Northern Ireland'):
                check({k: v for k, v in ni.items() if k != 'votes'})
            with self.assertRaisesRegex(ValueError, 'regional list position'):
                check(dict(a, ballot_number='2', elected=False))
        else:
            check(dict(a, ballot_number='2', elected=False))
            with self.assertRaisesRegex(ValueError, 'Duplicate ballot'):
                check(ni, dict(b, district_code='NI'))
        check(a, b, ni)
        for change in (dict(votes=1), dict(ballot_number='0'), dict(ballot_number='2'),
                       dict(ballot_number='4', elected=False), dict(elected=False)):
            with self.assertRaises(ValueError):
                check(dict(a, **change))
        with self.assertRaisesRegex(ValueError, 'Northern Ireland'):
            check(dict(ni, ballot_number='3'))
        districts['NI']['list_vote_target'] = 'list'
        with self.assertRaisesRegex(ValueError, 'regional ballot'):
            check(ni)

    def test_national_declaration_rows_are_per_list(self):
        for eid, declaration in NATIONAL_DECLARATIONS.items():
            cc = eid[:2]
            groups = [dict(name=name, seats=1) for name in ('A', 'B')]
            election = dict(districts={'1': {}}, list_vote_target='list', seats=2, results={'other_lists': groups})
            elections = dict(country_code=cc, elections={eid: election})
            row = dict(candidate(other_list_name='A', result_row=1, elected=True), election_id=eid,
                       district_code='1', source=declaration, elected_source=declaration)
            b = dict(row, person_id=str(uuid4()), other_list_name='B')
            data = dict(snapshot(), country_code=cc, sources=[SOURCE, declaration],
                        candidacies={f'{cc}:candidacy:{uuid4()}': r for r in (row, b)})
            validate(data, elections)
            if cc in ('gr', 'pt'):
                independent = dict(row, independent=True)
                del independent['other_list_name']
                with self.assertRaises(ValueError):
                    validate(dict(data, candidacies={f'{cc}:candidacy:{uuid4()}': independent}), elections)
            for change in (dict(source=SOURCE), dict(elected_source=SOURCE), dict(elected=False),
                           dict(result_row=2), dict(votes=1), dict(ballot_number='1'), dict(other_list_name='A')):
                with self.assertRaises(ValueError):
                    validate(dict(data, candidacies={f'{cc}:candidacy:{uuid4()}': r for r in (row, dict(b, **change))}),
                             elections)

    def test_district_declaration_rows_are_per_list(self):
        for eid, declaration in DISTRICT_DECLARATIONS.items():
            cc = eid[:2]
            groups = [dict(name=name, seats=3, district_seats={'I': 2, 'II': 1}) for name in ('A', 'B')]
            election = dict(districts={'I': {}, 'II': {}}, list_vote_target='list', seats=6,
                            results={'other_lists': groups})
            elections = dict(country_code=cc, elections={eid: election})

            def check(*rows):
                data = dict(snapshot(), country_code=cc, sources=[SOURCE, *DISTRICT_DECLARATIONS.values(), second],
                            candidacies={f'{cc}:candidacy:{uuid4()}': row for row in rows})
                validate(data, elections)

            second = 'https://www.gazzettaufficiale.it/eli/id/1994/07/21/094A4688/sg'
            a = dict(candidate(other_list_name='A', result_row=1, elected=True), election_id=eid,
                     district_code='I', source=declaration, elected_source=declaration)
            b = dict(a, person_id=str(uuid4()))
            check(a, dict(b, district_code='II'))
            check(a, dict(b, other_list_name='B'))
            check(a, dict(b, result_row=2))
            if eid == 'it:election:european-parliament:1994':
                groups[0]['name'] = 'Partito Democratico della Sinistra'
                vacancy = dict(a, other_list_name=groups[0]['name'])
                check(dict(vacancy, source=second, elected_source=second))
                with self.assertRaisesRegex(ValueError, 'Italian proclamation'):
                    check(vacancy)
                with self.assertRaisesRegex(ValueError, 'Italian proclamation'):
                    check(dict(vacancy, result_row=2, source=second, elected_source=second))
                groups[0]['name'] = 'A'
            with self.assertRaisesRegex(ValueError, 'Duplicate .* (?:proclamation|result) row'):
                check(a, b)
            other = next(url for key, url in DISTRICT_DECLARATIONS.items() if key != eid)
            with self.assertRaisesRegex(ValueError, 'Invalid .* (?:proclamation|result) row'):
                check(dict(a, source=other, elected_source=other))
            for change in (dict(source=SOURCE), dict(elected_source=SOURCE), dict(elected=False),
                           dict(result_row=2, district_code='II'), dict(votes=1), dict(ballot_number='1')):
                with self.assertRaises(ValueError):
                    check(dict(a, **change))

    def test_latvian_positions_and_seats_are_local_to_a_list_and_district(self):
        eid = 'lv:election:parliament:2022'
        lists = [dict(name=name, seats=2, district_seats={'1': 1, '2': 1},
                      district_candidates={'1': 4, '2': 3}) for name in ('A', 'B')]
        election = dict(seats=4, districts={'1': {}, '2': {}}, list_vote_target='list',
                        results={'other_lists': lists})
        elections = {'country_code': 'lv', 'elections': {eid: election}}
        rows = [dict(candidate(other_list_name=name, ballot_number='3', elected=True, elected_source=SOURCE),
                     election_id=eid, district_code=d) for name, d in [('A', '1'), ('B', '1'), ('A', '2')]]
        data = dict(snapshot(), country_code='lv',
                    candidacies={f'lv:candidacy:{uuid4()}': row for row in rows})
        validate(data, elections)
        rows[2]['district_code'] = '1'
        with self.assertRaisesRegex(ValueError, 'Duplicate ballot'):
            validate(data, elections)
        rows[2]['ballot_number'] = '4'
        with self.assertRaisesRegex(ValueError, 'Elected candidates'):
            validate(data, elections)
        for value in ('0', '01', '5', None):
            if value is None:
                del rows[2]['ballot_number']
            else:
                rows[2]['ballot_number'] = value
            with self.assertRaisesRegex(ValueError, 'district list position'):
                validate(data, elections)

    def test_latvian_withdrawal_does_not_renumber_later_positions(self):
        row = dict(candidate(other_list_name='List'), district_code='3')
        data = dict(snapshot(), country_code='lv', candidacies={f'lv:candidacy:{uuid4()}': row})
        group = dict(name='List', list_number=9, district_candidates={'3': 15})
        election = dict(districts={'3': {}}, results={'other_lists': [group]})
        for year, valid, invalid in [(2010, '7', '16'), (2011, '7', '16'), (2014, '7', '16'), (2018, '7', '16'),
                                     (2022, '16', '7'), (2026, '7', '16')]:
            eid = f'lv:election:parliament:{year}'
            elections = {'country_code': 'lv', 'elections': {eid: election}}
            row.update(election_id=eid, ballot_number=valid)
            validate(data, elections)
            row['ballot_number'] = invalid
            with self.assertRaisesRegex(ValueError, 'district list position'):
                validate(data, elections)

    def test_latvian_2010_registration_excludes_one_original_position(self):
        eid = 'lv:election:parliament:2010'
        row = dict(candidate(other_list_name='List'), election_id=eid, district_code='4', ballot_number='13')
        data = dict(snapshot(), country_code='lv', candidacies={f'lv:candidacy:{uuid4()}': row})
        group = dict(name='List', list_number=13, district_candidates={'4': 12})
        election = dict(districts={'4': {}}, results={'other_lists': [group]})
        elections = {'country_code': 'lv', 'elections': {eid: election}}
        validate(data, elections)
        for number in ('9', '14'):
            row['ballot_number'] = number
            with self.assertRaisesRegex(ValueError, 'district list position'):
                validate(data, elections)

    def test_council_results_use_local_numbers_and_seat_limits(self):
        eid = 'ee:election:municipal:2025'
        councils = {code: {'district_candidates': {'1': 2, '2': 1}, 'seats': 1}
                    for code in ('0001', '0002')}
        results = {'alliances': {'candidates': 3, 'votes': 12, 'seats': 2},
                   'independents': {'candidates': 3, 'votes': 1, 'seats': 0}}
        self.data['elections'][eid] = dict(seats=2, mandates_by_type={'district': 2},
                                          municipal=dict(councils=councils, results=results))
        a = dict(candidate(alliance=True, votes=6, elected=True, elected_source=SOURCE),
                 election_id=eid, council_code='0001', district_code='1',
                 ballot_number='101', mandate_type='district')
        b = dict(a, person_id=str(uuid4()), council_code='0002')
        validate(snapshot(a, b), self.data)
        for change in [dict(council_code='0003'), dict(council_code='1'), dict(district_code='3'),
                       dict(votes=7), dict(independent=True), dict(alliance=False)]:
            with self.subTest(change=change), self.assertRaises(ValueError):
                validate(snapshot(a, {**b, **change}), self.data)
        for field in ('council_code', 'ballot_number'):
            with self.assertRaises(ValueError):
                validate(snapshot({k: v for k, v in a.items() if k != field}), self.data)
        with self.assertRaisesRegex(ValueError, 'Duplicate ballot'):
            validate(snapshot(a, dict(b, council_code='0001', district_code='2')), self.data)
        with self.assertRaisesRegex(ValueError, 'exceed published'):
            validate(snapshot(a, dict(b, council_code='0001', district_code='2', ballot_number='102')), self.data)
        with self.assertRaises(ValueError):
            validate(snapshot(candidate(council_code='0001', independent=True, ballot_number='101')), self.data)

    def test_partial_counts_cannot_exceed_published_totals(self):
        a, b = candidate(independent=True), candidate(party_id=PARTY)
        for scope in [self.election, self.election['districts']['4'], self.election['results']['independents']]:
            scope['candidates'] = 1
            validate(snapshot(a), self.data)
            with self.assertRaisesRegex(ValueError, 'candidate count'):
                validate(snapshot(a, candidate(independent=True)), self.data)
            del scope['candidates']
        self.election['results']['independents']['candidates'] = 1
        validate(snapshot(a, b), self.data)
        self.election['districts']['4']['candidates'] = 1
        with self.assertRaisesRegex(ValueError, 'candidate count'):
            validate(snapshot(a, b), self.data)

    @patch.dict('validate.CANDIDATE_LISTS', {ELECTION: SOURCE})
    def test_candidate_list_evidence(self):
        self.election['candidates'] = 2
        row = dict(election_id=ELECTION, source=SOURCE, candidate_list_row=1, person_id=str(uuid4()))
        other = dict(row, person_id=str(uuid4()), candidate_list_row=2)
        validate(snapshot(row, other), self.data)
        for change in [{'candidate_list_row': 0}, {'candidate_list_row': 3}, {'candidate_list_row': 1.5},
                       {'district_code': '4'}, {'votes': 0}, {'independent': True},
                       {'elected': True, 'elected_source': SOURCE}]:
            with self.assertRaises(ValueError):
                validate(snapshot({**row, **change}), self.data)
        with self.assertRaisesRegex(ValueError, 'Duplicate candidate list row'):
            validate(snapshot(row, dict(other, candidate_list_row=1)), self.data)
        with self.assertRaisesRegex(ValueError, 'Duplicate person'):
            validate(snapshot(row, dict(other, person_id=row['person_id'])), self.data)
        with self.assertRaisesRegex(ValueError, 'candidate count'):
            validate(snapshot(row, other, candidate(independent=True)), self.data)
        wrong = 'https://example.org/biography'
        with self.assertRaisesRegex(ValueError, 'candidate list source'):
            validate(dict(snapshot(dict(row, source=wrong)), sources=[wrong]), self.data)
        del row['person_id']
        with self.assertRaises(ValueError):
            validate(snapshot(row), self.data)

    def test_group_counts_are_scoped_to_the_district(self):
        group = self.election['results']['parties'][PARTY]
        group['district_candidates'] = {'4': 1, '5': 1}
        a, b = candidate(party_id=PARTY), candidate(party_id=PARTY)
        with self.assertRaisesRegex(ValueError, 'candidate count'):
            validate(snapshot(a, b), self.data)
        b['district_code'] = '5'
        validate(snapshot(a, b, candidate(independent=True)), self.data)
        group['district_candidates']['5'] = 0
        with self.assertRaisesRegex(ValueError, 'candidate count'):
            validate(snapshot(b), self.data)
        del group['district_candidates']
        validate(snapshot(b), self.data)

    def test_separate_person_and_candidacy_ids(self):
        row = candidate(independent=True)
        data = snapshot(row)
        row['person_id'] = next(iter(data['candidacies'])).split(':')[-1]
        with self.assertRaisesRegex(ValueError, 'UUID'):
            validate(data, self.data)

    def test_election_outcomes_and_mandate_types(self):
        self.election.update(candidates=2, seats=1, mandates_by_type={'district': 1, 'personal': 0})
        self.election['results']['parties'][PARTY]['seats'] = 1
        self.election['districts']['4'].update(allocated_seats=0, elected_candidates=1)
        winner = candidate(party_id=PARTY, elected=True, mandate_type='district', elected_source=SOURCE)
        other = candidate(independent=True, elected=False, elected_source=SOURCE)
        validate(snapshot(winner, other), self.data)
        validate(snapshot(other), self.data)
        for change in [{'elected': False}, {'elected': 1}, {'mandate_type': 'personal'},
                       {'mandate_type': 'reserve'}, {'elected_source': 'https://example.org/unlisted'}]:
            with self.assertRaises(ValueError):
                validate(snapshot({**winner, **change}), self.data)
        for field in ('elected', 'elected_source', 'mandate_type'):
            with self.assertRaises(ValueError):
                validate(snapshot({k: v for k, v in winner.items() if k != field}), self.data)
        with self.assertRaisesRegex(ValueError, 'every seat'):
            validate(snapshot(other, dict(other, person_id=str(uuid4()))), self.data)
        with self.assertRaisesRegex(ValueError, 'exceed published'):
            validate(snapshot(winner, dict(winner, person_id=str(uuid4()))), self.data)
        for group, field in [(self.election['results']['parties'][PARTY], 'seats'),
                             (self.election['districts']['4'], 'elected_candidates')]:
            group[field] = 0
            with self.assertRaisesRegex(ValueError, 'exceed published'):
                validate(snapshot(winner), self.data)
            group[field] = 1

    def test_initial_winner_without_mandate_types(self):
        self.election.update(candidates=2, seats=1)
        self.election['results']['parties'][PARTY]['seats'] = 1
        winner = candidate(party_id=PARTY, elected=True, elected_source=SOURCE)
        validate(snapshot(winner, candidate(independent=True)), self.data)
        with self.assertRaisesRegex(ValueError, 'mandate type'):
            validate(snapshot(dict(winner, mandate_type='district')), self.data)

    def test_list_only_ballots(self):
        self.election['list_vote_target'] = 'list'
        validate(snapshot(candidate(party_id=PARTY), candidate(independent=True, votes=1)), self.data)
        for group in [dict(party_id=PARTY), dict(other_list_name='List A')]:
            for votes in (0, 1):
                with self.assertRaisesRegex(ValueError, 'List-only'):
                    validate(snapshot(candidate(**group, votes=votes)), self.data)

    def test_partial_votes_cannot_exceed_group_totals(self):
        rows = [candidate(party_id=PARTY, votes=6), candidate(party_id=PARTY, votes=3)]
        with self.assertRaises(ValueError):
            validate(snapshot(*rows), self.data)
        del self.election['results']['parties'][PARTY]['district_votes']
        validate(snapshot(*rows), self.data)
        with self.assertRaises(ValueError):
            validate(snapshot(*rows, candidate(party_id=PARTY, votes=2)), self.data)

    @unittest.skipUnless(ELECTIONS.is_file(), 'Check out elections alongside candidacies')
    def test_estonian_aggregate_links(self):
        elections = load(ELECTIONS)
        alliance = candidate(other_list_name='VL Isamaa')
        alliance['election_id'] = 'ee:election:parliament:1992'
        validate(snapshot(alliance, candidate(party_id=PARTY), candidate(independent=True)), elections)
