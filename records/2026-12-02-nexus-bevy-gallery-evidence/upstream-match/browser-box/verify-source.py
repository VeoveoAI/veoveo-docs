from pathlib import Path
from hashlib import sha256
import json
import subprocess
import sys
import tomllib

tree,bundle = map(Path,sys.argv[1:])
def sha(path): return sha256(path.read_bytes()).hexdigest()
def git(*args): return subprocess.check_output(['git','-C',str(tree),*args],stderr=subprocess.DEVNULL)
matched = bundle.parent/'upstream-match-bundle-c94/Cargo.lock'
old = tomllib.loads(matched.read_text())['package']
new = tomllib.loads((bundle/'Cargo.lock').read_text())['package']
changes = [(before, after) for before, after in zip(old,new,strict=True) if before != after]
assert len(changes) == 1
before,after = changes[0]
assert before['name'] == after['name'] == 'nexus_examples_3d'
assert set(after['dependencies']) - set(before['dependencies']) == {'futures','serde_json','wasm-bindgen','wasm-bindgen-futures'}
changed = git('diff','--name-only','HEAD').decode().splitlines()
changed += git('ls-files','--others','--exclude-standard').decode().splitlines()
assert len(changed) == 8, changed
base = git('rev-parse','HEAD').decode().strip()
portability = 'e1e461f1449e9a603d79a9141d6e7dacec99f844'
primary = Path('/Users/rozgo/VeoveoAI/nexus')
shaders = [file for file in changed if file.startswith('src_rbd_shaders/')]
for name in shaders:
    expected = subprocess.check_output(['git','-C',str(primary),'show',f'{portability}:{name}'])
    assert expected == (tree/name).read_bytes(), name

def source_record(filename):
    try: original = git('show',f'HEAD:{filename}')
    except subprocess.CalledProcessError: original = None
    return {'before_sha256': sha256(original).hexdigest() if original else None,
            'after_sha256': sha(tree/filename)}

authorship = ['crates/examples3d/stress_scenes/box_pile.rs', 'crates/examples3d/stress_scenes/common.rs']
for authored in authorship:
    assert git('show',f'HEAD:{authored}') == (tree/authored).read_bytes()
manifest = {
    'basis': 'Supplemental same-browser RBD solver comparison, browser shader portability patched',
    'upstream_commit': base,
    'shader_portability_commit': portability,
    'shader_portability_files': shaders,
    'read_only_convergence_getter_commit': 'c207797810cc4f9602244a8bd50bd96181a9192e',
    'comparison_native_lock_sha256': sha(matched),
    'lock_sha256': sha(bundle/'Cargo.lock'),
    'patch_sha256': sha(bundle/'browser-box-reference.patch'),
    'files': {filename: source_record(filename) for filename in changed},
    'unmodified_authorship': {name: sha(tree/name) for name in authorship},
    'expected_checkpoints': [1,60,240,600],
    'wasm_bindgen_version': '0.2.130',
}
(bundle/'manifest.json').write_text(json.dumps(manifest,indent=2)+'\n')
