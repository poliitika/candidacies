from pathlib import Path
import tempfile
import unittest

import archive_ee
from archive_ee import collect, stage


PARTY = 'ee:reg:00000001'


def table(year, label, number, votes):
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
                self.assertIn('5376' if year == 2011 else '-1', a['source'])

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
        with tempfile.TemporaryDirectory() as folder:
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
