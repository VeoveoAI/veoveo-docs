import { connect } from '/Users/rozgo/VeoveoAI/tools/devtools-relay/client.mjs';
import { writeFileSync } from 'node:fs';
import { createHash } from 'node:crypto';
const root='/tmp/nexus-bevy-qualification-2026-12-02',url='http://127.0.0.1:8790/';
const c=await connect(),started=new Date().toISOString();let targetId,sessionId;
const result={url,started,browser_events:[],source:'ninth staged site (WASM SHA 4c1712d5cf9c1a5fdabaf393fb61f6d56ba17da9719400518a9727d21ee772f8)'};
const bounded=(p,ms)=>new Promise((resolve,reject)=>{const timer=setTimeout(()=>reject(Error(`CDP timeout after ${ms}ms`)),ms);p.then(v=>{clearTimeout(timer);resolve(v)},e=>{clearTimeout(timer);reject(e)});});
const errCheck=s=>s?.phase==='error'||!!s?.error;
const ready=s=>Number.isSafeInteger(s?.generation)&&s.phase==='paused'&&
 s.submitted_tick===0&&s.observed_tick===0&&s.last_draw_tick===0;
const complete=s=>s?.phase==='complete'&&s.submitted_tick===600&&
 s.observed_tick===600&&s.last_draw_tick===600&&
 (s.gpu?.timestamp_query_supported===false||
  (s.gpu?.timestamp_query_supported===true&&
   s.metrics?.gpu_physics_tick===600&&s.metrics?.gpu_conversion_tick===600&&
   s.metrics?.gpu_draw_tick===600));
const sameHandles=s=>s?.shared_device===true&&s.gpu?.same_device_handle===true&&
 s.gpu?.same_queue_handle===true;
const vector=(values,len)=>Array.isArray(values)&&values.length===len&&values.every(Number.isFinite);
const validBody=b=>Number.isSafeInteger(b?.id)&&typeof b.entity_instance==='string'&&
 vector(b.translation,3)&&vector(b.rotation_xyzw,4)&&vector(b.render_translation,3)&&
 vector(b.render_rotation_xyzw,4)&&Number.isFinite(b.render_position_error_m)&&
 Number.isFinite(b.render_rotation_error)&&b.render_position_error_m<=1e-5&&b.render_rotation_error<=1e-5;
const validObservation=(obs,generation)=>!!obs&&obs.generation===generation&&
 Number.isSafeInteger(obs.tick)&&obs.tick>=0&&obs.tick<=600&&
 obs.first_invalid_tick===null&&obs.invalid_reason===null&&
 Number.isSafeInteger(obs.collision_pairs)&&obs.collision_pairs>=0&&
 Number.isSafeInteger(obs.peak_collision_pairs)&&obs.peak_collision_pairs>=obs.collision_pairs&&
 Number.isSafeInteger(obs.pair_capacity)&&obs.peak_collision_pairs<obs.pair_capacity&&
 Array.isArray(obs.bodies)&&obs.bodies.length<=4&&obs.bodies.every(validBody)&&
 Array.isArray(obs.missing_body_ids)&&Array.isArray(obs.discarded_body_ids);
const observationAt=(status,tick,id)=>status?.observations?.findLast(
 o=>o.generation===status.generation&&o.tick===tick&&o.bodies?.some(b=>b.id===id));
