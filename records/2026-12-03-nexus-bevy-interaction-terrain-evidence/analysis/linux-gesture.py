"""Deliver native XTest events to our own Bevy window and replay a no-input control."""
import argparse,ctypes as C,ctypes.util,datetime as dt,hashlib,json,os,re,shutil,signal,subprocess,time
from pathlib import Path
parser=argparse.ArgumentParser();parser.add_argument('binary',type=Path);parser.add_argument('source',type=Path);parser.add_argument('revision');parser.add_argument('out',type=Path);a=parser.parse_args()
dest=a.out.resolve();dest.mkdir(parents=True,exist_ok=False);exe=a.binary.resolve();src=a.source.resolve()
env=dict(os.environ,WINIT_UNIX_BACKEND='x11',DISPLAY=':0',XAUTHORITY='/run/user/1000/gdm/Xauthority',XDG_RUNTIME_DIR='/run/user/1000',VK_ICD_FILENAMES='/usr/share/vulkan/icd.d/nvidia_icd.json',NEXUS_PULL_TRACE='1',NEXUS_PULL_CAPTURE_DIR=str(dest))
os.environ.update({k:env[k] for k in ('DISPLAY','XAUTHORITY')})
def shell(argv,**kw):return subprocess.run(argv,env=env,capture_output=True,text=True,check=True,timeout=12,**kw).stdout
def ident(p):
 raw=p.read_bytes();return {'file':str(p),'bytes':len(raw),'sha256':hashlib.sha256(raw).hexdigest()}
def write(p,data):p.write_text(json.dumps(data,indent=2)+'\n')
def traces(p):
 result=[]
 for l in p.read_text(errors='replace').splitlines():
  if 'NEXUS_PULL_TRACE ' in l:
   try:result.append(json.loads(l.split('NEXUS_PULL_TRACE ',1)[1]))
   except ValueError:pass
 return result
def fn(lib,n,rt,*args):
 f=getattr(lib,n);f.restype=rt;f.argtypes=list(args);return f
xlib=C.CDLL(C.util.find_library('X11'));xt=C.CDLL(C.util.find_library('Xtst'));ptr=C.c_void_p;integer=C.c_int;ul=C.c_ulong
display=fn(xlib,'XOpenDisplay',ptr,C.c_char_p)(b':0');assert display
xkey=fn(xlib,'XKeysymToKeycode',C.c_uint,ptr,ul)(display,0xffe1);sync=fn(xlib,'XSync',integer,ptr,integer)
key=fn(xt,'XTestFakeKeyEvent',integer,ptr,C.c_uint,integer,ul);button=fn(xt,'XTestFakeButtonEvent',integer,ptr,C.c_uint,integer,ul);motion=fn(xt,'XTestFakeMotionEvent',integer,ptr,integer,integer,integer,ul)
def window(pid):
 end=time.monotonic()+100
 while time.monotonic()<end:
  for l in shell(['xwininfo','-root','-tree']).splitlines():
   if 'Box pile (4,000)' not in l:continue
   w=l.split()[0]
   if not re.search(r'=\s*'+str(pid)+r'\s*$',shell(['xprop','-id',w,'_NET_WM_PID'])):continue
   info=shell(['xwininfo','-id',w])
   def field(k):return int(re.search(r'^\s*'+k+r':\s*(-?\d+)',info,re.M)[1])
   return (w,field('Absolute upper-left X'),field('Absolute upper-left Y'),field('Width'),field('Height'))
  time.sleep(.2)
 raise RuntimeError('Could not identify window with our own PID and title')
def activate_target(wid):
 root=fn(xlib,'XDefaultRootWindow',ul,ptr)(display)
 if shutil.which('wmctrl'):
  shell(['wmctrl','-ia',hex(wid)])
 elif shutil.which('xdotool'):
  shell(['xdotool','windowactivate','--sync',str(wid)])
 else:
  class Message(C.Structure):
   _fields_=[('type',integer),('serial',ul),('send_event',integer),('display',ptr),('window',ul),('message_type',ul),('format',integer),('data',C.c_long*5)]
  class Event(C.Union):
   _fields_=[('client',Message),('pad',C.c_long*24)]
  atom=fn(xlib,'XInternAtom',ul,ptr,C.c_char_p,integer)(display,b'_NET_ACTIVE_WINDOW',0)
  e=Event();e.client.type=33;e.client.send_event=1;e.client.display=display;e.client.window=wid;e.client.message_type=atom;e.client.format=32;e.client.data[0]=2;e.client.data[1]=0
  assert fn(xlib,'XSendEvent',integer,ptr,ul,integer,C.c_long,C.POINTER(Event))(display,root,0,(1<<20)|(1<<19),C.byref(e))
  sync(display,0)
 end=time.monotonic()+8
 while time.monotonic()<end:
  wm=shell(['xprop','-root','_NET_ACTIVE_WINDOW'])
  v=re.search(r'0x[0-9A-Fa-f]+',wm)
  if v and int(v[0],16)==wid:return root
  time.sleep(.1)
 raise RuntimeError('window manager did not activate PID-verified Bevy window: '+wm)
def under_pointer(wid,root):
 query=fn(xlib,'XQueryPointer',integer,ptr,ul,C.POINTER(ul),C.POINTER(ul),C.POINTER(integer),C.POINTER(integer),C.POINTER(integer),C.POINTER(integer),C.POINTER(C.c_uint))
 chain=[];cur=root
 for _ in range(16):
  r=ul();child=ul();rx=integer();ry=integer();wx=integer();wy=integer();mask=C.c_uint()
  valid=query(display,cur,C.byref(r),C.byref(child),C.byref(rx),C.byref(ry),C.byref(wx),C.byref(wy),C.byref(mask))
  if not valid or not child.value:break
  cur=child.value;chain.append(cur)
  if cur==wid:return [hex(x) for x in chain]
 raise RuntimeError('XTest pointer is outside the verified Bevy window, ancestry '+str([hex(x) for x in chain]))

