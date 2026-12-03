use std::time::Instant;

use nexus_viewer3d::NexusViewer;
use nexus3d::prelude::NexusState;
use rapier3d::prelude::{Pose, RigidBodyHandle, Vector};

fn pose_at<'a>(state: &NexusState, poses: &'a [Pose], handle: RigidBodyHandle) -> (u32, &'a Pose) {
    let slot = state
        .rigid_body_gpu_index(0, handle)
        .expect("authored body must have a GPU slot");
    let pose = poses
        .get(slot as usize)
        .expect("GPU slot absent from readback");
    assert!(
        pose.translation.is_finite() && pose.rotation.is_finite(),
        "nonfinite body pose"
    );
    (slot, pose)
}

fn pose_json(identity: &str, slot: u32, pose: &Pose) -> String {
    format!(
        r#"{{"identity":{identity:?},"gpu_slot":{slot},"translation":{:?},"rotation":{:?}}}"#,
        pose.translation.to_array(),
        pose.rotation.to_array(),
    )
}

pub async fn sample_dynamic(
    viewer: &NexusViewer,
    state: &NexusState,
    tick: u64,
    active: usize,
    first_emitted: &[RigidBodyHandle],
) {
    assert_eq!(first_emitted.len(), 4);
    let start = Instant::now();
    let poses = state.read_rigid_body_poses(viewer.backend()).await;
    let readback_ms = start.elapsed().as_secs_f64() * 1000.0;
    assert_eq!(state.counts().rigid_bodies, active);
    let samples = first_emitted
        .iter()
        .enumerate()
        .map(|(i, &handle)| {
            let (slot, pose) = pose_at(state, &poses, handle);
            pose_json(&format!("emitted-{i}"), slot, pose)
        })
        .collect::<Vec<_>>()
        .join(",");
    let bytes = poses.len() * size_of::<Pose>();
    eprintln!(
        r#"NEXUS_MATCH {{"scenario":"dynamic-insertion","tick":{tick},"active_bodies":{active},"pose_slots":{},"logical_readback_bytes":{bytes},"readback_ms":{readback_ms},"poses":[{samples}]}}"#,
        poses.len(),
    );
}

pub async fn sample_joint3(
    viewer: &NexusViewer,
    state: &NexusState,
    tick: u64,
    slider_base: RigidBodyHandle,
    slider_link: RigidBodyHandle,
    spherical_base: RigidBodyHandle,
    spherical_link: RigidBodyHandle,
) {
    let start = Instant::now();
    let poses = state.read_rigid_body_poses(viewer.backend()).await;
    let readback_ms = start.elapsed().as_secs_f64() * 1000.0;
    let (base_slot, base) = pose_at(state, &poses, slider_base);
    let (link_slot, link) = pose_at(state, &poses, slider_link);
    let (spherical_base_slot, base2) = pose_at(state, &poses, spherical_base);
    let (spherical_link_slot, link2) = pose_at(state, &poses, spherical_link);
    let axis = base.rotation * Vector::new(1.0, 1.0, 0.0).normalize();
    let a = base.translation + base.rotation * Vector::new(0.0, 0.0, 2.0);
    let delta = link.translation - a;
    let axial = delta.dot(axis);
    let perpendicular = (delta - axis * axial).length();
    let spherical_delta =
        link2.translation + link2.rotation * Vector::new(0.0, 0.0, -3.0) - base2.translation;
    let spherical_frame_error = base2.rotation.inverse() * spherical_delta;
    let relative = base2.rotation.inverse() * link2.rotation;
    let counts = state.counts();
    let body_samples = [
        pose_json("actuated prismatic base", base_slot, base),
        pose_json("actuated prismatic first link", link_slot, link),
        pose_json("limited spherical base", spherical_base_slot, base2),
        pose_json("limited spherical first link", spherical_link_slot, link2),
    ]
    .join(",");
    let bytes = poses.len() * size_of::<Pose>();
    eprintln!(
        r#"NEXUS_MATCH {{"scenario":"joints-multibody","tick":{tick},"active_bodies":{},"impulse_joints":{},"multibodies":{},"multibody_dofs":{},"logical_readback_bytes":{bytes},"readback_ms":{readback_ms},"slider":{{"axial_m":{axial},"perpendicular_m":{perpendicular},"axis_world":{:?}}},"spherical":{{"anchor_error_m":{},"anchor_delta_local":{:?},"relative_rotation":{:?}}},"poses":[{body_samples}]}}"#,
        counts.rigid_bodies,
        counts.impulse_joints,
        counts.multibodies,
        counts.multibody_dofs,
        axis.to_array(),
        spherical_delta.length(),
        spherical_frame_error.to_array(),
        relative.to_array(),
    );
}

