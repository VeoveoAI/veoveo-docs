from pathlib import Path
from shutil import copyfile
root=Path(__file__).resolve().parent/'upstream-observe'
copyfile('/tmp/nexus-bevy-baselines-2026-12-02/upstream-match-bundle-c94/Cargo.lock',root/'Cargo.lock')
for dim,name in [(2,'rbd_compound2'),(3,'rbd_pyramid3')]:
    p=root/f'crates/examples{dim}d/{name}.rs'
    s=p.read_text()
    def replace(old,new):
        global s
        assert s.count(old)==1,(p,old)
        s=s.replace(old,new)
    replace('use khal::backend::GpuTimestamps;', 'use khal::backend::{Backend, GpuTimestamps};')
    replace('    /*\n     * Ground','    let mut subjects = Vec::new();\n\n    /*\n     * Ground')
    if dim==3:
        replace('    half_extents: Vector,','    half_extents: Vector,\n    subjects: &mut Vec<(&\'static str, RigidBodyHandle)>,')
        replace('                add_body(', '                let handle = add_body(')
        end='                    ColliderBuilder::cuboid(half_extents.x, half_extents.y, half_extents.z).build(),\n                );'
        replace(end,end+'''
                let name = match (i, j, k) {
                    (0, 25, 25) => Some("cube-base"),
                    (1, 25, 25) => Some("cube-above"),
                    (25, 37, 37) => Some("cube-middle"),
                    (49, 49, 49) => Some("cube-apex"),
                    _ => None,
                };
                if let Some(name) = name { subjects.push((name, handle)); }''')
        replace('50, hext);','50, hext, &mut subjects);')
        rotation='pose.rotation.to_array()'
        label='rotation'
    else:
        m='            let handle = state.insert_rigid_body(body, base, no_coupling);'
        replace(m,m+'''
            let name = match (i, j) {
                (10, 0) => Some("U-bottom"),
                (10, 1) => Some("U-above"),
                (10, 100) => Some("U-middle"),
                (10, 199) => Some("U-top"),
                _ => None,
            };
            if let Some(name) = name { subjects.push((name, handle)); }''')
        rotation='pose.rotation.angle()'
        label='angle'
    marker='        viewer.sync(&mut state, Some(&mut timestamps)).await?;'
    code='''        if viewer.simulating() && [1, 2, 3, 60, 120].contains(&state.steps()) {
            let start = std::time::Instant::now();
            let poses = state.read_rigid_body_poses(viewer.backend()).await;
            let rbd = state.rbd.as_ref().expect("finalized rigid state");
            let pairs = viewer.backend().slow_read_vec::<u32>(rbd.collision_pairs_len_gpu().buffer()).await?;
            let read_ms = start.elapsed().as_secs_f64() * 1_000.0;
            let counts = state.counts();
            assert_eq!(pairs.len(), 1);
            assert_eq!(subjects.len(), 4);
            let rows = subjects.iter().map(|(name, handle)| {
                let slot = state.rigid_body_gpu_index(0, *handle).expect("named body slot");
                let pose = poses[slot as usize];
                format!(r#"{{"name":{name:?},"slot":{slot},"translation":{:?},"ROT_LABEL":{:?}}}"#, pose.translation.to_array(), ROT_EXPR)
            }).collect::<Vec<_>>();
            println!(r#"NEXUS_RIGID_EXPANSION {{"tick":{},"bodies":{},"colliders":{},"broad_pairs_gpu":{},"broad_pairs_cpu_feedback":{},"pair_capacity":{},"read_ms":{read_ms},"pose_payload_bytes":{},"pair_payload_bytes":4,"subjects":[{}]}}"#, state.steps(), counts.rigid_bodies, counts.colliders, pairs[0], counts.collision_pairs, counts.collision_pairs_capacity, poses.len() * std::mem::size_of::<Pose>(), rows.join(","));
        }
'''.replace('ROT_LABEL',label).replace('ROT_EXPR',rotation)
    replace(marker,code+marker)
    p.write_text(s)