stream=dest/'stdout.log';events=[];shots=[]
def event(n,func=None,**args):
 before=time.time_ns()//1000
 if func:assert func()
 sync(display,0);events.append(dict(event=n,wall_us=before,ack_us=time.time_ns()//1000,**args));write(dest/'events.json',{'events':events})
def shot(label,win):
 out=dest/(label+'.png')
 try:
  if shutil.which('import'):shell(['import','-silent','-window',win[0],str(out)])
  elif shutil.which('ffmpeg'):shell(['ffmpeg','-v','error','-f','x11grab','-video_size',f'{win[3]}x{win[4]}','-i',f":0.0+{win[1]},{win[2]}",'-frames:v','1',str(out)])
  if out.exists():shots.append(ident(out))
 except (OSError,subprocess.SubprocessError) as e:shots.append({'error':str(e),'name':label})
argv=[str(exe),'--deterministic','true'];start=dt.datetime.now(dt.timezone.utc).isoformat();t0=time.monotonic();proc=None;win=None;group=None
try:
 with stream.open('wb') as f:
  proc=subprocess.Popen(argv,cwd=src,env=env,stdout=f,stderr=subprocess.STDOUT)
  win=window(proc.pid);wid=int(win[0],16);root=activate_target(wid)
  time.sleep(3.7);root=activate_target(wid);assert motion(display,0,win[1]+win[3]//2,win[2]+win[4]//2,0);sync(display,0);ancestry=under_pointer(wid,root)
  shot('before',win);write(dest/'verified-focus.json',dict(window=win,ancestry=ancestry,active=shell(['xprop','-root','_NET_ACTIVE_WINDOW']),shots=shots))
  gate=os.environ.get('NEXUS_X11_CAPTURE_GATE')
  if gate:
   end=time.monotonic()+100
   while not Path(gate).exists() and time.monotonic()<end:time.sleep(.2)
   if not Path(gate).exists():raise RuntimeError('window capture not visually verified by the driver')
  event('shift_down',lambda:key(display,xkey,1,0))
  for fx,fy in [(.5,.5),(.5,.59),(.44,.55),(.56,.56),(.48,.64)]:
   px=round(win[1]+win[3]*fx);py=round(win[2]+win[4]*fy);seen=len(traces(stream))
   def move(n,dx=0,dy=0):event(n,lambda:motion(display,0,px+dx,py+dy,0),x=px+dx,y=py+dy)
   move('move_to_hit');time.sleep(.09);under_pointer(wid,root);event('left_down',lambda:button(display,1,1,0))
   stop=time.monotonic()+2.8;hit=False
   while time.monotonic()<stop and proc.poll() is None:
    current=traces(stream)[seen:];hit=any(r['interaction'].get('spring') and r['interaction']['spring'].get('released_tick') is None for r in current)
    if hit:break
    time.sleep(.035)
   if not hit:
    event('left_up',lambda:button(display,1,0,0));time.sleep(.35);continue
   rid=current[-1]['interaction']['pick']['request_id']
   move('drag_move',44,-26);time.sleep(.32);move('drag_across',89,4);time.sleep(.30);move('drag_into_pile',92,48);time.sleep(.35)
   shot('during',win);event('left_up',lambda:button(display,1,0,0));time.sleep(.8);event('shift_up',lambda:key(display,xkey,0,0));shot('after',win)
   rows=traces(stream)
   group=[r for r in rows if (r['interaction'].get('pick') or {}).get('request_id')==rid and r['interaction'].get('spring')]
   if any(r['interaction']['spring'].get('released_tick') for r in group):break
   raise RuntimeError('real mouse release missing from solver trace')
  if not group:raise RuntimeError('no solver hit in sampled visible points')
finally:
 if proc and proc.poll() is None:
  key(display,xkey,0,0);button(display,1,0,0);sync(display,0)
  proc.terminate()
  try:proc.wait(10)
  except subprocess.TimeoutExpired:proc.kill();proc.wait()
 write(dest/'pull-process.json',{'argv':argv,'pid':proc.pid if proc else None,'exit':proc.returncode if proc else None,'terminated_after_input':True,'started_utc':start,'elapsed_s':time.monotonic()-t0,'binary':ident(exe),'source':a.revision,'window':win,'screenshots':shots,'log':ident(stream)})
pick=group[-1]['interaction']['pick'];selected=group[-1]['selected'];beg=pick['sampled_tick'];end=group[-1]['tick'];contacts=sorted({k for r in group for k in r['contact_slots'] if k!=selected})
base=dest/'control';base.mkdir();configs=dict(NEXUS_PULL_WATCH=str(selected),NEXUS_PULL_EXTRA=','.join(map(str,contacts)),NEXUS_PULL_FROM=str(beg),NEXUS_PULL_UNTIL=str(end));env.update(configs);env.pop('NEXUS_PULL_CAPTURE_DIR');argv=[str(exe),'--deterministic','true','--probe-ticks',str(end),'--fixed-per-frame','4'];t=time.monotonic()
with (base/'stdout.log').open('wb') as f:r=subprocess.run(argv,cwd=src,env=env,stdout=f,stderr=subprocess.STDOUT,timeout=1200)
write(base/'process.json',{'argv':argv,'exit':r.returncode,'elapsed_s':time.monotonic()-t,'source':a.revision,'selected':selected,'extra':contacts,'environment':configs,'log':ident(base/'stdout.log')});assert r.returncode==0
print('Linux GPU native controlled gesture',selected,beg,end,contacts,flush=True)
