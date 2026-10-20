"""Incremental UDEA downloader. No passwords/tokens persisted.
Run: python scripts/refresh_materials.py [--check] [--limit N] [--deep]
Requires browser-use CLI and a manually signed-in Chrome LMS tab.
Browser reads inventory; Python transfers file bytes (avoids cross-origin browser blocks).
"""
from pathlib import Path
from urllib.request import Request, urlopen
from urllib.parse import urlparse
import argparse, hashlib, json, os, re, shutil, subprocess, sys, time
from datetime import datetime, timezone


def safe(value):
    text = re.sub(r'[<>:"/\\|?*\x00-\x1f]', '_', str(value)).strip().rstrip('.')
    if text in ('', '.', '..'): return 'unnamed'
    if text.split('.')[0].upper() in {'CON','PRN','AUX','NUL',*(f'COM{i}' for i in range(1,10)),*(f'LPT{i}' for i in range(1,10))}: text='_'+text
    return text[:160]


def digest(path):
    h=hashlib.sha256()
    with path.open('rb') as f:
        for block in iter(lambda:f.read(1048576), b''):h.update(block)
    return h.hexdigest()


def save_json(path, data):
    path.parent.mkdir(parents=True,exist_ok=True)
    tmp=path.with_suffix(path.suffix+'.tmp')
    tmp.write_text(json.dumps(data,ensure_ascii=False,indent=2),encoding='utf-8')
    tmp.replace(path)


def inventory(payload):
    found={}
    links=[]
    def walk(obj,module,folder):
        if isinstance(obj,list):
            for x in obj:walk(x,module,folder)
        elif isinstance(obj,dict):
            url=obj.get('original_url'); name=obj.get('original_name')
            if url and name:
                parsed=urlparse(url)
                if parsed.scheme!='https' or parsed.hostname!='api.edulab.app':
                    raise ValueError('Unexpected file server; refusing URL')
                # Stable material IDs detect renames; URL hash fallback for ID-less objects.
                key=module+'|'+folder+'|'+str(obj.get('id') or hashlib.sha256(url.encode()).hexdigest())
                found[key]={'key':key,'module':module,'folder':folder,'name':safe(name),'url':url,'listed_size':obj.get('file_size')}
                return
            for v in obj.values():
                if isinstance(v,(dict,list)):walk(v,module,folder)
    for m in payload:
        module=safe(m['module'])
        for lesson in m['lessons']:
            folder=f"{int(lesson.get('priority') or 0):02d} {safe(lesson['name'])}"
            walk(lesson,module,folder)
            if lesson.get('urls'):links.append({'module':module,'lesson':folder,'urls':lesson['urls']})
        walk(m.get('info'),module,'Module info')
        walk(m.get('assessment_criteria'),module,'Assessment materials')
    return list(found.values()),links


def transfer(item, old, root, deep=False):
    """Conditional HTTP GET; no reliable validators => compare full content SHA-256.
    Never trust LMS-listed sizes as actual response lengths. Preserve replaced content.
    """
    old=old or {}
    path=root/item['path']; path.parent.mkdir(parents=True,exist_ok=True)
    intact=path.exists() and old.get('sha256')==digest(path)
    headers={'User-Agent':'UDEA-Personal-Materials-Refresh/1.0','Accept-Encoding':'identity'}
    if not deep and intact and old.get('url')==item['url']:
        if old.get('etag'):headers['If-None-Match']=old['etag']
        elif old.get('last_modified'):headers['If-Modified-Since']=old['last_modified']
    from urllib.error import HTTPError
    try:
        response=urlopen(Request(item['url'],headers=headers),timeout=90)
    except HTTPError as e:
        if e.code==304 and intact:return dict(old,**item,status='unchanged')
        raise
    tmp=path.with_name(path.name+'.part')
    try:
        with response as r,tmp.open('wb') as f:
            content_type=r.headers.get('Content-Type','')
            if 'text/html' in content_type.lower() and path.suffix.lower() not in {'.html','.htm'}:raise ValueError('Server returned HTML instead of material')
            expected=r.headers.get('Content-Length'); count=0
            for block in iter(lambda:r.read(1048576),b''): f.write(block);count+=len(block)
            if count==0 or (expected and count!=int(expected)):raise ValueError('Empty or incomplete response')
            meta={'etag':r.headers.get('ETag'),'last_modified':r.headers.get('Last-Modified')}
        sha=digest(tmp)
        changed=not path.exists() or digest(path)!=sha
        if changed:
            if path.exists():
                version=root/'_versions'/datetime.now(timezone.utc).strftime('%Y%m%dT%H%M%S%fZ')/item['path']
                version.parent.mkdir(parents=True,exist_ok=True);shutil.copy2(path,version)
            os.replace(tmp,path)
        else:tmp.unlink()
        return dict(item,**meta,sha256=sha,bytes=count,status=('updated' if old else 'new') if changed else 'unchanged')
    finally:
        if tmp.exists():tmp.unlink()


