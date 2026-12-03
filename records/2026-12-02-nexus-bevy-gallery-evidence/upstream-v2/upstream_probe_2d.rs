use nexus2d::prelude::NexusState;
use nexus_viewer2d::NexusViewer;
use rapier2d::prelude::{Pose, RigidBodyHandle, SharedShape};
use std::time::Instant;

pub async fn sample_mpm2(viewer: &NexusViewer, state: &NexusState, scenario: &str, tick: u64) {
    let Some(mpm)=state.mpm.as_ref() else{return}; let t0=Instant::now();
    let positions=mpm.particles.read_positions(viewer.backend()).await.expect("MPM read_positions failed");
    let counts=state.counts(); assert_eq!(positions.len(), counts.particles, "MPM readback length mismatch");
    assert!(positions.iter().all(|p| p.is_finite()), "MPM readback contains non-finite positions");
    let mut xs=positions.iter().map(|p|p.x).collect::<Vec<_>>(); let mut ys=positions.iter().map(|p|p.y).collect::<Vec<_>>();
    xs.sort_by(f32::total_cmp); ys.sort_by(f32::total_cmp); let q=|v:&[f32],p:f32|v.get(((v.len().saturating_sub(1)) as f32*p).round() as usize).copied().unwrap_or(f32::NAN);
    eprintln!("NEXUS_READBACK scenario={} tick={} particles={} state_particles={} logical_bytes={} bytes_kind=cpu_logical_position_payload x_p50={:.6} x_p95={:.6} x_p99={:.6} x_max={:.6} y_min={:.6} y_p50={:.6} y_p95={:.6} y_max={:.6} readback_ms={:.3}",scenario,tick,positions.len(),counts.particles,positions.len()*std::mem::size_of::<rapier2d::prelude::Vector>(),q(&xs,0.50),q(&xs,0.95),q(&xs,0.99),q(&xs,1.0),q(&ys,0.0),q(&ys,0.5),q(&ys,0.95),q(&ys,1.0),t0.elapsed().as_secs_f64()*1000.0);
}

pub async fn sample_scene2(viewer:&NexusViewer,state:&NexusState,scenario:&str,tick:u64,scene:&crate::stress_scenes::Scene,shapes:&[(RigidBodyHandle,SharedShape)],dynamic_ids:&[usize]) {
    let t0=Instant::now();let poses=state.read_rigid_body_poses(viewer.backend()).await;
    let mut rows=Vec::new();
    for i in dynamic_ids { let gpu=state.rigid_body_gpu_index(0,shapes[*i].0).expect("missing body-to-GPU mapping") as usize; let p=poses.get(gpu).expect("mapped body pose missing"); rows.push((*i,gpu,p)); }
    assert_eq!(shapes.len(), scene.bodies.len(), "all authored bodies must be present in the bounds population");
    let mut xs=Vec::with_capacity(shapes.len()); let mut ys=Vec::with_capacity(shapes.len());
    for (handle,_) in shapes { let gpu=state.rigid_body_gpu_index(0,*handle).expect("authored body has no GPU slot") as usize; let p=poses.get(gpu).expect("mapped authored body pose missing"); xs.push(p.translation.x); ys.push(p.translation.y); }
    xs.sort_by(f32::total_cmp);ys.sort_by(f32::total_cmp);
    let q=|v:&[f32],p:f32|v.get(((v.len().saturating_sub(1)) as f32*p).round() as usize).copied().unwrap_or(f32::NAN);
    let mut anchor_errors=Vec::with_capacity(scene.joints.len());
    for j in &scene.joints { let a=state.rigid_body_gpu_index(0,shapes[j.a].0).expect("missing joint body A GPU mapping") as usize; let b=state.rigid_body_gpu_index(0,shapes[j.b].0).expect("missing joint body B GPU mapping") as usize; let pa=poses.get(a).expect("joint body A pose missing"); let pb=poses.get(b).expect("joint body B pose missing"); let wa=pa.translation + pa.rotation*j.ra;let wb=pb.translation+pb.rotation*j.rb;anchor_errors.push((wa-wb).length()); }
    anchor_errors.sort_by(f32::total_cmp);
    let pins=[63usize,4095usize].iter().filter_map(|id|{let gpu=state.rigid_body_gpu_index(0,shapes[*id].0)? as usize;poses.get(gpu).map(|p|format!("body{}@{}:{:?}",id,gpu,p))}).collect::<Vec<_>>().join(";");
    let aq=|p:f32|anchor_errors.get(((anchor_errors.len().saturating_sub(1)) as f32*p).round() as usize).copied().unwrap_or(f32::NAN);
    let counts=state.counts();
    eprintln!("NEXUS_READBACK scenario={} tick={} total_bodies={} dynamic_bodies={} bounds_body_count={} bounds_includes_static=true authored_fixed_joints={} state_rigid_bodies={} state_impulse_joints={} state_multibodies={} state_multibody_dofs={} pose_slots={} logical_bytes={} bytes_kind=cpu_logical_pose_payload x_min={:.6} x_p05={:.6} x_p50={:.6} x_p95={:.6} x_max={:.6} y_min={:.6} y_p05={:.6} y_p50={:.6} y_p95={:.6} y_max={:.6} anchor_max_m={:.8} anchor_p95_m={:.8} readback_ms={:.3} pins={}",scenario,tick,scene.bodies.len(),rows.len(),shapes.len(),scene.joints.len(),counts.rigid_bodies,counts.impulse_joints,counts.multibodies,counts.multibody_dofs,poses.len(),poses.len()*std::mem::size_of::<Pose>(),q(&xs,0.0),q(&xs,0.05),q(&xs,0.5),q(&xs,0.95),q(&xs,1.0),q(&ys,0.0),q(&ys,0.05),q(&ys,0.5),q(&ys,0.95),q(&ys,1.0),anchor_errors.last().copied().unwrap_or(f32::NAN),aq(0.95),t0.elapsed().as_secs_f64()*1000.0,pins);
}
