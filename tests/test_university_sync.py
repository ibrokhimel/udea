"""Synthetic fixtures only; no browser, network, credentials or real students."""
import copy
import importlib.util
import json
from pathlib import Path
import sys
import tempfile
import unittest

SCRIPTS = Path(__file__).resolve().parents[1] / 'scripts'
sys.path.insert(0, str(SCRIPTS))


def exporter():
    spec = importlib.util.spec_from_file_location('university_sync', SCRIPTS / 'university_sync.py')
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


def fixture():
    return {'account_info': {'username': 'SYNTHETIC-001', 'firstname': 'Zoë',
            'lastname': 'Ўзбекистон', 'current_enrollment': {'level': 4},
            'homeaddress': 'FORBIDDEN', 'contactphone': 'FORBIDDEN'},
            'modules': [{'id': 1, 'title': 'Synthetic Design',
                         'module': {'code': 'SYN101'}, 'assessment_criteria': []}]}


class NormalizationTests(unittest.TestCase):
    def test_profile_unicode_allowlist_and_academic_level(self):
        u = exporter()
        raw = fixture()
        raw['account_info']['firstname'] = {'password': 'FORBIDDEN'}
        raw['modules'][0]['module']['jwt'] = 'FORBIDDEN'
        raw['modules'][0]['assessment_criteria'] = [{'id': 2, 'materials': [{'jwt': 'FORBIDDEN'}],
                                                    'component_type': {'label': 'Exam', 'phone': 'FORBIDDEN'}}]
        data = u.normalize(raw, fetched_at='2026-01-01T00:00:00+00:00')
        self.assertNotIn('FORBIDDEN', json.dumps(data))
        self.assertIsNone(data['profile']['firstname'])
        self.assertEqual(data['profile']['lastname'], 'Ўзбекистон')
        self.assertEqual(data['profile']['academic_level'], 4)
        self.assertNotIn('year_of_study', data['profile'])
        self.assertEqual(raw['account_info']['homeaddress'], 'FORBIDDEN')

    def test_dates_week_bounds_deadline_order_and_unknown_categories(self):
        u = exporter()
        raw = fixture()
        raw['upcoming_deadlines'] = [
            {'code': 'B', 'title': 'Later', 'date': 1767225600000},
            {'code': 'A', 'title': 'Unknown', 'date': 'bad'},
            {'code': 'C', 'title': 'Earlier', 'date': 1767139200000}]
        raw['timetable'] = {'tw_start_date': 1766966400000, 'tw_end_date': 1767484800000,
                            'monday': [{'period': {'starttime': '8:00', 'endtime': '9:00'},
                                        'teacher': {'teacherName': 'Synthetic Teacher', 'teacherMobile': 'FORBIDDEN'}}]}
        raw['modules'][0]['assessment_criteria'] = [{'start_date': 1767225600000}]
        data = u.normalize(raw, fetched_at='2026-01-01T00:00:00+00:00')
        self.assertEqual([d['code'] for d in data['deadlines']], ['C', 'B', 'A'])
        self.assertEqual(data['deadlines'][1]['timestamp']['local'], '2026-01-01T05:00:00+05:00')
        self.assertEqual(data['timetable']['week_start']['epoch_ms'], 1766966400000)
        self.assertEqual(data['timetable']['week_end']['epoch_ms'], 1767484800000)
        self.assertEqual(data['modules'][0]['assessments'][0]['timestamp']['source_field'], 'assessment.start_date')
        self.assertEqual(data['provenance']['attendance']['status'], 'unknown')
        self.assertTrue(data['warnings'])
        self.assertNotIn('FORBIDDEN', json.dumps(data))
        for invalid in (None, True, 'NaN', 1e100, 1767225600, float('nan')):
            self.assertIsNone(u.epoch(invalid, 'test')['local'])
        raw['attendance_info'] = []
        self.assertEqual(u.normalize(raw)['provenance']['attendance']['status'], 'empty_confirmed')

    def test_publish_atomic_history_consistent_markdown_and_failure(self):
        from unittest.mock import patch
        u = exporter()
        with tempfile.TemporaryDirectory() as name:
            root = Path(name)
            self.assertIsNone(u.latest_bundle(root))
            with patch.object(u, 'collect_dashboard', return_value=fixture()):
                first = u.sync(root)
                second = u.sync(root)
            self.assertTrue((first / 'index.md').is_file())
            self.assertEqual(first.parent, root / '_personal' / 'snapshots')
            self.assertEqual(first, second, 'unchanged payload should not duplicate content')
            data = json.loads((second / 'university.json').read_text(encoding='utf-8'))
            self.assertEqual(data['profile']['firstname'], 'Zoë')
            for category in ('profile', 'modules', 'attendance', 'deadlines', 'timetable'):
                md = (second / (category + '.md')).read_text(encoding='utf-8')
                self.assertIn(json.dumps(data[category], ensure_ascii=False, indent=2, sort_keys=True), md)
                self.assertIn(data['fetched_at'], md)
            before = (root / '_personal/latest.json').read_bytes()
            for broken in (RuntimeError('Synthetic failure'), {'account_info': {}, 'modules': []}):
                with patch.object(u, 'collect_dashboard', side_effect=broken if isinstance(broken, Exception) else None,
                                  return_value=broken):
                    with self.assertRaises((RuntimeError, ValueError)):
                        u.sync(root)
                self.assertEqual((root / '_personal/latest.json').read_bytes(), before)
            changed = fixture()
            changed['account_info']['firstname'] = 'Synthetic changed'
            with patch.object(u, 'collect_dashboard', return_value=changed):
                third = u.sync(root)
            self.assertNotEqual(first, third)
            self.assertEqual(u.latest_bundle(root), third)
            self.assertTrue(first.exists())
            files = [p.name for p in (root / '_personal').rglob('*') if p.is_file()]
            self.assertNotIn('raw.json', files)
            self.assertFalse(any(n.startswith('.stage') for n in files))

    def test_browser_collector_sentinel_and_fail_closed(self):
        from unittest.mock import patch
        import udea_manager
        u = exporter()
        expected = fixture()
        with patch.object(udea_manager, 'browser_command', return_value='noise\nUNIVERSE_EXPORT=' + json.dumps(expected) + '\n') as run:
            self.assertEqual(u.collect_dashboard(), expected)
            self.assertIn('localStorage.token', run.call_args.args[0])
            self.assertIn('location.search', run.call_args.args[0])
            self.assertNotIn('1783274', run.call_args.args[0])
        for invalid in ('', 'UNIVERSE_EXPORT={bad}', 'UNIVERSE_EXPORT=null', 'UNIVERSE_EXPORT=' + 'x' * 1000001):
            with patch.object(udea_manager, 'browser_command', return_value=invalid):
                with self.assertRaises(RuntimeError):
                    u.collect_dashboard()

    def test_browser_projection_allowlist_executes_without_secrets(self):
        import subprocess
        u = exporter()
        raw = fixture()
        raw['modules'][0]['assessment_criteria'] = [{'materials': [{'jwt': 'FORBIDDEN'}],
                                                    'component_type': {'label': 'Exam', 'password': 'FORBIDDEN'}}]
        raw['timetable'] = {'monday': [{'teacher': {'teacherName': 'Synthetic', 'teacherMobile': 'FORBIDDEN'}}]}
        script = 'const project=' + u.PROJECT_JS + ';console.log(JSON.stringify(project(' + json.dumps(raw) + ',' + json.dumps(u.BROWSER_SCHEMA) + ')));'
        result = subprocess.run(['node', '-e', script], capture_output=True, text=True, check=True)
        projected = json.loads(result.stdout)
        self.assertNotIn('FORBIDDEN', result.stdout)
        self.assertEqual(projected['account_info']['firstname'], 'Zoë')
        self.assertNotIn('attendance_info', projected, 'missing categories must remain unknown')
        self.assertNotIn('materials', projected['modules'][0]['assessment_criteria'][0])

    def test_stable_entrypoint_and_failed_publish_keep_previous(self):
        from unittest.mock import patch
        u = exporter()
        with tempfile.TemporaryDirectory() as name:
            root = Path(name)
            with patch.object(u, 'collect_dashboard', return_value=fixture()):
                first = u.sync(root)
            entry = root / '_personal/index.md'
            self.assertIn('latest.json', entry.read_text(encoding='utf-8'))
            self.assertIn('snapshots/', entry.read_text(encoding='utf-8'))
            original = entry.read_bytes()
            changed = fixture()
            changed['account_info']['username'] = 'SYNTHETIC-002'
            with patch.object(u, 'collect_dashboard', return_value=changed), patch.object(u, 'render_bundle', side_effect=OSError('Synthetic disk failure')):
                with self.assertRaises(OSError):
                    u.sync(root)
            self.assertEqual(u.latest_bundle(root), first)
            self.assertEqual(entry.read_bytes(), original)
            self.assertFalse(list((root / '_personal/snapshots').glob('.stage-*')))

    def test_context_provenance_display_staff_and_bad_rows(self):
        u = exporter()
        raw = fixture()
        raw['_source'] = {'academic_year_id': '123456', 'semester': '2', 'jwt': 'FORBIDDEN'}
        raw['modules'][0]['module_teachers_str'] = 'Synthetic Teacher'
        raw['modules'][0]['credit'] = float('nan')
        data = u.normalize(raw)
        self.assertEqual(data['modules'][0]['module_teachers_str'], 'Synthetic Teacher')
        self.assertIsNone(data['modules'][0]['credit'])
        self.assertEqual(data['provenance']['modules']['source'], u.API + '?academic_year_id=123456&semester=2')
        self.assertNotIn('FORBIDDEN', u.canonical(data))
        for invalid in ({}, {'account_info': {'username': 'Synthetic'}, 'modules': [None]},
                        {'account_info': [], 'modules': []}):
            with self.assertRaises(ValueError):
                u.normalize(invalid)

    def test_cli_uses_saved_destination_and_prints_no_personal_values(self):
        from unittest.mock import patch
        from contextlib import redirect_stdout
        import io
        import udea_manager
        u = exporter()
        with tempfile.TemporaryDirectory() as name:
            root = Path(name)
            config = root / 'manager.json'
            config.write_text(json.dumps({'destination': str(root / 'materials')}), encoding='utf-8')
            out = io.StringIO()
            with patch.object(udea_manager, 'default_config', return_value=config), patch.object(u, 'collect_dashboard', return_value=fixture()), redirect_stdout(out):
                self.assertEqual(u.main([]), 0)
            self.assertIsNotNone(u.latest_bundle(root / 'materials'))
            self.assertNotIn('SYNTHETIC-001', out.getvalue())
            self.assertNotIn('Zoë', out.getvalue())
            self.assertIn('modules=1', out.getvalue())

    def test_markdown_has_readable_profile_and_academic_tables(self):
        u = exporter()
        raw = fixture()
        raw['timetable'] = {'monday': [{'period': {'starttime': '8:00', 'endtime': '9:00'},
                                      'subject': {'name': 'Synthetic Design'}, 'classroom': {'name': 'Test room'},
                                      'teacher': {'teacherName': 'Synthetic Teacher'}}]}
        with tempfile.TemporaryDirectory() as name:
            root=Path(name);u.render_bundle(root,u.normalize(raw))
            self.assertIn('- **Student number:** SYNTHETIC-001',(root/'profile.md').read_text(encoding='utf-8'))
            for file,heading in [('timetable.md','| Day | Time | Module | Teacher | Room |'),
                                 ('deadlines.md','| Local assessment date | Module | Type |'),
                                 ('modules.md','| Code | Module | Credits | Teachers |'),
                                 ('attendance.md','| Module | Absent hours |')]:
                self.assertIn(heading,(root/file).read_text(encoding='utf-8'))

    def test_refuses_git_destinations_before_browser_collection(self):
        from unittest.mock import patch
        u = exporter()
        with tempfile.TemporaryDirectory() as name:
            root = Path(name)
            (root / '.git').mkdir()
            with patch.object(u, 'collect_dashboard') as collect:
                with self.assertRaises(ValueError):
                    u.sync(root / 'nested')
                collect.assert_not_called()
            with patch.object(u, 'collect_dashboard') as collect:
                with self.assertRaises(ValueError):
                    u.sync(SCRIPTS.parent)
                collect.assert_not_called()


if __name__ == '__main__':
    unittest.main()
