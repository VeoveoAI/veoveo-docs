use nexus3d::prelude::NexusState;
use nexus_viewer3d::NexusViewer;
use std::time::Instant;

pub async fn sample_joint3(viewer: &NexusViewer, state: &NexusState, tick: u64, parent_handle: rapier3d::prelude::RigidBodyHandle, child_handle: rapier3d::prelude::RigidBodyHandle, limited_base_handle: rapier3d::prelude::RigidBodyHandle, limited_link_handle: rapier3d::prelude::RigidBodyHandle) {
    let parent_slot = state.rigid_body_gpu_index(0, parent_handle).expect("actuated joint parent has no GPU slot") as usize;
    let child_slot = state.rigid_body_gpu_index(0, child_handle).expect("actuated joint child has no GPU slot") as usize;
    let poses = state.read_rigid_body_poses(viewer.backend()).await;
    let parent = poses.get(parent_slot).expect("actuated parent pose missing");
    let child = poses.get(child_slot).expect("actuated child pose missing");
    let axis = (parent.rotation * rapier3d::prelude::Vector::new(1.0, 1.0, 0.0).normalize()).normalize();
    let anchor_a = parent.translation + parent.rotation * rapier3d::prelude::Vector::new(0.0, 0.0, 2.0);
    let anchor_b = child.translation;
    let delta = anchor_b - anchor_a;
    let axial = delta.dot(axis);
    let perpendicular = (delta - axis * axial).length();
    let limited_base_slot=state.rigid_body_gpu_index(0,limited_base_handle).expect("limited spherical base has no GPU slot") as usize;
    let limited_link_slot=state.rigid_body_gpu_index(0,limited_link_handle).expect("limited spherical link has no GPU slot") as usize;
    let limited_base=poses.get(limited_base_slot).expect("limited spherical base pose missing");
    let limited_link=poses.get(limited_link_slot).expect("limited spherical link pose missing");
    let spherical_anchor_a=limited_base.translation;
    let spherical_anchor_b=limited_link.translation+limited_link.rotation*rapier3d::prelude::Vector::new(0.0,0.0,-3.0);
    let spherical_anchor_error=(spherical_anchor_b-spherical_anchor_a).length();
    eprintln!("NEXUS_JOINT scenario=joints-multibody tick={} parent_handle={:?} parent_gpu_slot={} child_handle={:?} child_gpu_slot={} actuated_prismatic=true motor_velocity_m_s=2 limits_m=[-2,5] maximum_force=100 axial_displacement_m={:.6} anchor_perpendicular_error_m={:.8} axis_world={:?} parent_pose={:?} child_pose={:?} limited_spherical_base_handle={:?} base_gpu_slot={} limited_spherical_link_handle={:?} link_gpu_slot={} anchor_error_m={:.8} link_pose={:?}", tick, parent_handle, parent_slot, child_handle, child_slot, axial, perpendicular, axis, parent, child, limited_base_handle, limited_base_slot, limited_link_handle, limited_link_slot, spherical_anchor_error, limited_link);
}

pub async fn sample_rbd3(viewer: &NexusViewer, state: &NexusState, scenario: &str, tick: u64, active_bodies: usize, ids: &[usize]) {
    let t0 = Instant::now();
    let poses = state.read_rigid_body_poses(viewer.backend()).await;
    let counts = state.counts();
    let samples = ids.iter().filter_map(|i| poses.get(*i).map(|p| format!("{}:{:?}", i, p))).collect::<Vec<_>>().join(";");
    eprintln!("NEXUS_READBACK scenario={} tick={} active_bodies={} state_rigid_bodies={} state_impulse_joints={} state_multibodies={} state_multibody_dofs={} pose_slots={} logical_bytes={} bytes_kind=cpu_logical_pose_payload readback_ms={:.3} sample_pose={}", scenario, tick, active_bodies, counts.rigid_bodies, counts.impulse_joints, counts.multibodies, counts.multibody_dofs, poses.len(), poses.len()*std::mem::size_of::<rapier3d::prelude::Pose>(), t0.elapsed().as_secs_f64()*1000.0, samples);
}

