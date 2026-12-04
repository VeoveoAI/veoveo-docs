"""Record fast-forward delivery and README dependency pins for the qualified fork."""
from datetime import datetime,timezone
from pathlib import Path
import subprocess,json,sys

s=Path(__file__).resolve().parent
repo=Path('/Users/rozgo/VeoveoAI/nexus')
code=sys.argv[1]
dest=s/'publication.json'
assert not dest.exists()
def git(*args):return subprocess.run(['git',*args],cwd=repo,text=True,check=True,capture_output=True)
assert git('rev-parse','HEAD').stdout.strip()==code
assert not git('status','--porcelain').stdout
branch=git('branch','--show-current').stdout.strip()
assert branch=='bevy-0.20.1'
start=git('ls-remote','--heads','origin',f'refs/heads/{branch}').stdout.split()[0]
git('merge-base','--is-ancestor',start,code)
old='d12b998bc98857c67d90a1f01969d28a54734067'
files=[f'crates/bevy_nexus{dim}d/README.md' for dim in (2,3)]
for f in files:
    p=repo/f; t=p.read_text(); assert t.count(old)==1
for f in files:
    p=repo/f;p.write_text(p.read_text().replace(old,code))
git('diff','--check');git('add','--',*files);assert set(git('diff','--name-only','--cached').stdout.splitlines())==set(files)
git('commit','-m','Pin Bevy adapter consumers to the qualified interactive terrain gallery','--',*files)
head=git('rev-parse','HEAD').stdout.strip()
start_time=datetime.now(timezone.utc).isoformat();r=git('push','origin',branch);finish=datetime.now(timezone.utc).isoformat();published=git('ls-remote','--heads','origin',f'refs/heads/{branch}').stdout.split()[0]
assert published==head and not git('status','--porcelain').stdout
obj=dict(previous=start,qualified_source=code,readme_paths=files,published_head=published,branch=branch,remote='https://github.com/VeoveoAI/nexus',push_start_utc=start_time,push_end_utc=finish,stdout=r.stdout,stderr=r.stderr,working_tree_clean=True)
dest.write_text(json.dumps(obj,indent=2)+'\n');print(json.dumps(obj,indent=2))
