from pathlib import Path
import hashlib,json,sys
a,b,out=map(Path,sys.argv[1:4])
def digest(x):return hashlib.sha256(x).hexdigest()
def index(root):
 return {f.relative_to(root).as_posix(): dict(bytes=f.stat().st_size,sha256=digest(f.read_bytes())) for f in sorted(root.rglob('*')) if f.is_file()}
def section_list(blob):
 def varint(i):
  n=shift=0
  while True:
   v=blob[i];i+=1;n|=(v&127)<<shift
   if v<128:return n,i
   shift+=7
 assert blob[:8]==b'\0asm\1\0\0\0'
 i=8;out=[]
 while i<len(blob):
  group=blob[i];length,start=varint(i+1);end=start+length;name=''
  if group==0:
   n,j=varint(start);name=blob[j:j+n].decode()
  out.append({'id':group,'name':name,'length':length,'sha256':digest(blob[start:end])})
  i=end
 return out
left,right=index(a),index(b)
changed={k:{'original':left.get(k),'rebuilt':right.get(k)} for k in set(left)|set(right) if left.get(k)!=right.get(k)}
for k,c in changed.items():
 if k.endswith('.wasm') and k in left and k in right:
  s,t=section_list((a/k).read_bytes()),section_list((b/k).read_bytes())
  c['changed_sections']=[(u,v) for u,v in zip(s,t) if u!=v]
out.write_text(json.dumps({'original':str(a),'rebuilt':str(b),'original_files':len(left),'new_files':len(right),'original_bytes':sum(f['bytes'] for f in left.values()),'new_bytes':sum(f['bytes'] for f in right.values()),'changed':dict(sorted(changed.items()))},indent=2)+'\n')
