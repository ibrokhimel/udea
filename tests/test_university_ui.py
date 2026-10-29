"""Offline integration checks; no real personal information or browser used."""
import sys,types,tempfile,unittest
from pathlib import Path
from unittest.mock import patch,Mock
sys.path.insert(0,str(Path(__file__).parents[1]/'scripts'))
import os as _os, tempfile as _tempfile; _os.environ['LOCALAPPDATA'] = _tempfile.mkdtemp(prefix='udea-test-')  # never touch real sessions

class UniversityUITests(unittest.TestCase):
 def test_university_actions_are_available(self):
  import udea_tui as ui
  keys={a[0] for a in ui.ACTIONS}
  self.assertIn('university',keys)
  self.assertIn('context',keys)
 def test_declining_personal_sync_does_not_export(self):
  import udea_tui as ui
  exporter=types.SimpleNamespace(sync=Mock(),latest_bundle=Mock())
  menu=Mock();menu.run.side_effect=['university','exit']
  with tempfile.TemporaryDirectory() as tmp,patch.dict(sys.modules,{'university_sync':exporter}),patch.object(ui,'menu_app',return_value=menu),patch.object(ui,'ask',return_value=False):
   self.assertEqual(ui.run(Path(tmp)),0)
   exporter.sync.assert_not_called()
 def test_viewing_context_is_offline(self):
  import udea_tui as ui
  with tempfile.TemporaryDirectory() as tmp:
   root=Path(tmp);bundle=root/'bundle';bundle.mkdir();(bundle/'index.md').write_text('SYNTHETIC academic context',encoding='utf-8')
   exporter=types.SimpleNamespace(sync=Mock(),latest_bundle=Mock(return_value=bundle))
   menu=Mock();menu.run.side_effect=['context','exit']
   with patch.dict(sys.modules,{'university_sync':exporter}),patch.object(ui,'menu_app',return_value=menu),patch.object(ui,'viewer') as view:
    ui.run(root);exporter.sync.assert_not_called();self.assertIn('SYNTHETIC academic context',view.call_args.args[1])
 def test_plain_sync_requires_confirmation(self):
  import udea_manager as ui
  exporter=types.SimpleNamespace(sync=Mock(),latest_bundle=Mock())
  with tempfile.TemporaryDirectory() as tmp,patch.dict(sys.modules,{'university_sync':exporter}):
   answers=iter(['8','no','0']);ui.run(Path(tmp),input_fn=lambda _:next(answers),output=lambda _:None)
   exporter.sync.assert_not_called()

if __name__=='__main__':unittest.main()
