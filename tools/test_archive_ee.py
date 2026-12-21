from pathlib import Path
import tempfile
import unittest

import archive_ee
from archive_ee import collect, stage


PARTY = 'ee:reg:00000001'


def table(year, label, number, votes):
    if year <= 2007:
        return (f'<tr><td>{label}</td><td>I</td><td>II</td></tr>'
                f'<tr><td>1) nr.</td><td>{number}</td><td>Tõst Example</td>'
                f'<td>:</td><td>{votes}</td><td>=</td><td>0</td></tr>').encode('utf8' if year == 2007 else 'latin1')
    if year == 2019:
        prefix = f'<p>{label}</p><table class="table details table-striped">'
        header = ['Reg nr', 'Kandidaadi nimi', 'Hääli kokku']
        cells = [number, 'Test Example', votes]
    elif year == 2015:
        prefix = f'<table class="mandates detailed-party"><tr><th>{label}</th></tr>'
        header = ['Jrk nr', 'Reg nr', 'Kandidaat', 'Kokku']
        cells = ['1)', number, 'Test Example', votes]
    else:
        prefix = '<table class="dataTable">'
        header = [label, 'Hääli']
        cells = ['1)', number, 'Test Example', f'{votes} =']
    return (prefix + '<tr>' + ''.join(f'<th>{v}</th>' for v in header) + '</tr><tr>'
            + ''.join(f'<td>{v}</td>' for v in cells) + '</tr></table>').encode()


def election(year):
    return {'country_code': 'ee', 'elections': {f'ee:election:parliament:{year}': {
        'districts': {'1': {'candidates': 2}}, 'valid_ballots': 1234, 'candidates': 2,
        'results': {'parties': {PARTY: {'name': 'Test List', 'votes': 1234, 'candidates': 1,
                                        'district_votes': {'1': 1234}}},
                    'independents': {'votes': 0, 'candidates': 1, 'district_votes': {'1': 0}}}}}}


class ArchiveTest(unittest.TestCase):
    def test_formats_and_namesakes(self):
        for year in archive_ee.SOURCES:
            with self.subTest(year=year):
                raw = table(year, 'TEST LIST', 101, '1 234') + table(year, 'Üksikkandidaadid', 102, 0)
                data = collect(year, election(year), lambda url: raw)
                a, b = data['pending'].values()
                self.assertEqual(a['ballot_name'], b['ballot_name'])
                self.assertEqual(a['party_id'], PARTY)
                self.assertTrue(b['independent'])
                self.assertNotIn('person_id', a)
                self.assertEqual((a['votes'], b['votes']), (1234, 0))
                route = '1010000' if year <= 2007 else ('5376' if year == 2011 else '-1')
                self.assertIn(route, a['source'])
                if year <= 2007:
                    self.assertEqual(a['ballot_name'], 'Tõst Example')

    def test_archive_codes_and_historical_list(self):
        self.assertIn('10000000.html', archive_ee.district_url(2007, '12'))
        self.assertIn('htl_1050000.stm', archive_ee.district_url(1999, '3'))
        data = election(1995)
        results = data['elections']['ee:election:parliament:1995']['results']
        results['other_lists'] = [dict(results['parties'].pop(PARTY), name='VL Neljas Jõud')]
        raw = table(1995, 'KunRoh', 101, 1234) + table(1995, 'Üksikkandidaadid', 102, 0)
        row = collect(1995, data, lambda url: raw)['pending']['101']
        self.assertEqual(row['other_list_name'], 'VL Neljas Jõud')
        self.assertNotIn('party_id', row)
        with self.assertRaises(ValueError):
            collect(1995, data, lambda url: raw.replace(b'KunRoh', b'Unknown'))

    def test_disputed_groups_require_review(self):
        data = election(1992)
        row = data['elections']['ee:election:parliament:1992']
        row['districts'] = {'12': {}}
        self.assertIn('htl_9000000.stm', archive_ee.district_url(1992, '12'))
        with self.assertRaisesRegex(ValueError, 'Recheck'):
            collect(1992, data, lambda url: b'changed')
        data = election(1999)
        row = data['elections']['ee:election:parliament:1999']
        row['candidates'] = 1885
        raw = table(1999, 'TEST LIST', 101, 1234) + table(1999, 'Üksikkandidaadid', 102, 0)
        with self.assertRaisesRegex(ValueError, '1999 list coverage'):
            collect(1999, data, lambda url: raw)

    def test_refuse_unknown_incomplete_or_conflicting_rows(self):
        a = table(2019, 'TEST LIST', 101, '1 234')
        b = table(2019, 'Üksikkandidaadid', 102, 0)
        for raw in [a, a + a, a + b.replace(b'102', b'101'), a + b.replace(b'102', b'1234567'),
                    a.replace(b'LIST', b'OTHER') + b, a.replace(b'1 234', b'1233') + b,
                    table(2019, 'TEST LIST', 101, 1233) + table(2019, 'Üksikkandidaat', 102, 1)]:
            with self.assertRaises(ValueError):
                collect(2019, election(2019), lambda url: raw)

    def test_private_stage_never_replaces(self):
        raw = table(2019, 'TEST LIST', 101, 1234) + table(2019, 'Üksikkandidaat', 102, 0)
        data = collect(2019, election(2019), lambda url: raw)
        with tempfile.TemporaryDirectory(dir=Path.home()) as folder:
            path = Path(folder) / 'pending.json'
            report = stage(data, path)
            self.assertNotIn('Example', str(report))
            self.assertEqual(report['candidacies'], 2)
            self.assertFalse(path.stat().st_mode & 0o077)
            before = path.read_bytes()
            self.assertEqual(stage(data, path), report)
            data['pending']['101']['ballot_name'] = 'Changed'
            with self.assertRaises(ValueError):
                stage(data, path)
            self.assertEqual(path.read_bytes(), before)
            (Path(folder) / '.git').mkdir()
            with self.assertRaises(ValueError):
                stage(data, Path(folder) / 'other.json')