pub async fn sample_mpm3(
    viewer: &NexusViewer,
    state: &NexusState,
    scenario: &str,
    tick: u64,
    active: usize,
) {
    let mpm = state.mpm.as_ref().expect("MPM active at sampled tick");
    let start = Instant::now();
    let positions = mpm
        .particles
        .read_positions(viewer.backend())
        .await
        .expect("MPM read_positions failed");
    let readback_ms = start.elapsed().as_secs_f64() * 1000.0;
    assert_eq!(positions.len(), active);
    assert_eq!(state.counts().particles, active);
    assert!(
        positions.iter().all(|position| position.is_finite()),
        "nonfinite MPM position"
    );
    let last = positions
        .len()
        .checked_sub(1)
        .expect("empty particle sample");
    let bytes = positions.len() * size_of::<Vector>();
    eprintln!(
        r#"NEXUS_MATCH {{"scenario":{scenario:?},"tick":{tick},"particles":{active},"logical_readback_bytes":{bytes},"readback_ms":{readback_ms},"particle_positions":[{{"slot":0,"translation":{:?}}},{{"slot":{last},"translation":{:?}}}]}}"#,
        positions[0].to_array(),
        positions[last].to_array(),
    );
}

pub async fn sample_scene3(
    viewer: &NexusViewer,
    state: &NexusState,
    scenario: &str,
    tick: u64,
    body_count: usize,
    joints: usize,
    dynamic_ids: &[usize],
    shapes: &[crate::stress_scenes::RenderShape],
) {
    let start = Instant::now();
    let poses = state.read_rigid_body_poses(viewer.backend()).await;
    let readback_ms = start.elapsed().as_secs_f64() * 1000.0;
    assert_eq!(shapes.len(), body_count);
    let counts = state.counts();
    assert_eq!(counts.rigid_bodies, body_count);
    assert_eq!(counts.impulse_joints, joints);
    let mut low = Vector::splat(f32::INFINITY);
    let mut high = Vector::splat(f32::NEG_INFINITY);
    for shape in shapes {
        let (_, pose) = pose_at(state, &poses, shape.handle);
        low = low.min(pose.translation);
        high = high.max(pose.translation);
    }
    let samples = [211, 1411, 2611, 3811]
        .into_iter()
        .map(|id| {
            assert!(dynamic_ids.contains(&id));
            let (slot, pose) = pose_at(state, &poses, shapes[id].handle);
            pose_json(&id.to_string(), slot, pose)
        })
        .collect::<Vec<_>>()
        .join(",");
    let bytes = poses.len() * size_of::<Pose>();
    eprintln!(
        r#"NEXUS_MATCH {{"scenario":{scenario:?},"tick":{tick},"active_bodies":{body_count},"dynamic_bodies":{},"impulse_joints":{joints},"logical_readback_bytes":{bytes},"readback_ms":{readback_ms},"body_origin_bounds":[{:?},{:?}],"poses":[{samples}]}}"#,
        dynamic_ids.len(),
        low.to_array(),
        high.to_array(),
    );
}
