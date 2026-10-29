import importlib.util,unittest,tempfile,threading,sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).parents[1]/'scripts'))
import os as _os, tempfile as _tempfile; _os.environ['LOCALAPPDATA'] = _tempfile.mkdtemp(prefix='udea-test-')  # never touch real sessions
from http.server import BaseHTTPRequestHandler,HTTPServer
S=importlib.util.spec_from_file_location('refresh',Path(__file__).parents[1]/'scripts/refresh_materials.py');m=importlib.util.module_from_spec(S);S.loader.exec_module(m)

class Tests(unittest.TestCase):
 def test_safe_paths(self):
  for s in ['..','../evil','CON','hello/world','a:b']:
   name=m.safe(s);self.assertNotIn('/',name);self.assertNotIn('\\',name);self.assertNotIn(name,['.','..','CON'])
 def test_inventory_and_host_gate(self):
  source=[{'module':'test','lessons':[{'name':'week','priority':1,'materials':[{'id':1,'original_name':'a.pdf','original_url':'https://api.edulab.app/a'}]}]}]
  rows,links=m.inventory(source);self.assertEqual(len(rows),1)
  source[0]['lessons'][0]['materials'][0]['original_url']='https://evil.invalid/a'
  with self.assertRaises(ValueError):m.inventory(source)
 def test_incremental_archive_and_deep(self):
  class Handler(BaseHTTPRequestHandler):
   payload=b'first';etag='"one"'
   def do_GET(self):
    if self.headers.get('If-None-Match')==self.etag:
     self.send_response(304);self.end_headers();return
    self.send_response(200);self.send_header('ETag',self.etag);self.send_header('Content-Length',str(len(self.payload)));self.end_headers();self.wfile.write(self.payload)
   def log_message(self,*a):pass
  server=HTTPServer(('127.0.0.1',0),Handler);thread=threading.Thread(target=server.serve_forever,daemon=True);thread.start()
  try:
   with tempfile.TemporaryDirectory() as tmp:
    root=Path(tmp);x={'path':'module/week/file.pdf','url':f'http://127.0.0.1:{server.server_port}/a'}
    a=m.transfer(x,None,root);self.assertEqual(a['status'],'new')
    b=m.transfer(x,a,root);self.assertEqual(b['status'],'unchanged')
    Handler.payload=b'second';Handler.etag='"two"'
    c=m.transfer(x,b,root);self.assertEqual(c['status'],'updated');self.assertEqual((root/x['path']).read_bytes(),b'second')
    self.assertEqual(next((root/'_versions').rglob('file.pdf')).read_bytes(),b'first')
    Handler.payload=b'silent change'
    d=m.transfer(x,c,root,deep=True);self.assertEqual(d['status'],'updated')
    (root/x['path']).write_bytes(b'local corruption')
    e=m.transfer(x,d,root);self.assertEqual((root/x['path']).read_bytes(),b'silent change')
    self.assertFalse(list(root.rglob('*.part')))
  finally:server.shutdown();server.server_close()

if __name__=='__main__':unittest.main()
