from datetime import date
from pathlib import Path
import sqlite3,sys,json,hashlib,re,urllib.request,urllib.parse,io
from PIL import Image
from validate_import_workbooks import image_id
base=Path(__file__).resolve().parents[2]/'attachments/nhap-hang-victory'
day=date.fromisoformat(sys.argv[1]).isoformat()
folder=base/('NhapHang_Victory_'+day); dst=folder/'nguon';dst.mkdir(parents=True,exist_ok=True)
c=sqlite3.connect('file:/data/state/customer_conversations.sqlite3?mode=ro',uri=True)
rows=c.execute("select m.external_message_id,datetime(m.created_at,'unixepoch','+7 hours'),m.metadata_json from messages m join conversations v on v.id=m.conversation_id where v.title='Nhập hàng VICTORY' and v.channel_account_id='zalo_personal:b27328581f05' and m.message_type='image' and date(m.created_at,'unixepoch','+7 hours')=? order by m.created_at",(day,)).fetchall()
manifest=[]
class LocalOnly(urllib.request.HTTPRedirectHandler):
 def redirect_request(self,req,fp,code,msg,headers,newurl):
  u=urllib.parse.urlsplit(newurl)
  if u.scheme=='https' and (u.hostname or '').endswith(('.zdn.vn','.zadn.vn')):return super().redirect_request(req,fp,code,msg,headers,newurl)
  return None
for mid,ts,meta in rows:
 assert re.fullmatch('[0-9]+',mid)
 f=dst/(mid+'.jpg');row=dict(id=mid,sent=ts.replace(' ','T')+'+07:00',path='nguon/'+f.name,verified=False)
 try:
  if not f.exists():
   url=json.loads(meta)['image_url'];u=urllib.parse.urlsplit(url)
   if u.scheme!='https' or not u.hostname.endswith(('.zdn.vn','.zadn.vn')):raise ValueError('source')
   for attempt in range(3):
    try:
     with urllib.request.build_opener(LocalOnly).open(url,timeout=12) as r:data=r.read(20000000)
     break
    except OSError:
     if attempt==2:raise
   Image.open(io.BytesIO(data)).verify()
   with f.open('xb') as w:w.write(data)
  row['sha256'],row['dhash']=image_id(f);row['verified']=True
 except Exception as exc: print(ts,type(exc).__name__)
 manifest.append(row)
if manifest:
 tmp=dst/'index.tmp';tmp.write_text(json.dumps(manifest,indent=2));tmp.replace(dst/'index.json')
print('images',len(rows),'saved',sum(x['verified'] for x in manifest))
if any(not x["verified"] for x in manifest): raise SystemExit(1)
