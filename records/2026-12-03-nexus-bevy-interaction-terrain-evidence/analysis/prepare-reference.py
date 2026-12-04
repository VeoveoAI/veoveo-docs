"""Add read-only terrain and manifold observations around the original scene."""
from pathlib import Path
from shutil import copyfile
s=Path(__file__).resolve().parent
root=s/'upstream-observe'
copyfile('/tmp/nexus-bevy-baselines-2026-12-02/upstream-match-bundle-c94/Cargo.lock',root/'Cargo.lock')
for d,scene in [(3,'trimesh'),(2,'polyline')]:
    f=root/f'crates/examples{d}d/rbd_{scene}{d}.rs';t=f.read_text()
    def add(a,b):
        global t
        assert t.count(a)==1,(f,a)
        t=t.replace(a,b)
    add('use khal::backend::GpuTimestamps;',f'use khal::backend::{{Backend, GpuTimestamps}};\nuse nexus{d}d::rbd::queries::GpuIndexedContact;')
    m='    let no_coupling = RbdCoupling::None;';add(m,m+'\n    let mut subjects = Vec::new();')
    if d==3:
        m='                viewer.insert_shape(handle, &shape, Pose::IDENTITY);'
        add(m,m+'''
                if let Some(name) = match (j,i,k) {
                    (0,0,0)=>Some("terrain-cylinder"), (1,0,0)=>Some("terrain-box"),
                    (4,0,0)=>Some("terrain-ball"), (5,1,1)=>Some("terrain-hull"), _=>None,
                } {subjects.push((name,handle));}''')
        m='    let (vertices, indices) = heightfield.to_trimesh();'
        add(m,m+'''
    println!(r#"NEXUS_TERRAIN_GEOMETRY {{"vertices":{:?},"indices":{:?}}}"#,vertices.iter().map(|p|p.to_array()).collect::<Vec<_>>(),indices);''')
        rotation='pose.rotation.to_array()'
    else:
        m='            viewer.insert_shape(handle, &shape, Pose::IDENTITY);'
        add(m,m+'''
            if let Some(name) = match (i,j) {
                (50,0)=>Some("terrain-box"), (51,1)=>Some("terrain-capsule"),
                (49,2)=>Some("terrain-hull"), (52,3)=>Some("terrain-ball"), _=>None,
            } {subjects.push((name,handle));}''')
        m='    let collider = ColliderBuilder::polyline(points, None).build();'
        add(m,'''    println!(r#"NEXUS_TERRAIN_GEOMETRY {{"vertices":{:?},"indices":{:?}}}"#,points.iter().map(|p|p.to_array()).collect::<Vec<_>>(),(0..points.len()-1).map(|i|[i,i+1]).collect::<Vec<_>>());
'''+m)
        rotation='pose.rotation.angle()'
    # The unindented insertion belongs only to the one terrain rigid body.
    m='\n    viewer.insert_shape(handle, &shape, Pose::IDENTITY);';add(m,m+'\n    let terrain_handle=handle;')
    m='        viewer.sync(&mut state, Some(&mut timestamps)).await?;'
    add(m,'''        if viewer.simulating() && [1,2,3,15,30,60,120,240,300,600].contains(&state.steps()) {
            let start=std::time::Instant::now();
            let poses=state.read_rigid_body_poses(viewer.backend()).await;
            let rbd=state.rbd.as_ref().expect("finalized state");
            let pairs=viewer.backend().slow_read_vec::<u32>(rbd.collision_pairs_len_gpu().buffer()).await?;
            let manifolds=viewer.backend().slow_read_vec::<GpuIndexedContact>(rbd.contacts().buffer()).await?;
            let counts=state.counts();
            let ground=state.rigid_body_gpu_index(0,terrain_handle).expect("ground slot");
            let mut active_manifolds=0usize;
            let mut contact_bodies=std::collections::BTreeSet::new();
            for m in &manifolds {
                if m.contact.len==0 {continue;}
                active_manifolds+=1;
                if m.bodies.x==ground {contact_bodies.insert(m.bodies.y);}
                if m.bodies.y==ground {contact_bodies.insert(m.bodies.x);}
            }
            let rows=subjects.iter().map(|(name,handle)| {
                let slot=state.rigid_body_gpu_index(0,*handle).expect("subject slot");
                let pose=poses[slot as usize];
                format!(r#"{{"name":{name:?},"slot":{slot},"translation":{:?},"rotation":{:?},"ground_contact":{}}}"#,pose.translation.to_array(),ROTATION,contact_bodies.contains(&slot))
            }).collect::<Vec<_>>();
            let gp=poses[ground as usize]; let read_ms=start.elapsed().as_secs_f64()*1e3;
            println!(r#"NEXUS_TERRAIN_OBSERVATION {{"tick":{},"bodies":{},"colliders":{},"ground_slot":{ground},"ground_position":{:?},"pairs":{},"pair_capacity":{},"active_manifolds":{active_manifolds},"ground_contact_bodies":{},"pose_bytes":{},"manifold_bytes":{},"gpu_read_ms":{read_ms},"subjects":[{}]}}"#,state.steps(),counts.rigid_bodies,counts.colliders,gp.translation.to_array(),pairs[0],counts.collision_pairs_capacity,contact_bodies.len(),std::mem::size_of_val(poses.as_slice()),std::mem::size_of_val(manifolds.as_slice()),rows.join(","));
        }
'''.replace('ROTATION',rotation)+m)
    f.write_text(t)
