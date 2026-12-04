"""Produce a verified transferable Linux run bundle for the two tested source revisions."""
from pathlib import Path
import gzip,hashlib,io,json,sys,subprocess,tarfile
s=Path(__file__).resolve().parent;prod=sys.argv[1];witness=sys.argv[2];dst=s/'builds'/f'terrain-remote-{prod[:7]}.tar.gz'
sources=[('full',prod),('witness',witness)];frozen={}
out=io.BytesIO()
with tarfile.open(fileobj=out,mode='w') as t:
 def put(name,data):
    e=tarfile.TarInfo(name);e.size=len(data);e.mode=0o644;e.mtime=0;t.addfile(e,io.BytesIO(data))
 for key,rev in sources:
    raw=subprocess.check_output(['git','-C','/Users/rozgo/VeoveoAI/nexus','archive','--format=tar',rev])
    assert subprocess.run(['git','get-tar-commit-id'],input=raw,stdout=subprocess.PIPE,check=True).stdout.decode().strip()==rev
    frozen[key]=dict(rev=rev,file=f'builds/terrain-source-{rev[:7]}.tar',bytes=len(raw),sha256=hashlib.sha256(raw).hexdigest())
    put(frozen[key]['file'],raw)
 for name in ['terrain-batch.py','terrain-native.py','run-remote-terrain.py']:put(name,(s/name).read_bytes())
 put('builds/terrain-source-identities.json',(json.dumps(frozen,indent=2)+'\n').encode())
dst.write_bytes(gzip.compress(out.getvalue(),compresslevel=5,mtime=0))
(s/'builds/terrain-source-identities.json').write_text(json.dumps(frozen,indent=2)+'\n')
print(dst.name,dst.stat().st_size,hashlib.sha256(dst.read_bytes()).hexdigest(),flush=True)
