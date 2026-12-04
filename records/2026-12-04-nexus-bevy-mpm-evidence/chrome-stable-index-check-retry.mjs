import fs from 'node:fs/promises';
import {setTimeout as sleep} from 'node:timers/promises';
import {connect} from '/Users/rozgo/VeoveoAI/tools/devtools-relay/client.mjs';
const targetId='94E422E49F16A4E114E6B86C847D423A';
const url='http://127.0.0.1:8791/gallery/';
const out='/tmp/nexus-bevy-mpm-2026-12-04/chrome-stable-index-retry';
await fs.mkdir(out,{recursive:false});
const relay=await connect();let sessionId;const timeout=(label,promise,ms=15000)=>Promise.race([promise,new Promise((_,reject)=>setTimeout(()=>reject(new Error(label+' timeout')),ms))]);
const send=(method,params={},session=sessionId,ms=15000)=>timeout(method,relay.send(method,params,session),ms);
const evaluate=async(expression)=>{const r=await send('Runtime.evaluate',{expression,returnByValue:true,awaitPromise:true});if(r.exceptionDetails)throw new Error(r.exceptionDetails.exception?.description??r.exceptionDetails.text);return r.result?.value??null;};
let failure=null;const t0=Date.now();
try{
 const info=await send('Target.getTargetInfo',{targetId},undefined);if(info.targetInfo.type!=='page')throw new Error('task target is not a page');
 ({sessionId}=await send('Target.attachToTarget',{targetId,flatten:true},undefined));
 await send('Page.enable');await send('Runtime.enable');await send('Page.bringToFront');
 const nav=await send('Page.navigate',{url});if(nav.errorText)throw new Error(nav.errorText);
 let state=null;for(let i=0;i<100;i++){await sleep(150);state=await evaluate(`(()=>({href:location.href,title:document.title,links:[...document.querySelectorAll('section a')].map(a=>({text:a.textContent.trim(),href:a.getAttribute('href'),url:a.href,section:a.closest('section')?.getAttribute('aria-labelledby')})),sections:[...document.querySelectorAll('section')].map(s=>({id:s.getAttribute('aria-labelledby'),count:s.querySelectorAll('a').length}))}))()`);if(state?.href===url&&state.links?.length)break;}
 if(state?.href!==url)throw new Error('stable index did not settle');
 const request=await evaluate(`Promise.all([...document.querySelectorAll('section a')].map(async a=>({href:a.getAttribute('href'),status:(await fetch(a.href,{method:'HEAD',cache:'no-store'})).status})))`);
 const sections=state.sections;const sectionLinks=sections.reduce((n,s)=>n+s.count,0);
 const result={url,targetId,elapsed_ms:Date.now()-t0,index:state,link_requests:request,counts:{total:state.links.length,sections,section_links:sectionLinks,unique:new Set(state.links.map(x=>x.href)).size},all_links_resolve:request.length===29&&request.every(x=>x.status===200),source_revision:'c46fd5552d9d043e8ccd5ff137205d33b06601ef'};
 if(result.counts.total!==29||result.counts.unique!==29||sectionLinks!==29||!result.all_links_resolve)failure='stable index link verification failed';
 result.failure=failure;await fs.writeFile(out+'/summary.json',JSON.stringify(result,null,2)+'\n');
}catch(e){failure=String(e);await fs.writeFile(out+'/summary.json',JSON.stringify({url,targetId,elapsed_ms:Date.now()-t0,failure},null,2)+'\n');}
finally{if(sessionId){try{await send('Target.detachFromTarget',{sessionId},undefined,5000);}catch{}}relay.close();}
console.log(JSON.stringify({url,failure,output:out}));if(failure)process.exitCode=1;
