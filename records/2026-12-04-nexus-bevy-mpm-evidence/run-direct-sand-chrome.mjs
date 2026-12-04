import fs from 'node:fs/promises';
import {createHash} from 'node:crypto';
import {setTimeout as sleep} from 'node:timers/promises';
import {connect} from '/Users/rozgo/VeoveoAI/tools/devtools-relay/client.mjs';
const targetId='94E422E49F16A4E114E6B86C847D423A';
const url='http://127.0.0.1:8791/direct-planar-sand/';
const out='/tmp/nexus-bevy-mpm-2026-12-04/direct-chrome-sand-run';
await fs.mkdir(out,{recursive:false});
const relay=await connect();let sessionId;let next=1;const pending=new Map();let buf='';
relay.on(m=>{
 if(m.id&&pending.has(m.id)){const {resolve,reject}=pending.get(m.id);pending.delete(m.id);m.error?reject(new Error(JSON.stringify(m.error))):resolve(m.result);return;}
 if(m.method&&m.sessionId===sessionId&&['Runtime.exceptionThrown','Runtime.consoleAPICalled','Log.entryAdded'].includes(m.method)){
  const text=m.params?.exceptionDetails?.exception?.description??m.params?.exceptionDetails?.text??m.params?.entry?.text??m.params?.args?.map(x=>x.value??x.description).join(' ')??'';
  events.push({method:m.method,text,level:m.params?.entry?.level??m.params?.type??null});
 }
});
const events=[];
const send=(method,params={},session=sessionId,timeout=20000)=>new Promise((resolve,reject)=>{
 const id=next++;pending.set(id,{resolve,reject});relay.send(method,params,session);
 const timer=setTimeout(()=>{if(pending.delete(id))reject(new Error(method+' timeout'));},timeout);
 const wrapResolve=resolve; const wrapReject=reject;
 const entry=pending.get(id); entry.resolve=(v)=>{clearTimeout(timer);wrapResolve(v)};entry.reject=(e)=>{clearTimeout(timer);wrapReject(e)};
});
const evalValue=async(expression,timeout=15000)=>{
 const r=await send('Runtime.evaluate',{expression,returnByValue:true,awaitPromise:true},sessionId,timeout);
 if(r.exceptionDetails)throw new Error(r.exceptionDetails.exception?.description??r.exceptionDetails.text);
 if(!r.result||!Object.hasOwn(r.result,'value'))return null;
 return r.result.value;
};
const t0=Date.now();const progress=[];let status=null;let error=null;
try{
 const version=await send('Browser.getVersion',{},undefined,10000);
 const info=await send('Target.getTargetInfo',{targetId},undefined,10000);
 if(info.targetInfo.type!=='page')throw new Error('task target is not a page');
 ({sessionId}=await send('Target.attachToTarget',{targetId,flatten:true},undefined,10000));
 await send('Page.enable');await send('Runtime.enable');await send('Log.enable');await send('Page.bringToFront');
 const nav=await send('Page.navigate',{url},sessionId,30000);if(nav.errorText)throw new Error(nav.errorText);
 const deadline=Date.now()+600000;
 while(Date.now()<deadline){
  await sleep(500);
  try{status=await evalValue('window.nexusDirectSand?.status?.() ?? null',20000);}catch(e){progress.push({at_ms:Date.now()-t0,poll_error:String(e)});continue;}
  if(status){const tick=status.completed_tick??status.submitted_tick??status.tick??null;const stage=status.stage??null;
   if(!progress.length||progress.at(-1).tick!==tick||progress.at(-1).stage!==stage)progress.push({at_ms:Date.now()-t0,tick,stage,complete:status.complete,error:status.error});
   if(status.error||status.complete===true)break;
  }
 }
 if(!status?.complete&& !status?.done)error='reference did not report completion before deadline';
 await sleep(500);
 const stable=await evalValue('window.nexusDirectSand?.status?.() ?? null');
 const page=await evalValue('({href:location.href,title:document.title,resources:performance.getEntriesByType("resource").filter(x=>/nexus_direct_sand/.test(x.name)).map(x=>({name:x.name,transfer_size:x.transferSize,encoded:x.encodedBodySize,decoded:x.decodedBodySize}))})');
 const shot=await send('Page.captureScreenshot',{format:'png',captureBeyondViewport:false},sessionId,20000);
 const png=Buffer.from(shot.data,'base64');await fs.writeFile(out+'/viewport.png',png);
 await fs.writeFile(out+'/status.json',JSON.stringify({version,target:info.targetInfo,url,page,status,stable,progress,browser_events:events,error,elapsed_ms:Date.now()-t0,viewport_capture:{bytes:png.length,sha256:createHash('sha256').update(png).digest('hex'),width:png.length>=24?png.readUInt32BE(16):null,height:png.length>=24?png.readUInt32BE(20):null}},null,2)+'\n');
} catch(e){error=String(e);await fs.writeFile(out+'/status.json',JSON.stringify({error,progress,browser_events:events,elapsed_ms:Date.now()-t0},null,2)+'\n');}
finally{if(sessionId){try{await send('Target.detachFromTarget',{sessionId},undefined,5000);}catch{}}relay.close();}
console.log(JSON.stringify({error,progress:progress.slice(-5),status:status?{stage:status.stage,complete:status.complete,error:status.error,ticks:status.checkpoints?.map(x=>x.tick)}:null,output:out}));
if(error||status?.error||!(status?.complete===true||status?.done===true))process.exitCode=1;