pub async fn sample_mpm3(viewer: &NexusViewer, state: &NexusState, scenario: &str, tick: u64, active_particles: usize) {
    let Some(mpm) = state.mpm.as_ref() else { return };
    let t0 = Instant::now();
    let positions = mpm.particles.read_positions(viewer.backend()).await.expect("MPM read_positions failed");
    assert_eq!(positions.len(), active_particles, "MPM readback length mismatch");
    assert!(positions.iter().all(|p| p.is_finite()), "MPM readback contains non-finite positions");
    let mut xs = positions.iter().map(|p| p.x).collect::<Vec<_>>();
    let mut ys = positions.iter().map(|p| p.y).collect::<Vec<_>>();
    let mut zs = positions.iter().map(|p| p.z).collect::<Vec<_>>();
    xs.sort_by(f32::total_cmp); ys.sort_by(f32::total_cmp); zs.sort_by(f32::total_cmp);
    let q = |v: &[f32], p: f32| v.get(((v.len().saturating_sub(1)) as f32 * p).round() as usize).copied().unwrap_or(f32::NAN);
    eprintln!("NEXUS_READBACK scenario={} tick={} active_particles={} returned_positions={} logical_bytes={} bytes_kind=cpu_logical_position_payload x_p50={:.6} x_p95={:.6} x_max={:.6} y_min={:.6} y_p50={:.6} y_max={:.6} z_min={:.6} z_p50={:.6} z_max={:.6} readback_ms={:.3}", scenario,tick,active_particles,positions.len(),positions.len()*std::mem::size_of::<rapier3d::prelude::Vector>(),q(&xs,0.50),q(&xs,0.95),q(&xs,1.0),q(&ys,0.0),q(&ys,0.50),q(&ys,1.0),q(&zs,0.0),q(&zs,0.50),q(&zs,1.0),t0.elapsed().as_secs_f64()*1000.0);
}

pub async fn sample_scene3(viewer: &NexusViewer, state: &NexusState, scenario: &str, tick: u64, body_count: usize, joints: usize, ids: &[usize], shapes: &[crate::stress_scenes::RenderShape]) {
    let t0=Instant::now(); let poses=state.read_rigid_body_poses(viewer.backend()).await;
    let mut rows=Vec::new();
    for i in ids { let s=shapes.get(*i).expect("selected scene body missing"); let gpu=state.rigid_body_gpu_index(0,s.handle).expect("scene body has no GPU slot") as usize; let p=poses.get(gpu).expect("mapped scene body pose missing"); rows.push((*i,gpu,p)); }
    assert_eq!(shapes.len(), body_count, "all authored bodies must be present in the bounds population");
    let mut xyz=[Vec::new(),Vec::new(),Vec::new()];
    for shape in shapes {
        let gpu=state.rigid_body_gpu_index(0,shape.handle).expect("authored body has no GPU slot") as usize;
        let p=poses.get(gpu).expect("mapped authored body pose missing");
        let v=p.translation;
        xyz[0].push(v.x); xyz[1].push(v.y); xyz[2].push(v.z);
    }
    for v in &mut xyz { v.sort_by(f32::total_cmp); }
    let q=|v:&[f32],p:f32| v.get(((v.len().saturating_sub(1)) as f32*p).round() as usize).copied().unwrap_or(f32::NAN);
    let sample_ids: Vec<usize> = if scenario == "Box pile (4k)" { vec![211,1411,2611,3811] } else { ids.iter().take(12).copied().collect() };
    let samples=sample_ids.iter().filter_map(|i| rows.iter().find(|(body,_,_)|body==i).map(|(_,g,p)|format!("{}@{}:{:?}",i,g,p))).collect::<Vec<_>>().join(";");
    let counts=state.counts();
    eprintln!("NEXUS_READBACK scenario={} tick={} total_bodies={} dynamic_bodies={} bounds_body_count={} bounds_includes_static=true authored_joints={} state_rigid_bodies={} state_impulse_joints={} state_multibodies={} state_multibody_dofs={} pose_slots={} logical_bytes={} bytes_kind=cpu_logical_pose_payload x_min={:.6} x_p05={:.6} x_p50={:.6} x_p95={:.6} x_max={:.6} y_min={:.6} y_p05={:.6} y_p50={:.6} y_p95={:.6} y_max={:.6} z_min={:.6} z_p05={:.6} z_p50={:.6} z_p95={:.6} z_max={:.6} readback_ms={:.3} samples={}",scenario,tick,body_count,ids.len(),shapes.len(),joints,counts.rigid_bodies,counts.impulse_joints,counts.multibodies,counts.multibody_dofs,poses.len(),poses.len()*std::mem::size_of::<rapier3d::prelude::Pose>(),q(&xyz[0],0.0),q(&xyz[0],0.05),q(&xyz[0],0.5),q(&xyz[0],0.95),q(&xyz[0],1.0),q(&xyz[1],0.0),q(&xyz[1],0.05),q(&xyz[1],0.5),q(&xyz[1],0.95),q(&xyz[1],1.0),q(&xyz[2],0.0),q(&xyz[2],0.05),q(&xyz[2],0.5),q(&xyz[2],0.95),q(&xyz[2],1.0),t0.elapsed().as_secs_f64()*1000.0,samples);
}
