import hashlib,json,time,urllib.request
from html.parser import HTMLParser
from pathlib import Path
ROOT=Path('/tmp/nexus-bevy-baselines-2026-12-02/sites/75a')
PKG=Path('/tmp/nexus-bevy-mpm-2026-12-04/packages-c46/shared')
BASE='http://127.0.0.1:8791/'
class Links(HTMLParser):
 def __init__(self): super().__init__(); self.href=[]
 def handle_starttag(self,t,a):
  if t=='a':
   h=dict(a).get('href','')
   if h.endswith('/'): self.href.append(h.rstrip('/'))
def fetch(rel):
 with urllib.request.urlopen(BASE+rel,timeout=150) as r:
  h=hashlib.sha256(); n=0
  while b:=r.read(1024*1024): h.update(b); n+=len(b)
  return {'path':rel,'status':r.status,'bytes':n,'sha256':h.hexdigest()}
start=time.time(); records=[]
for base, local in [('gallery/',ROOT/'gallery/index.html'),('gallery-c46fd55-mpm/',PKG/'index.html')]:
 p=Links(); p.feed(local.read_text())
 records.append(fetch(base+'index.html'))
 for href in p.href: records.append(fetch(base+href+'/index.html'))
# every candidate byte must match the packaged file, including shared JS and WASM
for f in sorted(PKG.rglob('*')):
 if f.is_file():
  rel=f.relative_to(PKG).as_posix(); q=fetch('gallery-c46fd55-mpm/'+rel)
  assert q['bytes']==f.stat().st_size and q['sha256']==hashlib.sha256(f.read_bytes()).hexdigest(),rel
  records.append(q)
report={'base':BASE,'stable_gallery_pages':len({x['path'] for x in records if x['path'].startswith('gallery/') and x['path'].endswith('/index.html')}),'candidate_gallery_pages':len({x['path'] for x in records if x['path'].startswith('gallery-c46fd55-mpm/') and x['path'].endswith('/index.html')}),'candidate_files':len([p for p in PKG.rglob('*') if p.is_file()]),'http_bytes':sum(x['bytes'] for x in records),'elapsed_s':round(time.time()-start,3),'records':records}
Path('/tmp/nexus-bevy-mpm-2026-12-04/http-8791-verification.json').write_text(json.dumps(report,indent=2)+'\n')
print(json.dumps({k:v for k,v in report.items() if k!='records'},indent=2))
