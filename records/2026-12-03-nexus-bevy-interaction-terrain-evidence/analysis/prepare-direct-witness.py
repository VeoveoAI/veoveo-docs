from pathlib import Path
import shutil
s=Path(__file__).resolve().parent;target=s/'upstream-witness'
shutil.copyfile(s/'upstream-observe/Cargo.lock',target/'Cargo.lock')
for d,scene in ((2,'polyline'),(3,'trimesh')):
    p=target/f'crates/examples{d}d/rbd_{scene}{d}.rs';t=p.read_text()
    a='                    let x = i as f32 * 1.1' if d==3 else '            let x = i as f32 * shift'
    if d==3:a='                let x = i as f32 * 1.1'
    filter='                if !matches!((j,i,k), (4,-9,-7) | (4,9,5)) { continue; }\n' if d==3 else '            if !matches!((i,j), (17,3) | (81,3)) { continue; }\n'
    assert t.count(a)==1;t=t.replace(a,filter+a)
    a='                if let Some(name) = match (j,i,k)' if d==3 else '            if let Some(name) = match (i,j)'
    li=t.index(a);ri=t.index('subjects.push((name,handle));}',li)+len('subjects.push((name,handle));}')
    names='i<0' if d==3 else 'i==17'
    t=t[:li]+('                ' if d==3 else '            ')+f'subjects.push((if {names} {{"terrain-probe-left"}} else {{"terrain-probe-right"}},handle));'+t[ri:]
    # Optional, separate negative control. Retain the actual floor entity, disable only its collision mask.
    m='\n    let shape = collider.shared_shape().clone();';require='\n    let handle = state.insert_rigid_body(body, collider, no_coupling);';assert t.count(m+require)==1
    t=t.replace(m+require,'\n    let mut collider=collider;\n    if std::env::var_os("NEXUS_WITNESS_NO_TERRAIN_CONTACT").is_some() { collider.set_collision_groups(InteractionGroups::none()); }'+m+require)
    p.write_text(t)
