import json, os, pathlib, subprocess, time
root=pathlib.Path('/tmp/nexus-bevy-mpm-2026-12-04')
out=root/'native-legacy-dam-activated'
out.mkdir(exist_ok=False)
bin=root/'target-native-c46/release/examples/dam-break'
png=out/'capture.png'
argv=[str(bin),'--deterministic','false','--probe-ticks','1,60,180','--fixed-per-frame','4','--screenshot',str(png)]
with (out/'stdout.log').open('wb') as stdout, (out/'stderr.log').open('wb') as stderr:
 started=time.monotonic()
 proc=subprocess.Popen(argv,cwd=root/'source-c46',stdout=stdout,stderr=stderr)
 time.sleep(0.8)
 activation=subprocess.run(['/tmp/nexus-bevy-mpm-2026-12-04/activate-own-window',str(proc.pid)],capture_output=True,check=False)
 (out/'window-activation.stdout').write_bytes(activation.stdout)
 (out/'window-activation.stderr').write_bytes(activation.stderr)
 try:
  rc=proc.wait(timeout=120)
 except subprocess.TimeoutExpired:
  proc.terminate(); rc=proc.wait(timeout=5)
  if rc is None: proc.kill(); rc=proc.wait()
 data={'argv':argv,'source':'c46fd5552d9d043e8ccd5ff137205d33b06601ef','binary_sha256':subprocess.check_output(['shasum','-a','256',str(bin)],text=True).split()[0], 'window_pid':proc.pid,'activation_exit':activation.returncode,'activation_output':activation.stdout.decode(errors='replace'),'elapsed_s':time.monotonic()-started,'exit_code':rc,'capture_exists':png.exists(),'capture_bytes':png.stat().st_size if png.exists() else 0}
 (out/'summary.json').write_text(json.dumps(data,indent=2)+'\n')
 print(json.dumps(data,indent=2))
 raise SystemExit(0 if rc==0 else rc)
