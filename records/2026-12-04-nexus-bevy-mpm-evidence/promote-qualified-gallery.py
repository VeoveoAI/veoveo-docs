"""Atomically point the established local gallery at the HTTP-verified package."""
import datetime
import hashlib
import json
import os
from pathlib import Path
from tempfile import TemporaryDirectory
from urllib.request import urlopen

root=Path('/tmp/nexus-bevy-baselines-2026-12-02/sites/75a')
here=Path(__file__).resolve().parent
stable=root/'gallery'
candidate='gallery-c46fd55-mpm'
expected_previous='gallery-e7480ac'
revision='c46fd5552d9d043e8ccd5ff137205d33b06601ef'
base='http://127.0.0.1:8791/'
report=here/'stable-publication.json'

def check(prefix):
    rows=[]
    for f in sorted((root/candidate).resolve().rglob('*')):
        if not f.is_file(): continue
        rel=f.relative_to((root/candidate).resolve()).as_posix()
        with f.open('rb') as local, urlopen(base+prefix+'/'+rel,timeout=35) as remote:
            expected=hashlib.file_digest(local,'sha256').hexdigest()
            actual=hashlib.sha256(); size=0
            for chunk in iter(lambda: remote.read(1024*1024),b''):
                actual.update(chunk); size+=len(chunk)
            if remote.status!=200 or actual.hexdigest()!=expected or size!=f.stat().st_size:
                raise RuntimeError(rel)
            rows.append({'path':rel,'bytes':size,'sha256':expected,'http':remote.status})
    if len(rows)!=34 or sum(r['bytes'] for r in rows)!=198314536:
        raise RuntimeError('unexpected package size or file count')
    return rows

def publish():
    if report.exists() or not stable.is_symlink() or os.readlink(stable)!=expected_previous:
        raise RuntimeError('stable source or receipt differs from the expected starting state')
    pre=check(candidate)
    with TemporaryDirectory(prefix='.gallery-switch-',dir=root) as temp:
        link=Path(temp)/'pointer'
        link.symlink_to(candidate)
        os.replace(link,stable)
        try:
            result=check('gallery')
            if result!=pre: raise RuntimeError('candidate and stable routes differ')
        except BaseException:
            link.symlink_to(expected_previous)
            os.replace(link,stable)
            raise
    report.write_text(json.dumps({'previous':expected_previous,'current':os.readlink(stable),
                    'source':revision,'base':base+'gallery/','files':result,'scenes':29,
                    'bytes':sum(r['bytes'] for r in result),'utc':datetime.datetime.now(datetime.timezone.utc).isoformat()},indent=2)+'\n')

if __name__=='__main__': publish()
