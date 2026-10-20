import sys
import unittest
import tempfile
from pathlib import Path
from unittest.mock import patch

sys.path.insert(0, str(Path(__file__).parents[1] / 'scripts'))


class ManagerTests(unittest.TestCase):
    def test_exit_and_invalid_input_are_offline(self):
        import udea_manager as m
        for answers in [('0',), ('bad', '0')]:
            output = []
            with tempfile.TemporaryDirectory() as tmp, patch('subprocess.run', side_effect=AssertionError('network')):
                it = iter(answers)
                self.assertEqual(m.run(Path(tmp), input_fn=lambda _: next(it), output=output.append), 0)
            self.assertTrue(any('Cached inventory' in line for line in output))
            if len(answers) > 1:
                self.assertTrue(any('Invalid' in line for line in output))

    def test_module_selection_and_video_filter(self):
        import udea_manager as m
        modules = ['Alpha', 'Beta']
        self.assertEqual(m.select_modules('1,2', modules), modules)
        self.assertEqual(m.select_modules('all', modules), modules)
        for text in ('0', '3', '-1', '1,no', ''):
            with self.assertRaises(ValueError):
                m.select_modules(text, modules)
        rows = [{'module': 'Alpha', 'name': 'A.PDF'},
                {'module': 'Alpha', 'name': 'movie.MP4'},
                {'module': 'Beta', 'name': 'other.txt'}]
        self.assertEqual(m.filter_items(rows, ['Alpha'], True), rows[:1])
        self.assertEqual(m.filter_items(rows, modules, False), rows)

    def test_stats_count_entries_actual_bytes_and_unique_hashes_offline(self):
        import udea_manager as m
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            (root / 'Alpha').mkdir()
            (root / 'Alpha/a.pdf').write_bytes(b'abc')
            (root / 'Alpha/b.pdf').write_bytes(b'abc')
            rows = [{'key': str(i), 'module': 'Alpha', 'name': n, 'path': 'Alpha/' + n}
                    for i, n in enumerate(['a.pdf', 'b.pdf', 'missing.mp4'])]
            stats = m.module_stats(root, rows, {x['key']: x for x in rows})['Alpha']
            self.assertEqual(stats, {'lms_entries': 3, 'local_entries': 2,
                                    'local_files': 2, 'disk_bytes': 6,
                                    'unique_sha256': 1, 'types': {'.pdf': 2}})
            (root / '_sync').mkdir()
            m.refresh.save_json(root / '_sync/inventory-latest.json', [])
            self.assertIn('seconds old', m.cache_label(root))
            with patch('subprocess.run', side_effect=AssertionError('network')):
                answers = iter(['3', '0'])
                out = []
                m.run(root, input_fn=lambda _: next(answers), output=out.append)
                self.assertTrue(any('Local statistics' in x for x in out))

    def test_metadata_check_preserves_cache_on_failure_and_never_transfers(self):
        import udea_manager as m
        import subprocess
        source = [{'module': 'A', 'lessons': [{'name': 'W', 'materials': [
            {'id': 1, 'original_name': 'a.pdf', 'original_url': 'https://api.edulab.app/a'}]}]}]
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            cache = root / '_sync/inventory-latest.json'
            m.refresh.save_json(cache, source)
            before = cache.read_bytes()
            with patch.object(m.refresh.shutil, 'which', return_value='browser-use'), \
                 patch.object(m.refresh.subprocess, 'run', return_value=subprocess.CompletedProcess([], 1, '', 'private error')):
                with self.assertRaisesRegex(RuntimeError, 'Browser inventory failed'):
                    m.refresh.collect_inventory(root)
            self.assertEqual(cache.read_bytes(), before)
            changed = [{'key': 'a', 'name': 'renamed', 'url': 'u', 'module': 'A', 'folder': 'W'},
                       {'key': 'b', 'name': 'new'}]
            old = [{'key': 'a', 'name': 'old', 'url': 'u', 'module': 'A', 'folder': 'W'},
                   {'key': 'c', 'name': 'gone'}]
            self.assertEqual(m.refresh.metadata_diff(changed, old),
                             {'new': ['b'], 'changed': ['a'], 'no_longer_listed': ['c']})
            with patch.object(m.refresh, 'collect_inventory', return_value=(changed, [])), \
                 patch.object(m.refresh, 'transfer', side_effect=AssertionError('download')):
                answers = iter(['2', '0'])
                out = []
                m.run(root, input_fn=lambda _: next(answers), output=out.append)
            report = m.read_json(root / '_sync/check.json', {})
            self.assertTrue(report['metadata_only'])
            self.assertEqual(report['files'], 2)

    def test_cancelled_batch_checkpoints_resumes_and_cleans_partial_files(self):
        import udea_manager as m
        from io import BytesIO
        rows = [{'key': str(i), 'module': 'M', 'folder': 'W', 'name': f'{i}.pdf',
                 'path': f'M/W/{i}.pdf', 'url': 'https://api.edulab.app/a'} for i in range(2)]
        class Response(BytesIO):
            headers = {'Content-Length': '3'}
        class Interrupted(Response):
            def read(self, *args):
                raise KeyboardInterrupt
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            with patch.object(m.refresh, 'urlopen', side_effect=[Response(b'abc'), Interrupted(b'abc')]):
                report = m.refresh.download_batch(rows, root, output=lambda _: None)
            self.assertTrue(report['cancelled'])
            self.assertEqual(report['processed'], 1)
            self.assertEqual(len(m.read_json(root / '_sync/manifest.json', {})), 1)
            self.assertFalse(list(root.rglob('*.part')))
            self.assertFalse((root / '_sync/running.lock').exists())
            self.assertTrue(m.read_json(root / '_sync/last-run.json', {})['cancelled'])
            with patch.object(m.refresh, 'urlopen', side_effect=lambda *a, **k: Response(b'abc')):
                report = m.refresh.download_batch(rows, root, output=lambda _: None)
            self.assertFalse(report['cancelled'])
            self.assertEqual(len(m.read_json(root / '_sync/manifest.json', {})), 2)
            self.assertEqual(report['counts']['unchanged'], 1)

    def test_cli_check_and_filtered_download_keep_existing_options(self):
        import udea_manager as m
        rows = [{'key': str(i), 'module': mod, 'name': name, 'folder': 'W', 'path': f'{mod}/{name}'}
                for i, (mod, name) in enumerate([('A', 'a.pdf'), ('A', 'v.mp4'), ('B', 'b.pdf')])]
        with tempfile.TemporaryDirectory() as tmp, \
             patch.object(m.refresh, 'collect_inventory', return_value=(rows, [])), \
             patch.object(m.refresh, 'download_batch', return_value={'failed': [], 'cancelled': False}) as download:
            self.assertEqual(m.refresh.main(['--output', tmp, '--check']), 0)
            download.assert_not_called()
            self.assertEqual(m.refresh.main(['--output', tmp, '--module', 'A', '--exclude-videos', '--deep', '--limit', '1']), 0)
            self.assertEqual(download.call_args.args[0], rows[:1])
            self.assertTrue(download.call_args.kwargs['deep'])
            with self.assertRaises(SystemExit):
                m.refresh.main(['--output', tmp, '--module', 'Not a module'])

    def test_launch_uses_normal_chrome_without_automation_profile(self):
        import udea_manager as m
        with patch.object(m, 'chrome_executable', return_value='C:/Chrome/chrome.exe'), patch.object(m.refresh.subprocess, 'Popen') as launch:
            m.open_user_chrome()
            args = launch.call_args.args[0]
            self.assertEqual(args, ['C:/Chrome/chrome.exe', '--new-tab', 'https://lms.udea.uz/dashboard'])
            self.assertFalse(any('user-data-dir' in x or 'debugging' in x or 'incognito' in x for x in args))

    def test_sign_in_opens_only_on_request_then_checks_server_without_secrets(self):
        import udea_manager as m
        import subprocess
        codes = []
        def browser(args, **kwargs):
            codes.append(kwargs['input'])
            return subprocess.CompletedProcess(args, 0, 'UDEA_SIGNED_IN=True\n', '')
        with tempfile.TemporaryDirectory() as tmp, \
             patch.object(m, 'open_user_chrome') as opener, \
             patch.object(m.refresh.shutil, 'which', return_value='browser-use'), \
             patch.object(m.refresh.subprocess, 'run', side_effect=browser):
            answers = iter(['1', '', '0'])
            out = []
            m.run(Path(tmp), input_fn=lambda _: next(answers), output=out.append)
            opener.assert_called_once()
            self.assertEqual(len(codes), 1)
            self.assertNotIn('new_tab', codes[0])
            self.assertIn('x.status===200', codes[0])
            self.assertTrue(any('Signed in (checked now)' in x for x in out))
            self.assertFalse(list(Path(tmp).rglob('*')))

    def test_download_requires_confirmation_filters_and_reports_estimate_caveat(self):
        import udea_manager as m
        rows = [{'key': str(i), 'module': mod, 'name': name, 'folder': 'W',
                 'path': f'{mod}/{name}', 'listed_size': 100}
                for i, (mod, name) in enumerate([('A', 'a.pdf'), ('A', 'v.mp4'), ('B', 'b.pdf')])]
        for confirm in ['no', 'yes']:
            with tempfile.TemporaryDirectory() as tmp, \
                 patch.object(m, 'cached_items', return_value=(rows, [])), \
                 patch.object(m.refresh, 'collect_inventory', side_effect=AssertionError('browser')), \
                 patch.object(m.refresh, 'download_batch', return_value={'cancelled': False, 'failed': []}) as batch:
                answers = iter(['4', 'n', 'bad', '1', 'y', 'n', confirm, '0'])
                out = []
                m.run(Path(tmp), input_fn=lambda _: next(answers), output=out.append)
                self.assertTrue(any('estimate' in x and 'not reliable' in x for x in out))
                if confirm == 'no':
                    batch.assert_not_called()
                else:
                    self.assertEqual(batch.call_args.args[0], rows[:1])
                    self.assertFalse(batch.call_args.kwargs['deep'])

    def test_folder_reports_and_destination_change_are_explicit_and_local(self):
        import udea_manager as m
        with tempfile.TemporaryDirectory() as tmp:
            base = Path(tmp)
            root = base / 'old'
            root.mkdir()
            config = base / 'settings/config.json'
            m.refresh.save_json(root / '_sync/last-run.json', {'cancelled': True})
            backup = root / '_versions/stamp/M/a.pdf'
            backup.parent.mkdir(parents=True)
            backup.write_bytes(b'old')
            dest = base / 'new'
            answers = iter(['5', '6', '7', str(dest), 'yes', '0'])
            out = []
            with patch.object(m.os, 'startfile') as opener, \
                 patch('subprocess.run', side_effect=AssertionError('network')):
                m.run(root, input_fn=lambda _: next(answers), output=out.append, config_path=config)
                opener.assert_called_once_with(str(root))
            self.assertEqual(m.read_json(config, {})['destination'], str(dest))
            self.assertTrue(any('"cancelled": true' in x for x in out))
            self.assertTrue(any('stamp/M/a.pdf' in x for x in out))
            self.assertTrue(backup.exists())
            with self.assertRaises(ValueError):
                m.validate_destination(str(Path(m.__file__).parents[1]))
            with self.assertRaises(ValueError):
                m.validate_destination('relative/path')

    def test_menu_errors_and_submenu_interrupt_return_safely(self):
        import udea_manager as m
        with tempfile.TemporaryDirectory() as tmp, \
             patch.object(m.refresh, 'collect_inventory', side_effect=RuntimeError('Sign in first')):
            answers = iter(['2', '7', 'relative', '4', KeyboardInterrupt(), '0'])
            def read(_):
                answer = next(answers)
                if isinstance(answer, BaseException):
                    raise answer
                return answer
            out = []
            self.assertEqual(m.run(Path(tmp), input_fn=read, output=out.append), 0)
            self.assertTrue(any('Sign in first' in x for x in out))
            self.assertTrue(any('absolute path' in x for x in out))
            self.assertTrue(any('Cancelled' in x for x in out))
            text = '\n'.join(out)
            for label in ['Sign in', 'Check updates', 'Local statistics', 'Download', 'Open local folder', 'Reports', 'Change destination']:
                self.assertIn(label, text)

    def test_startup_loads_destination_setting_without_writing_or_browser(self):
        import udea_manager as m
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp) / 'materials'
            config = Path(tmp) / 'config.json'
            m.refresh.save_json(config, {'destination': str(root)})
            with patch.object(m, 'default_config', return_value=config), \
                 patch.object(m, 'run', return_value=0) as menu:
                self.assertEqual(m.main([]), 0)
                self.assertEqual(menu.call_args.args[0], root)
                self.assertFalse(root.exists())
                self.assertEqual(m.main(['--output', str(Path(tmp) / 'override')]), 0)
                self.assertEqual(menu.call_args.args[0], Path(tmp) / 'override')

    def test_missing_inventory_reports_unknown_not_zero(self):
        import udea_manager as m
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            manifest = {'a': {'module': 'A', 'path': 'missing.pdf'}}
            stats = m.module_stats(root, None, manifest)
            self.assertIsNone(stats['A']['lms_entries'])
            m.refresh.save_json(root / '_sync/manifest.json', manifest)
            answers = iter(['3', '0'])
            out = []
            m.run(root, input_fn=lambda _: next(answers), output=out.append)
            self.assertTrue(any('"lms_entries": null' in x for x in out))

    def test_case_insensitive_material_collisions_preserve_both_files(self):
        import udea_manager as m
        from io import BytesIO
        class Response(BytesIO):
            headers = {}
        rows = [{'key': str(i), 'module': 'M', 'folder': 'W', 'name': name,
                 'url': 'https://api.edulab.app/a'}
                for i, name in enumerate(['Report.pdf', 'report.pdf'])]
        prepared = m.refresh.prepare_items(rows)
        self.assertNotEqual(prepared[0]['path'].casefold(), prepared[1]['path'].casefold())
        self.assertEqual(m.refresh.prepare_items([dict(x) for x in rows]), prepared)
        with tempfile.TemporaryDirectory() as tmp, \
             patch.object(m.refresh, 'urlopen', side_effect=[Response(b'first'), Response(b'second')]):
            root = Path(tmp)
            report = m.refresh.download_batch(prepared, root, output=lambda _: None)
            self.assertEqual(report['failed'], [])
            self.assertEqual((root / prepared[0]['path']).read_bytes(), b'first')
            self.assertEqual((root / prepared[1]['path']).read_bytes(), b'second')

    def test_partial_transfer_never_uses_real_material_sibling_as_scratch(self):
        import udea_manager as m
        from io import BytesIO
        class Response(BytesIO):
            headers = {}
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            sibling = root / 'M/file.pdf.part'
            sibling.parent.mkdir()
            sibling.write_bytes(b'actual separate material')
            item = {'path': 'M/file.pdf', 'url': 'https://api.edulab.app/a'}
            with patch.object(m.refresh, 'urlopen', return_value=Response(b'download')):
                m.refresh.transfer(item, None, root)
            self.assertTrue(sibling.exists(), 'Real .part-named material was deleted')
            self.assertEqual(sibling.read_bytes(), b'actual separate material')
            self.assertEqual(sorted(p.name for p in sibling.parent.iterdir()), ['file.pdf', 'file.pdf.part'])

    def test_both_launchers_open_manager_not_direct_downloader(self):
        repo = Path(__file__).parents[1]
        for name in ('UDEA Manager.bat', 'Refresh Materials.bat'):
            with self.subTest(launcher=name):
                text = (repo / name).read_text(encoding='utf-8')
                self.assertIn('scripts\\udea_tui.py', text)
                self.assertNotIn('scripts\\refresh_materials.py', text)


if __name__ == '__main__':
    unittest.main()
