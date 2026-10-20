import sys,unittest,threading,tempfile
from pathlib import Path
from prompt_toolkit.input import create_pipe_input
from prompt_toolkit.output import DummyOutput
sys.path.insert(0,str(Path(__file__).parents[1]/'scripts'))

class TUITests(unittest.TestCase):
 def test_arrow_enter_selects_without_digits(self):
  import udea_tui as t
  with tempfile.TemporaryDirectory() as tmp,create_pipe_input() as pipe:
   app=t.menu_app(Path(tmp),input=pipe,output=DummyOutput())
   pipe.send_text('\x1b[B\r')
   self.assertEqual(app.run(),'check')
 def test_escape_exits_without_work(self):
  import udea_tui as t
  with tempfile.TemporaryDirectory() as tmp,create_pipe_input() as pipe:
   app=t.menu_app(Path(tmp),input=pipe,output=DummyOutput())
   pipe.send_text('\x03')
   self.assertEqual(app.run(),'exit')
 def test_space_toggles_module_selection(self):
  import udea_tui as t
  with create_pipe_input() as pipe:
   app=t.modules_app(['Design','Programming'],input=pipe,output=DummyOutput())
   pipe.send_text(' \x1b[B \r')
   self.assertEqual(app.run(),['Design','Programming'])
 def test_empty_selection_cannot_start_download(self):
  import udea_tui as t
  with create_pipe_input() as pipe:
   app=t.modules_app(['Design'],input=pipe,output=DummyOutput())
   pipe.send_text('\r\x03')
   self.assertIsNone(app.run())

 def test_cancelled_module_picker_never_downloads(self):
  import udea_tui as t
  from unittest.mock import patch,Mock
  root=Path('C:/test')
  items=[{'module':'Design','name':'lecture.pdf'}]
  with patch.object(t,'ask',return_value=False),patch.object(t.manager,'cached_items',return_value=(items,[])),patch.object(t,'modules_app') as picker,patch.object(t.refresh,'download_batch') as batch:
   picker.return_value.run.return_value=None
   t.download(root,Mock())
   batch.assert_not_called()
 def test_declining_confirmation_never_downloads(self):
  import udea_tui as t
  from unittest.mock import patch,Mock
  items=[{'module':'Design','name':'lecture.pdf','listed_size':100}]
  with patch.object(t,'ask',side_effect=[False,True,False,False]),patch.object(t.manager,'cached_items',return_value=(items,[])),patch.object(t,'modules_app') as picker,patch.object(t.refresh,'download_batch') as batch:
   picker.return_value.run.return_value=['Design']
   t.download(Path('C:/test'),Mock())
   batch.assert_not_called()

if __name__=='__main__':unittest.main()
