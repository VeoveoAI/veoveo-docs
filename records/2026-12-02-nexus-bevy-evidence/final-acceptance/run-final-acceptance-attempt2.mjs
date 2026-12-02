import { spawn, spawnSync } from 'node:child_process';
import { createWriteStream, readFileSync, writeFileSync } from 'node:fs';
import { createHash, randomUUID } from 'node:crypto';
import { once } from 'node:events';
const root='/tmp/nexus-bevy-qualification-2026-12-02';
const repo='/Users/rozgo/VeoveoAI/nexus';
const brief=`${root}/final-acceptance-brief.txt`;
const model='deepinfra/XiaomiMiMo/MiMo-V2.6-Pro';
const bin='/Users/rozgo/.opencode/bin/opencode';
const sessionId=`ses_${randomUUID().replaceAll('-','')}`;
const args=['run','--model',model,'--format','json','--session',sessionId,'--title','Nexus Bevy final qualification','--file',brief,'Read the attached final-acceptance brief and perform it exactly. Use actual read-only tool calls, preserve the requested scope, and provide a concise engineering verdict with the evidence you personally verified.'];
const versionResult=spawnSync(bin,['--version'],{cwd:repo,encoding:'utf8'});
const started=new Date().toISOString();
const base={model,session_id_requested:sessionId,argv:[bin,...args],cwd:repo,cli_version:String(versionResult.stdout||'').trim(),cli_version_exit:versionResult.status,brief_path:brief,brief_sha256:createHash('sha256').update(readFileSync(brief)).digest('hex'),report_path:'/Users/rozgo/VeoveoAI/veoveo-docs/records/2026-12-02-nexus-bevy-qualification.md',report_sha256:createHash('sha256').update(readFileSync('/Users/rozgo/VeoveoAI/veoveo-docs/records/2026-12-02-nexus-bevy-qualification.md')).digest('hex'),started_utc:started};
writeFileSync(`${root}/final-acceptance-invocation-attempt2.json`,JSON.stringify(base,null,2)+'\n');
const stdoutPath=`${root}/final-acceptance-attempt2.stdout.jsonl`,stderrPath=`${root}/final-acceptance-attempt2.stderr.log`;
const out=createWriteStream(stdoutPath),err=createWriteStream(stderrPath);
const child=spawn(bin,args,{cwd:repo,stdio:['ignore','pipe','pipe']});
child.stdout.pipe(out);child.stderr.pipe(err);
const finished=Promise.all([once(out,'finish'),once(err,'finish')]);
const [code,signal]=await once(child,'close');
await finished;
const stdout=readFileSync(stdoutPath,'utf8'),stderr=readFileSync(stderrPath,'utf8');const events=[];
for(const line of stdout.split(/\r?\n/)){if(!line.trim())continue;try{events.push(JSON.parse(line))}catch{}}
const ids=new Set();for(const e of events){for(const v of [e.sessionID,e.sessionId,e.session_id,e.part?.sessionID,e.part?.sessionId])if(typeof v==='string'&&v)ids.add(v);}
const meta={...base,finished_utc:new Date().toISOString(),exit_code:code,signal,stdout_path:stdoutPath,stdout_bytes:Buffer.byteLength(stdout),stdout_sha256:createHash('sha256').update(stdout).digest('hex'),stderr_path:stderrPath,stderr_bytes:Buffer.byteLength(stderr),stderr_sha256:createHash('sha256').update(stderr).digest('hex'),json_event_count:events.length,observed_session_ids:[...ids],session_id_matches_requested:ids.has(sessionId)};
writeFileSync(`${root}/final-acceptance-run-attempt2.json`,JSON.stringify(meta,null,2)+'\n');
console.log(JSON.stringify(meta));
if(code!==0)process.exitCode=code??1;
