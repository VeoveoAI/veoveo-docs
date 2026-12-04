"""Verify served package bytes and atomically point the existing gallery at the verified release."""
from datetime import datetime,timezone
from hashlib import sha256
from html.parser import HTMLParser
from pathlib import Path
import sys,os,urllib.request,json
s=Path(__file__).resolve().parent
rev=sys.argv[1];name='gallery-'+rev[:7];local=s/name
site=Path('/tmp/nexus-bevy-baselines-2026-12-02/sites/75a');base='http://127.0.0.1:8791/'
class Parser(HTMLParser):
 def __init__(self):super().__init__();self.routes=[]
 def handle_starttag(self,tag,attrs):
  attrs=dict(attrs);v=attrs.get('href','')
  if tag=='a' and v.endswith('/') and '://' not in v:self.routes.append(v.strip('./'))
def links(page):
 p=Parser();p.feed(page.decode());return p.routes
localroutes=links((local/'index.html').read_bytes());assert len(set(localroutes))==len(localroutes)==14 and {'trimesh','polyline','box-pile'}.issubset(localroutes),localroutes
d=s/'deployment'/rev[:7];d.mkdir(exist_ok=True,parents=True);stg=site/name
if not stg.exists():stg.symlink_to(local)
assert stg.resolve()==local.resolve()
files=['index.html']+[f'{r}/{f}' for r in localroutes for f in ('index.html','nexus_gallery.js','nexus_gallery_bg.wasm')]
def verify(prefix):
 out=[]
 for f in files:
  data=local/f;size=data.stat().st_size;h=sha256()
  with data.open('rb') as src:
   for block in iter(lambda:src.read(1048576),b''):h.update(block)
  served=sha256();n=0
  with urllib.request.urlopen(base+prefix+'/'+f,timeout=60) as response:
   for block in iter(lambda:response.read(1048576),b''):served.update(block);n+=len(block)
   assert response.status==200 and n==size and h.digest()==served.digest(),(f,n,size,h.hexdigest(),served.hexdigest())
   out.append({'route':f,'status':response.status,'bytes':n,'sha256':served.hexdigest()})
 return out
def store(name,value):(d/name).write_text(json.dumps(value,indent=2)+'\n')
if sys.argv[2]=='stage':
 store('staging.json',dict(rev=rev,base=base+name+'/',routes=localroutes,files=verify(name)))
elif sys.argv[2]=='promote':
 assert (d/'staging.json').exists() and (site/'gallery').readlink()==Path('gallery-d12b998')
 old=os.readlink(site/'gallery');tmp=site/('gallery-switch-'+rev[:7]);assert not tmp.exists();tmp.symlink_to(name);os.replace(tmp,site/'gallery')
 try:
  files=verify('gallery')
 except BaseException:
  tmp.symlink_to(old);os.replace(tmp,site/'gallery');raise
 store('stable-promotion.json',dict(time= datetime.now(timezone.utc).isoformat(),previous=old,source=rev,target=name,base=base+'gallery/',entries=localroutes,files=files,total_bytes=sum(f['bytes'] for f in files)))
else:raise ValueError(sys.argv[2])