const bodyAt=(status,tick,id)=>observationAt(status,tick,id)?.bodies.find(b=>b.id===id);
try{
 const t=await bounded(c.send('Target.createTarget',{url,newWindow:true}),15000);targetId=t.targetId;result.targetId=targetId;
 const a=await bounded(c.send('Target.attachToTarget',{targetId,flatten:true}),15000);sessionId=a.sessionId;
 const send=(m,p={},ms=15000)=>bounded(c.send(m,p,sessionId),ms);
 await send('Page.enable');await send('Runtime.enable');
 c.on(m=>{if(m.sessionId===sessionId&&(m.method==='Runtime.exceptionThrown'||m.method==='Runtime.consoleAPICalled'))result.browser_events.push(m);});
 const evaluate=async expression=>{const e=await send('Runtime.evaluate',{expression,returnByValue:true,awaitPromise:true},30000);if(e.exceptionDetails)throw Error(JSON.stringify(e.exceptionDetails));return e.result?.value;};
 const status=()=>evaluate('window.nexusReference?.status?.()??null');
 const waitFor=async(pred,ms=120000,label='condition',interval=125,ignoreError=()=>false)=>{const start=Date.now(),samples=[];let s=null;while(Date.now()-start<ms){s=await status();if(s)samples.push({elapsed_ms:Date.now()-start,phase:s.phase,submitted_tick:s.submitted_tick,observed_tick:s.observed_tick,generation:s.generation});if(pred(s))return {status:s,elapsed_ms:Date.now()-start,samples};if(errCheck(s)&&!ignoreError(s))return {status:s,elapsed_ms:Date.now()-start,samples,error:true};await new Promise(r=>setTimeout(r,interval));}return {status:s,elapsed_ms:Date.now()-start,samples,timeout:true};};
 const click=async selector=>{
  const enabled=await evaluate(`new Promise(resolve=>{const start=performance.now();function check(){
   const element=document.querySelector(${JSON.stringify(selector)});
   if(element&&!element.disabled&&element.getClientRects().length){resolve(true);return;}
   if(performance.now()-start>=2000){resolve(false);return;}
   setTimeout(check,20);
  }check();})`);
  if(enabled!==true)throw Error('control missing, hidden or disabled: '+selector);
  const q=await send('DOM.getDocument');const n=await send('DOM.querySelector',{nodeId:q.root.nodeId,selector});if(!n.nodeId)throw Error('element not found: '+selector);const b=await send('DOM.getBoxModel',{nodeId:n.nodeId});const p=b.model.content;if(!p?.length)throw Error('element has no box: '+selector);const x=(p[0]+p[2]+p[4]+p[6])/4,y=(p[1]+p[3]+p[5]+p[7])/4;for(const [type,extra] of [['mouseMoved',{}],['mousePressed',{button:'left',clickCount:1}],['mouseReleased',{button:'left',clickCount:1}]])await send('Input.dispatchMouseEvent',{type,x,y,...extra});return {selector,x,y};};
 const key=async(k,code,windowsVirtualKeyCode)=>{await send('Input.dispatchKeyEvent',{type:'keyDown',key:k,code,windowsVirtualKeyCode,nativeVirtualKeyCode:windowsVirtualKeyCode});await send('Input.dispatchKeyEvent',{type:'keyUp',key:k,code,windowsVirtualKeyCode,nativeVirtualKeyCode:windowsVirtualKeyCode});};
 const twoFrames=()=>evaluate('new Promise(resolve=>requestAnimationFrame(()=>requestAnimationFrame(()=>resolve(true))))');
 const screenshot=async name=>{const x=await send('Page.captureScreenshot',{format:'png',captureBeyondViewport:false},30000);const b=Buffer.from(x.data,'base64'),path=`${root}/${name}.png`;
  if(b.length<24||b.subarray(0,8).toString('hex')!=='89504e470d0a1a0a')throw Error('invalid screenshot PNG: '+name);
  const width=b.readUInt32BE(16),height=b.readUInt32BE(20);
  if(width===0||height===0)throw Error('empty screenshot PNG: '+name);
  writeFileSync(path,b);return {path,width,height,bytes:b.length,sha256:createHash('sha256').update(b).digest('hex')};};
 const pickStatus=s=>({phase:s?.phase,scenario:s?.scenario,generation:s?.generation,submitted_tick:s?.submitted_tick,observed_tick:s?.observed_tick,last_draw_tick:s?.last_draw_tick,active_instances:s?.active_instances,active_hinges:s?.active_hinges,added_bodies:s?.added_bodies,removed_bodies:s?.removed_bodies,moved_body_slots:s?.moved_body_slots,error:s?.error,notice:s?.notice,shared_device:s?.shared_device,gpu:s?.gpu,metrics:s?.metrics,observations:s?.observations});
 const observe=async(ids,stage)=>{
  const out=[];
  for(const id of ids){
   const before=await status();
   if(!before||errCheck(before)||before.submitted_tick!==before.observed_tick)throw Error('observation requires a stationary observed tick: '+stage);
   const prevBytes=before.metrics.mapped_readback_bytes;
   const accepted=await evaluate(`window.nexusReference.command('observe:${id}')`);
   const hasNewSample=s=>(s?.metrics?.mapped_readback_bytes||0)>prevBytes&&
    (()=>{const o=(s?.observations||[]).at(-1);return validObservation(o,before.generation)&&o.tick===before.observed_tick&&o.bodies.length===1&&o.bodies[0].id===id})();
   const w=await waitFor(hasNewSample,20000,`observe body ${id}`,100);
   if(accepted!==true||w.timeout||!w.status||errCheck(w.status)||!hasNewSample(w.status))throw Error(`body observation failed for id ${id} at ${stage}: ${JSON.stringify({accepted,timeout:w.timeout,status:pickStatus(w.status)})}`);out.push({id,accepted,stage,prevBytes,status:pickStatus(w.status),timed_out:!!w.timeout});
  }
  return out;
 };
 const startup=async()=>{
  const begin=Date.now(),samples=[];
  result.startup_poll=samples;
  while(Date.now()-begin<120000){
   const sample=await evaluate(`(()=>{
    const phase=document.getElementById('phase')?.textContent?.trim()??null;
    const notice=document.getElementById('notice')?.textContent?.trim()??null;
    try { return {phase,notice,status:window.nexusReference?.status?.()??null}; }
    catch(error) { return {phase,notice,status:null,exception:String(error)}; }
   })()`);
   const elapsed_ms=Date.now()-begin;
   samples.push({elapsed_ms,phase:sample.phase,notice:sample.notice,
    status_phase:sample.status?.phase,exception:sample.exception});
   const domPhase=sample.phase?.toLowerCase();
   if(domPhase==='error'||errCheck(sample.status)){
    throw Error('browser app startup failed: '+JSON.stringify(sample));
   }
   if(sample.exception&&!(domPhase==='loading'&&sample.exception.includes("reading '__wbindgen_free'"))){
    throw Error('unexpected startup status exception: '+JSON.stringify(sample));
   }
   if(ready(sample.status))return {status:sample.status,elapsed_ms,samples};
   await new Promise(r=>setTimeout(r,250));
  }
  throw Error('browser app did not become ready during the 120-second startup deadline');
 };
 const init=await startup();
 result.startup={elapsed_ms:init.elapsed_ms,trace:init.samples,status:pickStatus(init.status),screenshot:await screenshot('browser-ninth-initial-full')};
 if(init.timeout||errCheck(init.status)||!ready(init.status)||!sameHandles(init.status)||
    init.status.generation!==0||init.status.scenario!=='jointed-stack'||
    init.status.active_instances!==67||init.status.active_hinges!==1||
    !validObservation(observationAt(init.status,0,1),0))throw Error('startup failed/not ready: '+JSON.stringify(result.startup.status));
 // Jointed-stack full 600-tick run via the real Play control.
 const playClick=await click('button[data-command="play"]');
 const runStart=Date.now(),runTrace=[],runObs=new Map(),poseRequests=[];let jointed=null,nextPoseRequest=15;
 while(Date.now()-runStart<300000){
   jointed=await status();
   if(jointed){runTrace.push({elapsed_ms:Date.now()-runStart,phase:jointed.phase,submitted_tick:jointed.submitted_tick,observed_tick:jointed.observed_tick,last_draw_tick:jointed.last_draw_tick,generation:jointed.generation});for(const o of jointed.observations||[]){const key=JSON.stringify(o);runObs.set(key,o);}if(jointed.phase==='running'&&jointed.submitted_tick<600&&jointed.submitted_tick>=nextPoseRequest){const accepted=await evaluate("window.nexusReference.command('observe:66')");poseRequests.push({submitted_tick:jointed.submitted_tick,accepted});if(accepted!==true)throw Error('dense jointed observe:66 command rejected: '+JSON.stringify({tick:jointed.submitted_tick,accepted}));nextPoseRequest=jointed.submitted_tick+15;}}
   if(errCheck(jointed)||complete(jointed))break;
   await new Promise(r=>setTimeout(r,75));
 }
 const runElapsed=Date.now()-runStart;
 result.jointed600={playClick,pose_requests:poseRequests,elapsed_ms:runElapsed,
  timed_out:runElapsed>=300000,trace:runTrace,status:pickStatus(jointed),unique_observations:[...runObs.values()]};
 if(!complete(jointed)||errCheck(jointed)||!sameHandles(jointed)||
    !validObservation(observationAt(jointed,600,66),jointed?.generation)||
    ![...runObs.values()].every(o=>validObservation(o,jointed.generation))){
  throw Error('jointed 600-tick run failed/incomplete: '+JSON.stringify(pickStatus(jointed)));
 }
 await twoFrames();
 result.jointed600.screenshot=await screenshot('browser-ninth-jointed600');
 const byTick=new Map();for(const o of jointed.observations||[]){if(o.generation===jointed.generation&&o.bodies?.some(b=>b.id===66))byTick.set(o.tick,o);}const samples=[...byTick.values()].sort((a,b)=>a.tick-b.tick);
 const sampleGaps=samples.slice(1).map((sample,index)=>sample.tick-samples[index].tick);
 if(samples[0]?.tick!==0||samples.at(-1)?.tick!==600||Math.max(...sampleGaps)>30){
  throw Error('dense hinge sample coverage insufficient: '+JSON.stringify({ticks:samples.map(o=>o.tick),sampleGaps}));
 }
 const body66=o=>o?.bodies?.find(b=>b.id===66);
 const angle=q=>2*Math.atan2(q[2],q[3]);
 const quatRotate=(q,v)=>{const [x,y,z,w]=q,[vx,vy,vz]=v;const tx=2*(y*vz-z*vy),ty=2*(z*vx-x*vz),tz=2*(x*vy-y*vx);return [vx+w*tx+(y*tz-z*ty),vy+w*ty+(z*tx-x*tz),vz+w*tz+(x*ty-y*tx)];};
 let unwrapped=0,prevRaw=null,prevTick=null;const motor=[];
 for(const o of samples){const b=body66(o);const raw=angle(b.rotation_xyzw);let delta=0;if(prevRaw!==null){delta=raw-prevRaw;while(delta>Math.PI)delta-=2*Math.PI;while(delta< -Math.PI)delta+=2*Math.PI;unwrapped+=delta;}const anchor=[...b.translation];const off=quatRotate(b.rotation_xyzw,[-0.80,0,0]);const world=[anchor[0]+off[0],anchor[1]+off[1],anchor[2]+off[2]];const speed=prevTick===null?null:delta/((o.tick-prevTick)/60);const drift=Math.hypot(world[0]-3.05,world[1]-2.30,world[2]-0.0);motor.push({tick:o.tick,raw_angle_rad:raw,unwrapped_angle_rad:unwrapped,interval_angular_speed_rad_s:speed,position:b.translation,world_anchor:world,world_anchor_drift_m:drift,render_position_error_m:b.render_position_error_m,render_rotation_error:b.render_rotation_error,invalid_tick:o.first_invalid_tick,collision_pairs:o.collision_pairs});prevRaw=raw;prevTick=o.tick;}
 const tickGaps=motor.slice(1).map((x,i)=>x.tick-motor[i].tick);result.jointed600.motor_samples=motor;result.jointed600.motor_summary={unique_ticks:motor.length,first_tick:motor[0]?.tick,last_tick:motor.at(-1)?.tick,max_tick_gap:Math.max(...tickGaps),all_increments_positive:motor.slice(1).every(x=>x.interval_angular_speed_rad_s>0),max_increment_abs_rad:Math.max(...motor.slice(1).map((sample,i)=>Math.abs(sample.unwrapped_angle_rad-motor[i].unwrapped_angle_rad))),total_rotation_rad:motor.at(-1).unwrapped_angle_rad-motor[0].unwrapped_angle_rad,mean_rate_rad_s:(motor.at(-1).unwrapped_angle_rad-motor[0].unwrapped_angle_rad)/((motor.at(-1).tick-motor[0].tick)/60)};
 if(!result.jointed600.motor_summary.all_increments_positive||
    !Number.isFinite(result.jointed600.motor_summary.total_rotation_rad)||
    result.jointed600.motor_summary.total_rotation_rad<=2*Math.PI||
    motor.some(m=>!Number.isFinite(m.world_anchor_drift_m)||m.world_anchor_drift_m>0.01)){
  throw Error('hinge direction or pivot stability failed: '+JSON.stringify(result.jointed600.motor_summary));
 }
 // The dense hinge request changes the selected body. Inspect box 1 at the final tick.
 const [finalBox1]=await observe([1],'jointed-box-1-final');
 const firstY=bodyAt(init.status,0,1)?.translation[1];
 const lastY=bodyAt(finalBox1.status,600,1)?.translation[1];
 if(!Number.isFinite(firstY)||!Number.isFinite(lastY)||lastY>=firstY)throw Error('box 1 did not show the expected gravity-driven movement');
 result.jointed600.body1_gravity={tick0_y:firstY,tick600_y:lastY,drop_m:firstY-lastY,final_observation:finalBox1};
 // Reset through UI, then Play/Pause/Step semantics.
 const generation0=jointed.generation;const reset1=await click('button[data-command="reset"]');const resetWait=await waitFor(s=>ready(s)&&s.generation>generation0,30000,'reset after 600');result.reset_after600={click:reset1,elapsed_ms:resetWait.elapsed_ms,status:pickStatus(resetWait.status)};
 if(!resetWait.status||resetWait.timeout||errCheck(resetWait.status)||resetWait.status.phase!=='paused'||resetWait.status.generation<=generation0||resetWait.status.submitted_tick!==0||resetWait.status.observed_tick!==0)throw Error('reset after 600 failed');
 const play2=await click('button[data-command="play"]');const toPause=await waitFor(s=>s?.phase==='running'&&s?.submitted_tick>=60,30000,'play to pause point',50);result.play_to_pause={click:play2,elapsed_ms:toPause.elapsed_ms,status:pickStatus(toPause.status)};
 if(!toPause.status||toPause.timeout||errCheck(toPause.status)||toPause.status.phase!=='running'||toPause.status.submitted_tick<60)throw Error('play before pause failed');
 const pauseClick=await click('button[data-command="pause"]');const pausedWait=await waitFor(s=>s?.phase==='paused'&&s.generation===resetWait.status.generation,15000,'pause transition',50);
 if(pausedWait.timeout||errCheck(pausedWait.status)||pausedWait.status?.phase!=='paused')throw Error('pause did not transition');
 const pauseTick=pausedWait.status?.submitted_tick;const pauseObs=pausedWait.status?.observed_tick;
 await new Promise(r=>setTimeout(r,1500));const stable=await status();result.pause_semantics={click:pauseClick,tick_before_wait:pauseTick,observed_before_wait:pauseObs,status_after_1500ms:pickStatus(stable),unchanged_tick:stable?.submitted_tick===pauseTick,unchanged_observed:stable?.observed_tick===pauseObs};
 if(errCheck(stable)||stable?.phase!=='paused'||stable?.submitted_tick!==pauseTick)throw Error('pause did not hold tick');
 const stepClick=await click('button[data-command="step"]');const stepWait=await waitFor(s=>s?.phase==='paused'&&s.generation===stable.generation&&
  s.submitted_tick===pauseTick+1&&s.observed_tick===pauseTick+1&&s.last_draw_tick===pauseTick+1,15000,'single step',50);result.single_step={click:stepClick,before:pauseTick,elapsed_ms:stepWait.elapsed_ms,status:pickStatus(stepWait.status),increment:stepWait.status?.submitted_tick-pauseTick};
 if(!stepWait.status||stepWait.timeout||errCheck(stepWait.status)||stepWait.status.submitted_tick!==pauseTick+1)throw Error('single step did not advance exactly one');
 // Observe old-generation body then reset immediately through real UI; verify no old-generation observations leak back.
 const staleBefore=await status();const staleAccepted=await evaluate("window.nexusReference.command('observe:1')");if(staleAccepted!==true)throw Error('old-generation observation was not queued');const staleResetClick=await click('button[data-command="reset"]');const staleReset=await waitFor(s=>ready(s)&&s.generation>staleBefore.generation,30000,'generation reset');if(staleReset.timeout||errCheck(staleReset.status)||!ready(staleReset.status))throw Error('reset with a queued old-generation observation did not finish');
 const currentFresh=await observe([1],'after-stale-reset-current-generation');await new Promise(r=>setTimeout(r,1200));const afterStale=await status();result.stale_reply_guard={old_generation:staleBefore.generation,observe_queued:staleAccepted,current_generation_observation:currentFresh[0],reset_click:staleResetClick,new_generation:staleReset.status?.generation,status_after_1200ms:pickStatus(afterStale),all_observation_generations_current:(afterStale?.observations||[]).every(o=>o.generation===afterStale.generation),old_generation_observations:(afterStale?.observations||[]).filter(o=>o.generation!==afterStale.generation).length,nonempty_current_observations:(afterStale?.observations||[]).length>0};if(!staleReset.status||staleReset.timeout||!afterStale||afterStale.generation<=staleBefore.generation||!staleAccepted||!result.stale_reply_guard.nonempty_current_observations||!result.stale_reply_guard.all_observation_generations_current||result.stale_reply_guard.old_generation_observations!==0)throw Error('stale-generation guard failed');
 // Jointed scene rejects live removal. First exercise mapped D key on focused canvas; API fallback only if UI key does not reach it.
 const beforeRemove=await status();const focused=await click('#nexus-canvas');await key('d','KeyD',68);let rejected=await waitFor(s=>errCheck(s),15000,'jointed remove rejection',100);let via='keyboard-d';
 if(!rejected.status||!errCheck(rejected.status)){via='documented-command-remove';const accepted=await evaluate("window.nexusReference.command('remove')");rejected=await waitFor(s=>errCheck(s),15000,'jointed remove rejection API',100);result.jointed_remove_api_accepted=accepted;}
 result.jointed_topology_rejection={via,focus_click:focused,before:pickStatus(beforeRemove),after:pickStatus(rejected.status),elapsed_ms:rejected.elapsed_ms,physical_tick_unchanged:rejected.status?.submitted_tick===beforeRemove.submitted_tick,active_instances_before:beforeRemove.active_instances,active_instances_after:rejected.status?.active_instances};
 if(!rejected.status||rejected.timeout||!rejected.status.error?.includes('jointed scene rejects live insertion and removal')||rejected.status.generation!==beforeRemove.generation||rejected.status.submitted_tick!==beforeRemove.submitted_tick||rejected.status.active_instances!==beforeRemove.active_instances)throw Error('jointed live removal was not rejected without mutation');
 const genErr=rejected.status.generation;const recoverClick=await click('button[data-command="reset"]');const recover=await waitFor(s=>ready(s)&&s.generation>genErr,30000,'reset recovery',125,
  s=>s?.generation===genErr&&s.phase==='error'&&s.error===rejected.status.error);result.jointed_reset_recovery={click:recoverClick,status:pickStatus(recover.status)};
 if(!ready(recover.status)||recover.timeout||errCheck(recover.status)||recover.status.generation<=genErr||
    recover.status.active_instances!==beforeRemove.active_instances)throw Error('jointed reset did not restore authored state');
 // Select reserved-slots through the real collapsed HTML select control.
 // Preflight established: real Reset click -> Tab focuses select -> typeahead "r".
 await evaluate(`window.__scenarioEvents=[];const el=document.querySelector('#scenario');for(const type of ['input','change'])el.addEventListener(type,e=>window.__scenarioEvents.push({type,value:e.target.value,isTrusted:e.isTrusted,selectedIndex:e.target.selectedIndex,at:performance.now()}));true`);
 const beforeFocusReset=await status();const focusResetClick=await click('button[data-command="reset"]');
 const focusReset=await waitFor(s=>ready(s)&&s.generation>beforeFocusReset.generation,30000,'reset before scenario select');
 if(!focusReset.status||focusReset.timeout||errCheck(focusReset.status)||!ready(focusReset.status))throw Error('reset before scenario select failed');
 await key('Tab','Tab',9);
 const selectFocus=await evaluate(`(()=>{const e=document.querySelector('#scenario');return {activeElementId:document.activeElement?.id||'',selectedIndex:e.selectedIndex,value:e.value,disabled:e.disabled,options:[...e.options].map(o=>({value:o.value,text:o.text})),events:window.__scenarioEvents}})()`);
 if(selectFocus.activeElementId!=='scenario'||selectFocus.disabled||selectFocus.selectedIndex!==0||selectFocus.value!=='jointed-stack')throw Error('Tab did not focus the collapsed scenario select: '+JSON.stringify(selectFocus));
 await send('Input.dispatchKeyEvent',{type:'keyDown',key:'r',code:'KeyR',windowsVirtualKeyCode:82,nativeVirtualKeyCode:82,text:'r',unmodifiedText:'r'});
 await send('Input.dispatchKeyEvent',{type:'keyUp',key:'r',code:'KeyR',windowsVirtualKeyCode:82,nativeVirtualKeyCode:82});
 const reserved=await waitFor(s=>ready(s)&&s.scenario==='reserved-slots'&&s.generation>focusReset.status.generation,30000,'reserved scenario select',100);
 const selectResult=await evaluate(`(()=>{const e=document.querySelector('#scenario');return {activeElementId:document.activeElement?.id||'',selectedIndex:e.selectedIndex,value:e.value,disabled:e.disabled,events:window.__scenarioEvents}})()`);
 result.reserved_start={focusResetClick,focusResetGeneration:focusReset.status.generation,tabFocus:selectFocus,typeahead:selectResult,status:pickStatus(reserved.status)};
 if(!reserved.status||reserved.timeout||errCheck(reserved.status)||!ready(reserved.status)||reserved.status.scenario!=='reserved-slots'||selectResult.value!=='reserved-slots'||selectResult.selectedIndex!==1||!selectResult.events.some(e=>e.type==='input'&&e.isTrusted)||!selectResult.events.some(e=>e.type==='change'&&e.isTrusted))throw Error('could not select reserved-slots through trusted native select input: '+JSON.stringify({status:pickStatus(reserved.status),selectResult}));
 // Advance exactly to tick 1 and capture same-tick survivors before edits.
 const rStep=await click('button[data-command="step"]');const rTick1=await waitFor(s=>s?.generation===reserved.status.generation&&s.phase==='paused'&&s.submitted_tick===1&&s.observed_tick===1&&s.last_draw_tick===1,15000,'reserved tick1',50);result.reserved_tick1={click:rStep,status:pickStatus(rTick1.status)};
 if(!rTick1.status||rTick1.timeout||errCheck(rTick1.status)||rTick1.status.submitted_tick!==1||rTick1.status.observed_tick!==1)throw Error('reserved initial tick1 failed');
 const beforePos=await observe([2,7], 'reserved-before-edit');result.reserved_before_edit_observations=beforePos;
 // Add actual body through the UI.
 const reserved0=await status();const addClick=await click('button[data-command="append"]');const added=await waitFor(s=>s?.scenario==='reserved-slots'&&s?.added_bodies===reserved0.added_bodies+1,20000,'reserved append',100);if(!added.status||added.timeout||errCheck(added.status)||added.status.added_bodies!==reserved0.added_bodies+1)throw Error('reserved append count failed: '+JSON.stringify(pickStatus(added.status)));const addObs=await observe([2,7,100],'reserved-after-add');result.reserved_append={click:addClick,before:pickStatus(reserved0),after:pickStatus(added.status),observations:addObs};
 // Remove body 1 through the UI while keeping simulation paused at tick 1.
 const beforeRemoveR=await status();const removeClick=await click('button[data-command="remove"]');const removed=await waitFor(s=>s?.removed_bodies===beforeRemoveR.removed_bodies+1&&s?.moved_body_slots===beforeRemoveR.moved_body_slots+1,20000,'reserved remove/remap',100);if(!removed.status||removed.timeout||errCheck(removed.status)||removed.status.removed_bodies!==beforeRemoveR.removed_bodies+1||removed.status.moved_body_slots!==beforeRemoveR.moved_body_slots+1)throw Error('reserved removal/remap failed: '+JSON.stringify(pickStatus(removed.status)));const removeObs=await observe([2,7,100],'reserved-after-remove');result.reserved_remove={click:removeClick,before:pickStatus(beforeRemoveR),after:pickStatus(removed.status),observations:removeObs};
 // Replace inserted ID 100 and confirm instance identity changes while survivors keep pose.
 const beforeReplace=await status();const old100=bodyAt(beforeReplace,1,100);const replaceClick=await click('button[data-command="replace"]');const replaced=await waitFor(s=>s?.moved_body_slots===beforeReplace.moved_body_slots+1,20000,'reserved replace',100);if(!replaced.status||replaced.timeout||errCheck(replaced.status)||replaced.status.moved_body_slots!==beforeReplace.moved_body_slots+1)throw Error('reserved replacement did not remap exactly one slot');const replaceObs=await observe([2,7,100],'reserved-after-replace');const new100=bodyAt(replaceObs.find(x=>x.id===100)?.status,1,100);
 const replacementStatus=replaceObs.find(x=>x.id===100)?.status;
 result.reserved_discards=(replacementStatus?.observations||[]).filter(
  o=>o.generation===replacementStatus.generation&&o.discarded_body_ids.includes(100));
 result.reserved_replace={click:replaceClick,before:pickStatus(beforeReplace),after:pickStatus(replaced.status),old100:old100?{entity_instance:old100.entity_instance,translation:old100.translation}:null,new100:new100?{entity_instance:new100.entity_instance,translation:new100.translation}:null,identity_changed:!!old100&&!!new100&&old100.entity_instance!==new100.entity_instance,observations:replaceObs};
 const survivors={};for(const id of [2,7]){const stage=name=>result[name]?.observations?.find(x=>x.id===id)?.status?.observations?.filter(o=>o.tick===1).flatMap(o=>o.bodies.filter(b=>b.id===id)).at(-1);const stages=['reserved_before_edit_observations','reserved_append','reserved_remove','reserved_replace'];survivors[id]=Object.fromEntries(stages.map(name=>{let x;if(name==='reserved_before_edit_observations')x=result[name]?.find(z=>z.id===id)?.status?.observations?.filter(o=>o.tick===1).flatMap(o=>o.bodies.filter(b=>b.id===id)).at(-1);else x=stage(name);return [name,x?{entity_instance:x.entity_instance,translation:x.translation,rotation_xyzw:x.rotation_xyzw}:null]}));}
 result.reserved_survivor_lifecycle={survivors};for(const id of [2,7]){const vals=Object.values(survivors[id]);if(vals.some(v=>!v)||new Set(vals.map(v=>v.entity_instance)).size!==1||vals.some(v=>Math.max(...v.translation.map((n,i)=>Math.abs(n-vals[0].translation[i])))>1e-5||Math.max(...v.rotation_xyzw.map((n,i)=>Math.abs(n-vals[0].rotation_xyzw[i])))>1e-5))throw Error(`reserved survivor ${id} changed identity or pose across edits: ${JSON.stringify(vals)}`);}if(!old100||!new100||old100.entity_instance===new100.entity_instance||!added.status||!removed.status||added.status.added_bodies!==reserved0.added_bodies+1||removed.status.removed_bodies!==beforeRemoveR.removed_bodies+1||removed.status.moved_body_slots!==beforeRemoveR.moved_body_slots+1||replaced.status.moved_body_slots!==beforeReplace.moved_body_slots+1)throw Error('reserved lifecycle counters/identity assertion failed');
 // Run edited reserved scene to tick 600 so a successful edit is followed by ongoing GPU physics/rendering.
 const reservedPlay=await click('button[data-command="play"]');const rRunStart=Date.now();let rs=null;const rTrace=[];
 while(Date.now()-rRunStart<300000){
  rs=await status();
  if(rs)rTrace.push({elapsed_ms:Date.now()-rRunStart,phase:rs.phase,submitted_tick:rs.submitted_tick,
   observed_tick:rs.observed_tick,last_draw_tick:rs.last_draw_tick});
  if(errCheck(rs)||complete(rs))break;
  await new Promise(r=>setTimeout(r,100));
 }
 const reservedElapsed=Date.now()-rRunStart;
 result.reserved600={play_click:reservedPlay,elapsed_ms:reservedElapsed,
  timed_out:reservedElapsed>=300000,trace:rTrace,status:pickStatus(rs)};
 if(!complete(rs)||errCheck(rs)||!sameHandles(rs)||rs.generation!==reserved.status.generation||
    rs.added_bodies!==2||rs.removed_bodies!==2||rs.moved_body_slots!==2||
    rs.metrics?.adapter_instances_allocations!==2||rs.active_instances!==8||
    !validObservation(observationAt(rs,600,100),rs.generation)||
    !rs.observations.every(o=>validObservation(o,rs.generation))){
  throw Error('reserved edited 600-tick run failed/incomplete: '+JSON.stringify(pickStatus(rs)));
 }
 await twoFrames();
 result.reserved600.screenshot=await screenshot('browser-ninth-reserved600');
 result.exit_code=0;
}catch(e){result.error=String(e?.stack||e);result.exit_code=1;}
result.finished=new Date().toISOString();
writeFileSync(`${root}/browser-ninth-full-ui.json`,JSON.stringify(result,null,2)+'\n');
console.log(JSON.stringify({started:result.started,finished:result.finished,exit_code:result.exit_code,error:result.error||null,jointed600:{elapsed_ms:result.jointed600?.elapsed_ms,submitted:result.jointed600?.status?.submitted_tick,phase:result.jointed600?.status?.phase,motor_samples:result.jointed600?.motor_samples?.length,body1_gravity:result.jointed600?.body1_gravity},pause:result.pause_semantics,step:result.single_step?.increment,stale:result.stale_reply_guard?{new_generation:result.stale_reply_guard.new_generation,old_generation_observations:result.stale_reply_guard.old_generation_observations}:null,jointed_rejection:result.jointed_topology_rejection?{via:result.jointed_topology_rejection.via,error:result.jointed_topology_rejection.after?.error,physical_tick_unchanged:result.jointed_topology_rejection.physical_tick_unchanged}:null,recovery:result.jointed_reset_recovery?.status?{generation:result.jointed_reset_recovery.status.generation,phase:result.jointed_reset_recovery.status.phase,instances:result.jointed_reset_recovery.status.active_instances}:null,reserved:{scenario:result.reserved_start?.status?.scenario,append:result.reserved_append?.after?.added_bodies,remove:result.reserved_remove?.after?.removed_bodies,replaceIdentityChanged:result.reserved_replace?.identity_changed,survivors:result.reserved_survivor_lifecycle?.survivors,phase:result.reserved600?.status?.phase,tick:result.reserved600?.status?.submitted_tick},task_target_remains:result.task_target_remains},null,2));
if(sessionId)try{await bounded(c.send('Target.detachFromTarget',{sessionId}),1500)}catch{}
if(targetId){try{await bounded(c.send('Target.closeTarget',{targetId}),1500)}catch{};await new Promise(r=>setTimeout(r,1500));try{const t=await bounded(c.send('Target.getTargets'),1500);result.task_target_remains=t.targetInfos.some(x=>x.targetId===targetId)}catch{}}
writeFileSync(`${root}/browser-ninth-full-ui.json`,JSON.stringify(result,null,2)+'\n');
c.close();setTimeout(()=>process.exit(result.exit_code),50);