BROWSER_SCRIPT=r'''
# Read UDEA materials using your existing Chrome login
import json,time
from pathlib import Path
new_tab('https://lms.udea.uz/dashboard')
wait_for_load()
time.sleep(3)
if '/login' in js('location.pathname') or not js("Boolean(localStorage.token)"):
    raise RuntimeError('Please sign in manually in Chrome, then run Refresh again. No password is stored.')
js("window.refreshResult=null;window.refreshError=null; (async()=>{let get=p=>new Promise((ok,no)=>{let x=new XMLHttpRequest();x.open('GET','https://api.edulab.app/edulab_udea/api/v1/'+p);x.setRequestHeader('Authorization','Bearer '+localStorage.token);x.setRequestHeader('institution',localStorage.institution||'2');x.setRequestHeader('Accept-Language','en');x.onload=()=>{if(x.status!==200)return no(Error('LMS HTTP '+x.status));try{ok(JSON.parse(x.responseText))}catch(e){no(e)}};x.onerror=()=>no(Error('LMS network failure'));x.send()});let params=new URL(location.href).searchParams;let suffix=params.has('academic_year_id')?'?academic_year_id='+params.get('academic_year_id')+'&semester='+(params.get('semester')||'1'):'';let d=await get('dashboard/v2/student'+suffix);if(!Array.isArray(d.modules)||!d.modules.length)throw Error('No modules returned');let out=[];for(let m of d.modules){out.push({module:m.title,assessment_criteria:m.assessment_criteria,lessons:await get('lesson/all?ccls_module_id='+m.id),info:await get('cclsmodule/'+m.id)})}window.refreshResult=out})().catch(e=>window.refreshError=String(e));void 0;")
for _ in range(120):
    error=js('window.refreshError')
    if error:raise RuntimeError(error)
    if js('Boolean(window.refreshResult)'):break
    time.sleep(1)
else:raise RuntimeError('LMS inventory timed out')
data=js('window.refreshResult')
Path(OUTPUT).write_text(json.dumps(data),encoding='utf-8')
print('Read',len(data),'modules from signed-in Chrome')
'''


def main():
    ap=argparse.ArgumentParser(description=__doc__)
    ap.add_argument('--output',type=Path,default=Path.home()/'Documents'/'UDEA-LMS-Synced')
    ap.add_argument('--check',action='store_true',help='inventory only; no material downloads')
    ap.add_argument('--deep',action='store_true',help='ignore HTTP validators and verify full remote contents')
    ap.add_argument('--limit',type=int,help='maximum materials to process (testing)')
    args=ap.parse_args();root=args.output.resolve();state=root/'_sync';state.mkdir(parents=True,exist_ok=True)
    lock=state/'running.lock'
    try:fd=os.open(lock,os.O_CREAT|os.O_EXCL|os.O_WRONLY)
    except FileExistsError:raise SystemExit('Refresh already running, or stale _sync/running.lock exists. Check before removing it.')
    os.close(fd)
    try:
        cli=shutil.which('browser-use')
        if not cli:raise RuntimeError('browser-use CLI is required on this machine')
        source=state/'inventory-latest.json'
        source.unlink(missing_ok=True)  # never reuse a stale inventory after failed login
        code='OUTPUT='+repr(str(source))+'\n'+BROWSER_SCRIPT
        result=subprocess.run([cli],input=code,encoding='utf-8',capture_output=True)
        if result.returncode:raise RuntimeError(result.stderr or result.stdout)
        if not source.exists():raise RuntimeError('Browser did not produce inventory. Approve browser connection if prompted; rerun.')
        items,links=inventory(json.loads(source.read_text(encoding='utf-8')))
        manifest=state/'manifest.json';old=json.loads(manifest.read_text()) if manifest.exists() else {}
        present=set();results=[];errors=[];used={}
        for x in items:
            rel='/'.join([x['module'],x['folder'],x['name']])
            if rel in used and used[rel]!=x['key']:
                p=Path(rel);rel=str(p.with_name(p.stem+'__'+hashlib.sha256(x['key'].encode()).hexdigest()[:8]+p.suffix)).replace('\\','/')
            used[rel]=x['key'];x['path']=rel;present.add(x['key'])
        if args.check:
            new=sum(x['key'] not in old for x in items)
            print(f'Inventory: {len(items)} file entries; {new} not previously synced; {len(set(old)-present)} no longer listed. No files deleted.')
            save_json(state/'check.json',{'files':len(items),'new':new,'no_longer_listed':list(set(old)-present),'links':links})
            return
        for i,x in enumerate(items[:args.limit] if args.limit is not None else items,1):
            print(f"[{i}/{len(items)}] {x['module']} / {x['name']}",flush=True)
            for attempt in range(3):
                try:
                    r=transfer(x,old.get(x['key']),root,args.deep);old[x['key']]=r;results.append(r);save_json(manifest,old);print('  '+r['status'],flush=True);break
                except Exception as e:
                    if attempt==2:errors.append({'path':x['path'],'error':str(e)});print('  FAILED: '+str(e),flush=True)
                    else:time.sleep(attempt+1)
        save_json(state/'external-links.json',links)
        counts={s:sum(r['status']==s for r in results) for s in ['new','updated','unchanged']}
        report={'counts':counts,'failed':errors,'no_longer_listed':list(set(old)-present),'checked_at':datetime.now(timezone.utc).isoformat()}
        save_json(state/'last-run.json',report);print(json.dumps(report,indent=2));print('Destination:',root)
        if errors:raise SystemExit(1)
    finally:lock.unlink(missing_ok=True)

if __name__=='__main__':main()
