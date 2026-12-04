import fs from 'node:fs/promises';
import path from 'node:path';
import { createHash } from 'node:crypto';
import { setTimeout as sleep } from 'node:timers/promises';
import { connect } from '/Users/rozgo/VeoveoAI/tools/devtools-relay/client.mjs';
const targetId=process.env.NEXUS_CHROME_TARGET_ID;
const base='http://127.0.0.1:8791/gallery/';
const out='/tmp/nexus-bevy-joint-expansion-2026-12-03/chrome-controls-stable';
if(!targetId) throw new Error('NEXUS_CHROME_TARGET_ID is required');
await fs.mkdir(out,{recursive:false});
const hash=b=>createHash('sha256').update(b).digest('hex');
const relay=await connect(); let sessionId;
const bounded=(label,p,ms=20000)=>Promise.race([p,new Promise((_,rej)=>setTimeout(()=>rej(new Error(`${label} timeout ${ms}ms`)),ms))]);
const send=(method,params={})=>bounded(method,relay.send(method,params,sessionId));
async function evalv(expr){const r=await send('Runtime.evaluate',{expression:expr,returnByValue:true,awaitPromise:true});if(r.exceptionDetails)throw new Error(r.exceptionDetails.exception?.description??r.exceptionDetails.text);if(!Object.hasOwn(r.result??{},'value'))throw new Error('no value: '+JSON.stringify(r));return r.result.value;}
const statusExpr='window.nexusGallery?.status?.() ?? null';
async function waitFor(label,pred,timeout=90000){const start=Date.now();let last=null;while(Date.now()-start<timeout){await sleep(250);last=await evalv(`(${statusExpr})`);if(pred(last))return last;}throw new Error(`${label} timeout; last=${JSON.stringify(last)}`);}
async function key(key,code,vk,text){await send('Input.dispatchKeyEvent',{type:'keyDown',key,code,windowsVirtualKeyCode:vk,text,unmodifiedText:text});await send('Input.dispatchKeyEvent',{type:'keyUp',key,code,windowsVirtualKeyCode:vk});}
async function screenshot(label,clip){const r=await send('Page.captureScreenshot',{format:'png',fromSurface:true,captureBeyondViewport:false,clip});const b=Buffer.from(r.data,'base64');const f=path.join(out,label+'.png');await fs.writeFile(f,b);return {path:f,bytes:b.length,sha256:hash(b),png:b.subarray(0,8).toString('hex')==='89504e470d0a1a0a'};}
async function mouse(method,x,y,extra={}){return send('Input.dispatchMouseEvent',{type:method,x,y,...extra});}
async function run(label,slug,dim){
 const url=base+slug+'/';
 await send('Page.navigate',{url});
 const initial=await waitFor(label+' initial',s=>s?.diagnostics?.physics&&s.diagnostics.physics.submitted_tick>=2);
 const box=await evalv(`(()=>{const c=document.querySelector('#nexus-canvas');const r=c.getBoundingClientRect();return {rect:{x:r.x,y:r.y,width:r.width,height:r.height},focus:document.activeElement===c,viewport:[innerWidth,innerHeight,devicePixelRatio]}})()`);
 const x=box.rect.x+box.rect.width/2, y=box.rect.y+box.rect.height/2;
 await mouse('mouseMoved',x,y,{buttons:0});await mouse('mousePressed',x,y,{button:'left',buttons:1,clickCount:1});await mouse('mouseReleased',x,y,{button:'left',buttons:0,clickCount:1});
 const focused=await evalv('document.activeElement?.id ?? null');
 const beforePause=(await evalv(`(${statusExpr})`)).diagnostics.physics;
 await key(' ','Space',32,' ');
 const paused=await waitFor(label+' pause',s=>s?.diagnostics?.physics?.paused===true);
 await sleep(1000);const hold1=(await evalv(`(${statusExpr})`)).diagnostics.physics;await sleep(1000);const hold2=(await evalv(`(${statusExpr})`)).diagnostics.physics;
 if(!hold1.paused||!hold2.paused||hold1.submitted_tick!==hold2.submitted_tick)throw new Error(`${label}: pause tick advanced ${JSON.stringify([hold1.submitted_tick,hold2.submitted_tick])}`);
 const preStep=hold2.submitted_tick;await key('n','KeyN',78,'n');
 const stepped=await waitFor(label+' step',s=>s?.diagnostics?.physics?.paused===true&&s.diagnostics.physics.submitted_tick===preStep+1);
 await sleep(1000);const afterStep=(await evalv(`(${statusExpr})`)).diagnostics.physics;
 if(afterStep.submitted_tick!==preStep+1||!afterStep.paused)throw new Error(`${label}: paused step not stable`);
 const r=box.rect, clip={x:r.x+r.width*.24,y:r.y+r.height*.22,width:r.width*.52,height:r.height*.58,scale:1};
 const beforeCamera=await screenshot(label+'-camera-before',clip);
 if(dim==='2d'){
   await mouse('mouseMoved',x,y,{buttons:0});await mouse('mousePressed',x,y,{button:'left',buttons:1,clickCount:1});await mouse('mouseMoved',x+95,y+60,{button:'left',buttons:1});await mouse('mouseReleased',x+95,y+60,{button:'left',buttons:0,clickCount:1});
   await mouse('mouseMoved',x,y,{buttons:0});await mouse('mouseWheel',x,y,{deltaX:0,deltaY:-180,buttons:0});
 } else {
   await mouse('mouseMoved',x,y,{buttons:0});await mouse('mousePressed',x,y,{button:'right',buttons:2,clickCount:1});await mouse('mouseMoved',x+100,y+45,{button:'right',buttons:2});await mouse('mouseReleased',x+100,y+45,{button:'right',buttons:0,clickCount:1});
   await mouse('mouseMoved',x,y,{buttons:0});await mouse('mousePressed',x,y,{button:'left',buttons:1,clickCount:1});await mouse('mouseMoved',x-70,y+35,{button:'left',buttons:1});await mouse('mouseReleased',x-70,y+35,{button:'left',buttons:0,clickCount:1});
   await mouse('mouseMoved',x,y,{buttons:0});await mouse('mouseWheel',x,y,{deltaX:0,deltaY:-160,buttons:0});
 }
 await sleep(750);const afterCamera=await screenshot(label+'-camera-after',clip);
 const cameraStatus=(await evalv(`(${statusExpr})`)).diagnostics.physics;
 if(cameraStatus.submitted_tick!==afterStep.submitted_tick||!cameraStatus.paused)throw new Error(`${label}: physics changed during camera input`);
 const beforeHud=await screenshot(label+'-hud-before',{x:r.x,y:r.y,width:r.width,height:r.height,scale:1});await key('h','KeyH',72,'h');await sleep(350);const afterHud=await screenshot(label+'-hud-after',{x:r.x,y:r.y,width:r.width,height:r.height,scale:1});
 const hudStatus=(await evalv(`(${statusExpr})`)).diagnostics.physics;
 if(hudStatus.submitted_tick!==cameraStatus.submitted_tick||!hudStatus.paused)throw new Error(`${label}: physics changed during HUD toggle`);
 await key('h','KeyH',72,'h');
 return {label,url,initial:{tick:initial.diagnostics.physics.submitted_tick,paused:initial.diagnostics.physics.paused},canvas:box,focused,pre_pause_tick:beforePause.submitted_tick,pause:{paused:paused.diagnostics.physics.paused,held_ticks:[hold1.submitted_tick,hold2.submitted_tick],hold_ms:2000},step:{before:preStep,after:afterStep.submitted_tick,paused:afterStep.paused},camera:{type:dim,real_input_events:true,physics_tick_before:afterStep.submitted_tick,physics_tick_after:cameraStatus.submitted_tick,before:beforeCamera,after:afterCamera},hud:{before:beforeHud,after:afterHud,physics_tick: hudStatus.submitted_tick},status:cameraStatus};
}
try{
 const info=await send('Target.getTargetInfo',{targetId});if(info.targetInfo.type!=='page')throw new Error('owned target is not a page');
 ({sessionId}=await send('Target.attachToTarget',{targetId,flatten:true}));await send('Page.enable');await send('Runtime.enable');await send('Log.enable');await send('Page.bringToFront');
 const results=[];
 results.push(await run('multibody-pendulum','multibody-pendulum','3d'));
 results.push(await run('prismatic-joints','prismatic-joints','3d'));
 const report={targetId,base,started_utc:new Date().toISOString(),results,passed:results.length===2};
 await fs.writeFile(path.join(out,'summary.json'),JSON.stringify(report,null,2)+'\n');console.log(JSON.stringify({passed:report.passed,results:results.map(x=>({label:x.label,step:x.step,camera:x.camera,hud:x.hud,focused:x.focused}))},null,2));
}catch(e){await fs.writeFile(path.join(out,'failure.json'),JSON.stringify({error:String(e),stack:e.stack},null,2)+'\n');console.error(e);process.exitCode=1;
}finally{if(sessionId){try{await send('Target.detachFromTarget',{sessionId});}catch{}}await relay.close();}
