use std::time::Instant;

use nexus_viewer2d::NexusViewer;
use nexus2d::prelude::NexusState;
use rapier2d::prelude::{Pose, RigidBodyHandle, SharedShape, Vector};

pub async fn sample_mpm2(viewer: &NexusViewer, state: &NexusState, scenario: &str, tick: u64) {
    let mpm = state.mpm.as_ref().expect("MPM active at sampled tick");
    let start = Instant::now();
    let positions = mpm
        .particles
        .read_positions(viewer.backend())
        .await
        .expect("MPM read_positions failed");
    let readback_ms = start.elapsed().as_secs_f64() * 1000.0;
    let active = state.counts().particles;
    assert_eq!(active, 80_000);
    assert_eq!(positions.len(), active);
    assert!(
        positions.iter().all(|p| p.is_finite()),
        "nonfinite MPM position"
    );
    let mut low = Vector::splat(f32::INFINITY);
    let mut high = Vector::splat(f32::NEG_INFINITY);
    let mut xs = Vec::with_capacity(active);
    for p in &positions {
        low = low.min(*p);
        high = high.max(*p);
        xs.push(p.x);
    }
    let rank = (((active - 1) as f64) * 0.99).round() as usize;
    let p99 = *xs.select_nth_unstable_by(rank, f32::total_cmp).1;
    let bytes = active * size_of::<Vector>();
    eprintln!(
        r#"NEXUS_MATCH {{"scenario":{scenario:?},"tick":{tick},"particles":{active},"logical_readback_bytes":{bytes},"readback_ms":{readback_ms},"position_bounds":[{:?},{:?}],"x_p99":{p99},"p99_rank":{rank}}}"#,
        low.to_array(),
        high.to_array(),
    );
}

fn pose_at<'a>(state: &NexusState, poses: &'a [Pose], handle: RigidBodyHandle) -> (u32, &'a Pose) {
    let slot = state
        .rigid_body_gpu_index(0, handle)
        .expect("authored body must have a GPU slot");
    let pose = poses
        .get(slot as usize)
        .expect("GPU pose slot absent from readback");
    assert!(
        pose.translation.is_finite() && pose.rotation.angle().is_finite(),
        "nonfinite planar pose"
    );
    (slot, pose)
}

pub async fn sample_scene2(
    viewer: &NexusViewer,
    state: &NexusState,
    scenario: &str,
    tick: u64,
    scene: &crate::stress_scenes::Scene,
    shapes: &[(RigidBodyHandle, SharedShape)],
    dynamic_ids: &[usize],
) {
    let start = Instant::now();
    let poses = state.read_rigid_body_poses(viewer.backend()).await;
    let readback_ms = start.elapsed().as_secs_f64() * 1000.0;
    let counts = state.counts();
    assert_eq!(scene.bodies.len(), 4096);
    assert_eq!(counts.rigid_bodies, shapes.len());
    assert_eq!(counts.rigid_bodies, 4096);
    assert_eq!(scene.joints.len(), 8064);
    assert_eq!(counts.impulse_joints, 8064);
    let gpu_joints = state
        .rbd
        .as_ref()
        .expect("finalized lattice")
        .joints()
        .num_active_joints();
    assert_eq!(gpu_joints, 8064);
    let subjects = [
        (63, "left pin"),
        (4095, "right pin"),
        (2079, "center lower"),
        (2080, "center upper"),
    ];
    let samples = subjects.iter().map(|&(id, name)| {
        let (slot, pose) = pose_at(state, &poses, shapes[id].0);
        format!(
            r#"{{"identity":{name:?},"authored_id":{id},"gpu_slot":{slot},"translation":{:?},"angle":{}}}"#,
            pose.translation.to_array(), pose.rotation.angle(),
        )
    }).collect::<Vec<_>>().join(",");
    let weld = scene
        .joints
        .iter()
        .find(|joint| joint.a == 2079 && joint.b == 2080)
        .expect("missing center weld");
    assert_eq!(weld.ra, Vector::new(0.0, 0.5));
    assert_eq!(weld.rb, Vector::new(0.0, -0.5));
    let (_, a) = pose_at(state, &poses, shapes[weld.a].0);
    let (_, b) = pose_at(state, &poses, shapes[weld.b].0);
    let wa = a.translation + a.rotation * weld.ra;
    let wb = b.translation + b.rotation * weld.rb;
    let separation = (wa - wb).length();
    let mut all_weld_errors: Vec<_> = scene
        .joints
        .iter()
        .map(|joint| {
            let (_, a) = pose_at(state, &poses, shapes[joint.a].0);
            let (_, b) = pose_at(state, &poses, shapes[joint.b].0);
            let wa = a.translation + a.rotation * joint.ra;
            let wb = b.translation + b.rotation * joint.rb;
            (wa - wb).length()
        })
        .collect();
    all_weld_errors.sort_unstable_by(f32::total_cmp);
    let p95 = all_weld_errors[(((all_weld_errors.len() - 1) as f64) * 0.95).round() as usize];
    let maximum = all_weld_errors
        .last()
        .copied()
        .expect("lattice weld errors");
    let bytes = poses.len() * size_of::<Pose>();
    eprintln!(
        r#"NEXUS_MATCH {{"scenario":{scenario:?},"tick":{tick},"active_bodies":{},"dynamic_bodies":{},"impulse_joints":{},"gpu_rigid_impulse_joints":{gpu_joints},"logical_readback_bytes":{bytes},"readback_ms":{readback_ms},"center_weld":{{"anchor_first":{:?},"anchor_second":{:?},"separation_m":{separation}}},"all_welds":{{"maximum_m":{maximum},"p95_m":{p95}}},"poses":[{samples}]}}"#,
        counts.rigid_bodies,
        dynamic_ids.len(),
        counts.impulse_joints,
        weld.ra.to_array(),
        weld.rb.to_array(),
    );
}
