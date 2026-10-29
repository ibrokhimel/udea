"""Colored, keyboard-driven terminal UI for the UDEA materials manager."""
import argparse
import json
from pathlib import Path
from prompt_toolkit import Application
from prompt_toolkit.key_binding import KeyBindings
from prompt_toolkit.layout import Layout, HSplit, VSplit, Window
from prompt_toolkit.layout.controls import FormattedTextControl
from prompt_toolkit.styles import Style
from prompt_toolkit.widgets import Frame, TextArea
from prompt_toolkit.shortcuts import message_dialog, yes_no_dialog, input_dialog, radiolist_dialog
from rich.console import Console
import udea_manager as manager
import refresh_materials as refresh

def bind_backspace(app, handler):
 """Back navigation only on screens without any editable input field."""
 from prompt_toolkit.filters import Condition
 from prompt_toolkit.layout.controls import BufferControl
 from prompt_toolkit.key_binding import merge_key_bindings
 keys=KeyBindings()
 @Condition
 def no_input():
  return not any(isinstance(c,BufferControl) and not c.buffer.read_only()
                 for c in app.layout.find_all_controls())
 @keys.add('backspace',filter=no_input,eager=True)
 def go_back(event):handler(event)
 app.key_bindings=merge_key_bindings([app.key_bindings or KeyBindings(),keys])
 return app


def run_dialog(app):
 def cancel(event):event.app.exit(exception=KeyboardInterrupt())
 return bind_backspace(app,cancel).run()


STYLE=Style.from_dict({
 '':'bg:#000000 #ffffff','header':'bold',
 'subtitle':'','selected':'bg:#ffffff #000000 bold',
 # Explicit black: prompt_toolkit's defaults paint these grey/blue.
 'menu':'bg:#000000 #ffffff','accent':'bold','hint':'',
 'dialog.body text-area':'bg:#000000 #ffffff','shadow':'bg:#000000',
 'dialog shadow':'bg:#000000','dialog.body shadow':'bg:#000000',
 'frame.border':'#ffffff','frame.label':'bold','warning':'bold',
 'dialog':'bg:#000000','dialog.body':'bg:#000000 #ffffff',
 'dialog frame.label':'bold','button.focused':'bg:#ffffff #000000 bold',
 'text-area':'bg:#000000 #ffffff','scrollbar.background':'bg:#000000',
 'scrollbar.button':'bg:#ffffff'})
ACTIONS=[('login','Sign in / add account','Sign in with a UDEA login. Each account keeps its own session token (never the password), folder and term.'),
 ('accounts','Switch account','Choose which saved account the manager uses.'),
 ('check','Check for changes','Metadata scan only. No material files are downloaded.'),
 ('stats','Materials dashboard','Per-module counts, file types, disk usage and unique content.'),
 ('download','Download / refresh','Select modules with Space, review options, then confirm.'),
 ('university','Sync my university','Export your student context, timetable and academic dates for any AI. Local-only.'),
 ('context','Read my AI context','Open the latest personal university knowledge-base index. No network.'),
 ('folder','Open materials folder','Open your current download destination in Explorer.'),
 ('history','Reports & older versions','Review the last check, download report and saved backups.'),
 ('settings','Download destination','Choose where future downloads and sync state are stored.'),
 ('exit','Exit','Close the manager. No background task is left running.')]


def human_bytes(n):
 for unit in ['B','KB','MB','GB']:
  if n<1024 or unit=='GB':return f'{n:.1f} {unit}'
  n/=1024


def header(text):
 return Window(FormattedTextControl([('class:header','  UDEA  /  MATERIALS MANAGER'),
  ('class:subtitle','    '+text)]),height=3)


def menu_app(root,input=None,output=None,last='Ready. Choose an action; nothing runs automatically.'):
 index=[0]
 manifest=manager.read_json(root/'_sync/manifest.json',{})
 files=[v for v in manifest.values() if (root/v['path']).is_file()]
 summary=f"{len(files)} saved entries   |   {len({v['sha256'] for v in files})} unique contents"
 def nav():
  rows=[]
  for i,(_,name,_) in enumerate(ACTIONS):
   rows.append(('class:selected' if i==index[0] else 'class:menu',
                ('  > ' if i==index[0] else '    ')+name+'\n'))
  return rows
 def detail():
  return [('class:accent','\n  '+ACTIONS[index[0]][1]+'\n\n'),
          ('','  '+ACTIONS[index[0]][2]+'\n\n'),
          ('class:subtitle','  '+manager.session_label()+'\n\n'),
          ('class:subtitle','  '+summary+'\n\n  '+manager.cache_label(root)+'\n\n  Destination\n  '+str(root)+'\n\n'),
          ('class:warning','  '+last)]
 keys=KeyBindings()
 @keys.add('up')
 @keys.add('k')
 def up(e):index[0]=(index[0]-1)%len(ACTIONS)
 @keys.add('down')
 @keys.add('j')
 def down(e):index[0]=(index[0]+1)%len(ACTIONS)
 @keys.add('enter')
 def choose(e):e.app.exit(result=ACTIONS[index[0]][0])
 @keys.add('escape')
 @keys.add('c-c')
 @keys.add('q')
 def exit_app(e):e.app.exit(result='exit')
 body=HSplit([header('Your courses. Your files. Your control.'),
  VSplit([Frame(Window(FormattedTextControl(nav)),title='Navigate',width=34),
          Frame(Window(FormattedTextControl(detail),wrap_lines=True),title='Overview')]),
  Window(FormattedTextControl([('class:hint','  Up/Down or j/k: move   Enter: select   Esc / q: exit')]),height=1)])
 return Application(layout=Layout(body),key_bindings=keys,style=STYLE,full_screen=True,
                    mouse_support=True,input=input,output=output)


