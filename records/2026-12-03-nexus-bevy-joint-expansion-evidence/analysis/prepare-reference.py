"""Instrument pinned upstream at the existing post-step boundary for the two joint scenes."""
from pathlib import Path
from shutil import copyfile
s=Path(__file__).resolve().parent
root=s/'upstream-observe'
copyfile('/tmp/nexus-bevy-baselines-2026-12-02/upstream-match-bundle-c94/Cargo.lock',root/'Cargo.lock')
base=root/'crates/examples3d'
for scene,filename in [('pendulum','rbd_multibody_pendulum3.rs'),('prismatic','rbd_joint_prismatic3.rs')]:
    p=base/filename
    t=p.read_text()
    def add(old,new):
        global t
        assert t.count(old)==1,(filename,old)
        t=t.replace(old,new)
    add('use khal::backend::GpuTimestamps;', 'use khal::backend::{Backend, GpuTimestamps};')
    add('    let no_coupling = RbdCoupling::None;', '    let no_coupling = RbdCoupling::None;\n    let mut subjects: Vec<(String, RigidBodyHandle)> = Vec::new();')
    if scene=='pendulum':
        x='    viewer.insert_shape(parent_handle, &root_shape, Pose::IDENTITY);';add(x,x+'\n    subjects.push(("pendulum-root".into(), parent_handle));')
        x='        viewer.insert_shape(handle, &shape, Pose::IDENTITY);';add(x,x+'''\n        let name = if i == num_links - 1 { "pendulum-tip".to_owned() } else { format!("pendulum-link-{}", i + 1) };
        subjects.push((name, handle));''')
    else:
        x='                viewer.insert_shape(curr_parent, &shape, Pose::IDENTITY);';add(x,x+'''\n                let chain = match (m,l,j) { (0,0,0) => Some("prismatic"), (19,19,29) => Some("prismatic-far"), _ => None };
                if let Some(chain) = chain {subjects.push((format!("{chain}-anchor"), curr_parent));}''')
        x='                    viewer.insert_shape(curr_child, &shape, Pose::IDENTITY);';add(x,x+'''\n                    if let Some(chain) = chain {subjects.push((format!("{chain}-link-{}", i + 1), curr_child));}''')
    mark='        viewer.sync(&mut state, Some(&mut timestamps)).await?;'
    add(mark,'''        if viewer.simulating() && [1,2,3,15,30,60,120,240,300,600].contains(&state.steps()) {
            let start = std::time::Instant::now();
            let poses = state.read_rigid_body_poses(viewer.backend()).await;
            let rbd = state.rbd.as_ref().expect("finalized rigid state");
            let pairs = viewer.backend().slow_read_vec::<u32>(rbd.collision_pairs_len_gpu().buffer()).await?;
            assert_eq!(pairs.len(),1);
            let read_ms = start.elapsed().as_secs_f64()*1000.0;
            let counts = state.counts();
            let mb_links: usize = state.rbd_world(0).multibody_joints.multibodies().map(|mb| mb.links().count().saturating_sub(1)).sum();
            let rows = subjects.iter().map(|(name,handle)| {
                let slot = state.rigid_body_gpu_index(0,*handle).expect("authored handle");
                let pose=poses[slot as usize];
                format!(r#"{{"name":{name:?},"slot":{slot},"translation":{:?},"rotation":{:?}}}"#,pose.translation.to_array(),pose.rotation.to_array())
            }).collect::<Vec<_>>();
            println!(r#"NEXUS_JOINT_EXPANSION {{"tick":{},"bodies":{},"colliders":{},"impulse_joints":{},"gpu_impulse_joints":{},"multibodies":{},"multibody_joints":{mb_links},"multibody_dofs":{},"gpu_multibody_dof_slots":{},"broad_pairs_gpu":{},"pair_capacity":{},"read_ms":{read_ms},"pose_payload_bytes":{},"pair_payload_bytes":4,"subjects":[{}]}}"#,state.steps(),counts.rigid_bodies,counts.colliders,counts.impulse_joints,rbd.joints().num_active_joints(),counts.multibodies,counts.multibody_dofs,rbd.multibodies().dofs_per_batch(),pairs[0],counts.collision_pairs_capacity,poses.len()*std::mem::size_of::<Pose>(),rows.join(","));
        }
'''+mark)
    p.write_text(t)
