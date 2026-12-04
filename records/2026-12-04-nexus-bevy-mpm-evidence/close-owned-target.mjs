import fs from 'node:fs/promises';
import {connect} from '/Users/rozgo/VeoveoAI/tools/devtools-relay/client.mjs';
const targetId='94E422E49F16A4E114E6B86C847D423A';
const relay=await connect();
try{
 const before=await relay.send('Target.getTargetInfo',{targetId});
 const closed=await relay.send('Target.closeTarget',{targetId});
 const out={targetId,before:before.targetInfo,close_result:closed,finished_utc:new Date().toISOString()};
 await fs.writeFile('/tmp/nexus-bevy-mpm-2026-12-04/chrome-owned-target-close.json',JSON.stringify(out,null,2)+'\n');
 console.log(JSON.stringify({targetId,closed:closed.success===true,title:before.targetInfo.title,url:before.targetInfo.url}));
 if(closed.success!==true)process.exitCode=1;
}finally{relay.close();}