def modules_app(modules,input=None,output=None):
 index=[0];selected=set();warning=['Space toggles a module. Enter confirms.']
 def rows():
  out=[]
  for i,m in enumerate(modules):
   out.append(('class:selected' if i==index[0] else 'class:menu',
              f"  {'>' if i==index[0] else ' '} [{'x' if i in selected else ' '}] {m}\n\n"))
  return out
 keys=KeyBindings()
 @keys.add('up')
 def up(e):index[0]=(index[0]-1)%max(1,len(modules))
 @keys.add('down')
 def down(e):index[0]=(index[0]+1)%max(1,len(modules))
 @keys.add(' ')
 def toggle(e):
  if modules:
   if index[0] in selected:selected.remove(index[0])
   else:selected.add(index[0])
 @keys.add('a')
 def all_items(e):
  if len(selected)==len(modules):selected.clear()
  else:selected.update(range(len(modules)))
 @keys.add('enter')
 def confirm(e):
  if selected:e.app.exit(result=[modules[i] for i in sorted(selected)])
  else:warning[0]='Select at least one module, or press Esc to cancel.'
 @keys.add('escape')
 @keys.add('c-c')
 def cancel(e):e.app.exit(result=None)
 body=HSplit([header('Select modules'),Frame(Window(FormattedTextControl(rows)),title='Modules'),
  Window(FormattedTextControl(lambda:[('class:warning','  '+warning[0])]),height=2),
  Window(FormattedTextControl([('class:hint','  Up/Down: move   Space: tick   a: all/none   Enter: continue   Backspace / Esc: cancel')]),height=1)])
 return bind_backspace(Application(layout=Layout(body),key_bindings=keys,style=STYLE,full_screen=True,
                    input=input,output=output),cancel)


def viewer(title,text):
 area=TextArea(text=text,read_only=True,scrollbar=True,wrap_lines=True)
 keys=KeyBindings()
 @keys.add('escape')
 @keys.add('c-c')
 @keys.add('q')
 def back(e):e.app.exit()
 body=HSplit([header(title),Frame(area,title=title),
  Window(FormattedTextControl([('class:hint','  Arrows / PageUp / PageDown: scroll   Backspace / Esc / q: back')]),height=1)])
 bind_backspace(Application(layout=Layout(body,focused_element=area),key_bindings=keys,style=STYLE,
             full_screen=True,mouse_support=True),back).run()


def ask(title,text):
 return run_dialog(yes_no_dialog(title=title,text=text,yes_text='Yes',no_text='No',style=STYLE))


def download(root,console):
 if ask('Inventory','Check the LMS for fresh metadata first? No = use the cached snapshot.'):
  with console.status('[white]Reading LMS inventory...'):
   items,links=refresh.collect_inventory(root)
 else:items,links=manager.cached_items(root)
 modules=sorted({x['module'] for x in items})
 if not modules:viewer('No inventory','Sign in and run Check for changes first.');return 'No inventory available.'
 selected=modules_app(modules).run()
 if not selected:return 'Module selection cancelled.'
 exclude=ask('Videos','Skip video downloads?')
 deep=ask('Verification','Deep content check? This transfers full files and can use much more bandwidth.')
 chosen=manager.filter_items(items,selected,exclude)
 estimate=sum(x.get('listed_size') or 0 for x in chosen if isinstance(x.get('listed_size'),(int,float)))
 if not ask('Confirm download',f'{len(chosen)} entries selected\nSize hint: {human_bytes(estimate)} (LMS estimates can be wrong)\nDestination: {root}\n\nUnchanged files can still require transfers. Older versions are kept.\nStart downloading?'):
  return 'Download cancelled before starting.'
 refresh.save_json(root/'_sync/external-links.json',links)
 console.print('[bold white]Downloading selected materials[/]  [dim]Ctrl+C cancels safely[/]')
 with console.status('[white]Starting downloads...') as status:
  def progress(line):
   status.update('[white]'+str(line).replace('[','\\['))
   console.print(str(line),markup=False)
  report=refresh.download_batch(chosen,root,deep=deep,output=progress)
 viewer('Download results',json.dumps(report,indent=2))
 return 'Download stopped safely.' if report.get('cancelled') else 'Download run finished.'


