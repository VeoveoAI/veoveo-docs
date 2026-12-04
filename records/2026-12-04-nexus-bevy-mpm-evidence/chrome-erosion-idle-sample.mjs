import fs from 'node:fs/promises';
import {setTimeout as sleep} from 'node:timers/promises';
import {connect} from '/Users/rozgo/VeoveoAI/tools/devtools-relay/client.mjs';
const targetId=process.env.NEXUS_CHROME_TARGET_ID;
const url=process.env.NEXUS_CHROME_SAMPLE_URL;
const out=process.env.NEXUS_CHROME_OUTPUT;
if(!targetId||!url||!out)throw new Error('Need existing task target, exact no-query URL, and fresh output path');
const parsed=new URL(url);
if(parsed.search||parsed.hash||parsed.protocol!=='http:'||!['127.0.0.1','localhost'].includes(parsed.hostname))throw new Error('URL must be local and query-free');
await fs.mkdir(out,{recursive:false});
const relay=await connect();let sessionId;
const bounded=(label,promise,ms=15000)=>Promise.race([promise,new Promise((_,reject)=>setTimeout(()=>reject(new Error(label+' timeout')),ms))]);
const send=(method,params={},session=sessionId,ms=15000)=>bounded(method,relay.send(method,params,session),ms);
const evalValue=async expression=>{const r=await send('Runtime.evaluate',{expression,returnByValue:true,awaitPromise:true});if(r.exceptionDetails)throw new Error(r.exceptionDetails.exception?.description??r.exceptionDetails.text);return r.result?.value??null;};
const samples=[];let errors=[];let pageErrors=[];
relay.on(m=>{if(m.sessionId!==sessionId)return;if(m.method==='Runtime.exceptionThrown'){const p=m.params.exceptionDetails;pageErrors.push(p.exception?.description??p.text);}if(m.method==='Runtime.consoleAPICalled'&&m.params.type==='error')pageErrors.push(m.params.args?.map(a=>a.value??a.description).join(' '));});
const t0=Date.now();let failure=null;
try{
 const info=await send('Target.getTargetInfo',{targetId},undefined);if(info.targetInfo.type!=='page')throw new Error('task target is not page');
 ({sessionId}=await send('Target.attachToTarget',{targetId,flatten:true},undefined));
 await send('Page.enable');await send('Runtime.enable');await send('Log.enable');await send('Page.bringToFront');
 const nav=await send('Page.navigate',{url});if(nav.errorText)throw new Error(nav.errorText);
 let first=null;const deadline=Date.now()+90000;
 while(Date.now()<deadline){
  await sleep(500);
  const v=await evalValue(`(()=>{const s=window.nexusGallery?.status?.();const p=s?.diagnostics?.physics;const b=s?.diagnostics?.bevy;return {href:location.href,search:location.search,title:document.title,dom_error:document.querySelector('#error')?.textContent?.trim()??null,submitted_tick:s?.submitted_tick??p?.submitted_tick??null,authored_tick:s?.authored_tick??p?.authored_tick??null,complete:s?.complete??null,error:s?.error??p?.error??null,observation:s?.observation??null,physics_observation:p?.observation??null,mapped_readback_bytes:p?.mapped_readback_bytes??s?.mapped_readback_bytes??null,gpu_solver_sample:p?.gpu_solver_sample??null,bevy:b?{main_frames:b.main_frames,wall_fps:b.wall_fps,fixed_update_iterations:b.fixed_update_iterations,render:b.render??null}:null,hud_text:document.querySelector('#diagnostics')?.textContent??null};})()`);
  if(v?.href!==url)continue;
  if(v.search||v.dom_error||v.error)throw new Error('page/search/status error '+JSON.stringify({search:v.search,dom_error:v.dom_error,error:v.error}));
  const tick=v.submitted_tick;
  if(Number.isSafeInteger(tick)&&tick>0){
   if(!first){first={sampled_at_ms:Date.now()-t0,...v};samples.push(first);}
   else if(tick>=first.submitted_tick+60){samples.push({sampled_at_ms:Date.now()-t0,...v});break;}
  }
 }
 if(samples.length!==2)failure='did not observe two normal submitted ticks separated by at least 60 within 90s';
 if(pageErrors.length)failure=(failure?failure+'; ':'')+'browser errors observed';
 await fs.writeFile(out+'/summary.json',JSON.stringify({url,targetId,query_free:true,source_revision:'c46fd5552d9d043e8ccd5ff137205d33b06601ef',elapsed_ms:Date.now()-t0,samples,page_errors:pageErrors,failure},null,2)+'\n');
} catch(e){failure=String(e);await fs.writeFile(out+'/summary.json',JSON.stringify({url,targetId,query_free:true,elapsed_ms:Date.now()-t0,samples,page_errors:pageErrors,failure},null,2)+'\n');}
finally{if(sessionId){try{await send('Target.detachFromTarget',{sessionId},undefined,5000);}catch(e){errors.push(String(e));}}relay.close();}
console.log(JSON.stringify({url,samples:samples.map(s=>({tick:s.submitted_tick,mapped_readback_bytes:s.mapped_readback_bytes,main_frames:s.bevy?.main_frames,render_frames:s.bevy?.render?.completed_frames})),failure,output:out}));
if(failure)process.exitCode=1;
