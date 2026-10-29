import sys,unittest,threading,tempfile
from pathlib import Path
from prompt_toolkit.input import create_pipe_input
from prompt_toolkit.output import DummyOutput
sys.path.insert(0,str(Path(__file__).parents[1]/'scripts'))
import os as _os, tempfile as _tempfile; _os.environ['LOCALAPPDATA'] = _tempfile.mkdtemp(prefix='udea-test-')  # never touch real sessions

class TUITests(unittest.TestCase):
 def test_no_grey_or_blue_backgrounds_from_defaults(self):
  import udea_tui as t
  from prompt_toolkit.styles import merge_styles,default_ui_style
  style=merge_styles([default_ui_style(),t.STYLE])
  for name in ['class:menu','class:subtitle','class:hint','class:dialog.body class:text-area',
               'class:dialog class:shadow','class:dialog.body class:shadow','class:dialog','class:dialog.body']:
   self.assertEqual(style.get_attrs_for_style_str(name).bgcolor,'000000',name)
 def test_arrow_enter_selects_without_digits(self):
  import udea_tui as t
  with tempfile.TemporaryDirectory() as tmp,create_pipe_input() as pipe:
   app=t.menu_app(Path(tmp),input=pipe,output=DummyOutput())
   pipe.send_text('\x1b[B\r')
   self.assertEqual(app.run(),'accounts')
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

 def test_backspace_cancels_module_picker(self):
  import udea_tui as t
  with create_pipe_input() as pipe:
   app=t.modules_app(['Design'],input=pipe,output=DummyOutput())
   pipe.send_text('\x7f \r')
   self.assertIsNone(app.run())
 def test_backspace_leaves_home_open(self):
  import udea_tui as t
  with tempfile.TemporaryDirectory() as tmp,create_pipe_input() as pipe:
   app=t.menu_app(Path(tmp),input=pipe,output=DummyOutput())
   pipe.send_text('\x7f\x1b[B\r')
   self.assertEqual(app.run(),'accounts')
 def test_backspace_edits_input_but_exits_readonly_screen(self):
  import udea_tui as t
  from prompt_toolkit import Application
  from prompt_toolkit.key_binding import KeyBindings
  from prompt_toolkit.layout import Layout
  from prompt_toolkit.widgets import TextArea
  for readonly in [True,False]:
   with create_pipe_input() as pipe:
    area=TextArea(text='abc',read_only=readonly)
    area.buffer.cursor_position=3
    keys=KeyBindings()
    @keys.add('enter')
    def done(e):e.app.exit(result=area.text)
    app=Application(layout=Layout(area),key_bindings=keys,input=pipe,output=DummyOutput())
    t.bind_backspace(app,lambda e:e.app.exit(result='back'))
    pipe.send_text('\x7f\r')
    self.assertEqual(app.run(),'back' if readonly else 'ab')

if __name__=='__main__':unittest.main()