def run(root):
 console=Console(color_system=None,highlight=False);last='Ready. Nothing downloads until you confirm.'
 while True:
  action=menu_app(root,last=last).run()
  if action=='exit':return 0
  try:
   if action=='login':
    import udea_api
    user=input_dialog(title='Sign in',text='UDEA login (student ID):',style=STYLE).run()
    if not user:last='Sign-in cancelled.';continue
    password=input_dialog(title='Sign in',text='Password (sent only to the LMS, never saved):',password=True,style=STYLE).run()
    if not password:last='Sign-in cancelled.';continue
    with console.status('[white]Signing in...'):
     session=udea_api.login(user.strip(),password)
    root=manager.current_destination()
    last='Signed in as '+session['username']+'. Only the session token was saved. Folder: '+str(root)
   elif action=='accounts':
    import udea_api
    saved=udea_api.saved_accounts()
    if not saved:last='No saved accounts. Choose Sign in / add account first.';continue
    current=udea_api.active_account()
    chosen=run_dialog(radiolist_dialog(title='Switch account',text='Each account has its own folder and term.',
     values=[(a,a+('  (active)' if a==current else '')) for a in saved],default=current,style=STYLE))
    if chosen:
     udea_api.set_active(chosen);root=manager.current_destination()
     last='Now using '+chosen+'. Folder: '+str(root)
    else:last='Account unchanged.'
   elif action=='check':
    previous,_=manager.cached_items(root)
    with console.status('[white]Checking for new LMS materials (metadata only)...'):
     items,links=refresh.collect_inventory(root)
    report=dict(refresh.metadata_diff(items,previous),files=len(items),metadata_only=True,
                checked_at=refresh.datetime.now(refresh.timezone.utc).isoformat())
    refresh.save_json(root/'_sync/check.json',report);refresh.save_json(root/'_sync/external-links.json',links)
    viewer('Changes - no material downloads',json.dumps(report,indent=2));last=f'Checked {len(items)} LMS entries. No materials downloaded.'
   elif action=='stats':
    items,_=manager.cached_items(root)
    with console.status('[white]Counting local files and verifying unique contents...'):
     stats=manager.module_stats(root,items if (root/'_sync/inventory-latest.json').exists() else None,
                                manager.read_json(root/'_sync/manifest.json',{}))
    lines=[manager.cache_label(root),'']
    for module,s in stats.items():
     lines.extend([module,'-'*len(module),f"LMS: {s['lms_entries'] if s['lms_entries'] is not None else 'unknown'}  |  Saved entries: {s['local_entries']}  |  Unique contents: {s['unique_sha256']}",
                   f"Size: {human_bytes(s['disk_bytes'])}", 'Types: '+', '.join(f'{k}: {v}' for k,v in s['types'].items()),''])
    viewer('Materials dashboard','\n'.join(lines));last='Statistics updated locally. No network used.'
   elif action=='university':
    if ask('Personal university context','Export your student profile, timetable, module assessments and attendance?\n\nSaved locally beneath the download folder. No passwords, tokens, home address, phone numbers or GitHub uploads.'):
     import university_sync
     with console.status('[white]Reading your university context from the LMS...'):
      bundle=university_sync.sync(root)
     viewer('My university - AI context',(bundle/'index.md').read_text(encoding='utf-8'))
     last='Personal university context updated locally.'
    else:last='Personal sync cancelled.'
   elif action=='context':
    import university_sync
    bundle=university_sync.latest_bundle(root)
    if bundle:viewer('My university - AI context',(bundle/'index.md').read_text(encoding='utf-8'))
    else:viewer('No personal context yet','Choose Sync my university first. This view never connects to the LMS.')
   elif action=='download':last=download(root,console)
   elif action=='folder':
    if root.is_dir():manager.os.startfile(str(root));last='Opened materials folder.'
    else:last='Destination does not exist yet.'
   elif action=='history':
    lines=[];manager.show_reports(root,lines.append);viewer('Reports & version backups','\n'.join(lines))
   elif action=='settings':
    value=input_dialog(title='Download folder',text='Absolute path, outside the repository. Existing files will not be moved.',default=str(root),style=STYLE).run()
    if value:
     dest=manager.validate_destination(value)
     if ask('Save destination',f'Use {dest}? Existing folders remain untouched.'):
      manager.save_destination(dest);root=dest;last='Destination saved.'
  except KeyboardInterrupt:last='Cancelled safely. Choose another action when ready.'
  except (OSError,RuntimeError,ValueError,KeyError,TypeError) as exc:
   viewer('Action failed',str(exc));last='Action failed. No automatic retry.'


def main(argv=None):
 parser=argparse.ArgumentParser(description=__doc__);parser.add_argument('--output',type=Path)
 args=parser.parse_args(argv)
 root=manager.validate_destination(str(args.output)) if args.output else manager.current_destination()
 return run(root)

if __name__=='__main__':raise SystemExit(main())
