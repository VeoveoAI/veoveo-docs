use std::{
    f32::consts::{FRAC_PI_2, FRAC_PI_4},
    time::{Duration, Instant},
};

use bevy::{
    prelude::*,
    render::{RenderPlugin, settings::RenderCreation},
    time::TimeUpdateStrategy,
    winit::WinitSettings,
};
use bevy_nexus2d::{
    NexusCollider, NexusFixedInput, NexusPhysicsPlugin, NexusPhysicsSettings, NexusPhysicsStatus,
    NexusRigidBody, nexus_wgpu_settings,
};
use serde_json::json;

const FIRST: u64 = 100;
const LAST: u64 = 120;
const RX: f32 = 1.25;
const RY: f32 = -0.75;
const RADIUS: f32 = 0.35;
const THICKNESS: f32 = 0.2;
const HEIGHTS: [f32; 3] = [0.5, 1.5, 2.5];
const X: [f32; 3] = [-3.0, 0.0, 3.0];

#[derive(Resource)]
struct Experiment {
    started: Instant,
    authored: u64,
    selection: [Entity; 4],
    first: Option<[Vec2; 3]>,
}

fn main() -> AppExit {
    let fixed = Time::<Fixed>::from_hz(60.0);
    let frame = fixed.timestep() * 4;
    App::new()
        .add_plugins(
            DefaultPlugins
                .set(WindowPlugin {
                    primary_window: Some(Window {
                        title: "Planar compound contact measurement".into(),
                        resolution: (640, 480).into(),
                        ..default()
                    }),
                    exit_condition: bevy::window::ExitCondition::DontExit,
                    ..default()
                })
                .set(RenderPlugin {
                    render_creation: RenderCreation::Automatic(Box::new(nexus_wgpu_settings())),
                    ..default()
                }),
        )
        .insert_resource(WinitSettings::continuous())
        .insert_resource(fixed)
        .insert_resource(TimeUpdateStrategy::ManualDuration(frame))
        .insert_resource(NexusPhysicsSettings {
            body_capacity: 4,
            collider_capacity: Some(6),
            deterministic: true,
            ..default()
        })
        .add_plugins(NexusPhysicsPlugin)
        .add_systems(Startup, setup)
        .add_systems(FixedUpdate, checkpoint.in_set(NexusFixedInput))
        .add_systems(Update, verify)
        .run()
}

fn setup(mut commands: Commands, status: Res<NexusPhysicsStatus>) {
    let root = commands
        .spawn((
            NexusRigidBody::Fixed,
            Transform::from_xyz(RX, RY, 0.0).with_rotation(Quat::from_rotation_z(FRAC_PI_2)),
        ))
        .with_children(|children| {
            for i in 0..3 {
                let child_angle = [0.0, FRAC_PI_2, -FRAC_PI_4][i];
                let local_angle = [0.0, 0.0, -FRAC_PI_4][i];
                let local_translation =
                    [Vec2::ZERO, Vec2::new(0.25, -0.35), Vec2::new(-0.35, 0.5)][i];
                let half = if i == 0 {
                    Vec2::new(THICKNESS, 0.75)
                } else {
                    Vec2::new(0.75, THICKNESS)
                };
                let world_center = Vec2::new(X[i], HEIGHTS[i]);
                let body_center =
                    Vec2::from_angle(-FRAC_PI_2).rotate(world_center - Vec2::new(RX, RY));
                let child = body_center - Vec2::from_angle(child_angle).rotate(local_translation);
                children.spawn((
                    NexusCollider {
                        local_translation,
                        local_angle,
                        ..NexusCollider::rectangle(half)
                    },
                    Transform::from_translation(child.extend(0.0))
                        .with_rotation(Quat::from_rotation_z(child_angle)),
                ));
            }
        })
        .id();
    let balls: [Entity; 3] = std::array::from_fn(|i| {
        commands
            .spawn((
                NexusRigidBody::Dynamic,
                NexusCollider::ball(RADIUS),
                Transform::from_xyz(X[i], HEIGHTS[i] + THICKNESS + RADIUS + 2.7, 0.0),
            ))
            .id()
    });
    commands.spawn(Camera2d);
    let selection = [root, balls[0], balls[1], balls[2]];
    status
        .observe_at(FIRST, &selection)
        .expect("request initial sample");
    commands.insert_resource(Experiment {
        started: Instant::now(),
        authored: 0,
        selection,
        first: None,
    });
}

fn checkpoint(
    mut ex: ResMut<Experiment>,
    mut clock: ResMut<Time<Virtual>>,
    mut fixed: ResMut<Time<Fixed>>,
) {
    ex.authored += 1;
    if [FIRST, LAST].contains(&ex.authored) {
        clock.pause();
        let extra = fixed.overstep();
        fixed.discard_overstep(extra);
    }
}

fn verify(
    status: Res<NexusPhysicsStatus>,
    mut ex: ResMut<Experiment>,
    mut clock: ResMut<Time<Virtual>>,
    mut exit: MessageWriter<AppExit>,
) {
    let p = status.progress();
    let result = (|| -> Result<(), String> {
        if let Some(error) = &p.error {
            return Err(error.clone());
        }
        if ex.started.elapsed() > Duration::from_secs(90) {
            return Err("deadline".to_owned());
        }
        let Some(o) = &p.latest_observation else {
            return Ok(());
        };
        let wanted = if ex.first.is_some() { LAST } else { FIRST };
        if o.tick != wanted {
            return Ok(());
        }
        if p.submitted_tick != wanted
            || !p.shared_device
            || p.active_bodies != 4
            || p.active_colliders != 6
            || o.first_invalid_tick.is_some()
            || o.poses.len() != 4
            || !o.missing.is_empty()
            || o.readback_bytes != 80
            || o.peak_pairs < 3
        {
            return Err(format!("unexpected counters at {wanted}: {p:?}"));
        }
        let mut positions = [Vec2::ZERO; 3];
        for (i, entity) in ex.selection.iter().enumerate() {
            let point = o
                .poses
                .iter()
                .find(|s| s.entity == *entity)
                .ok_or("missing entity")?;
            if !point.translation.is_finite() || !point.angle.is_finite() {
                return Err(format!("invalid pose {point:?}"));
            }
            if i == 0 {
                if !point.translation.abs_diff_eq(Vec2::new(RX, RY), 0.001)
                    || (point.angle - FRAC_PI_2).sin().abs() > 0.001
                    || (point.angle - FRAC_PI_2).cos() < 0.0
                {
                    return Err(format!("root moved: {point:?}"));
                }
            } else {
                let idx = i - 1;
                let expected = Vec2::new(X[idx], HEIGHTS[idx] + THICKNESS + RADIUS);
                if !point.translation.abs_diff_eq(expected, 0.06) {
                    return Err(format!(
                        "ball {idx} at {wanted}: {:?}, expected {expected:?}",
                        point.translation
                    ));
                }
                positions[idx] = point.translation;
            }
        }
        if let Some(earlier) = ex.first {
            let drift: [f32; 3] = std::array::from_fn(|i| positions[i].distance(earlier[i]));
            if drift.iter().any(|&d| d > 0.025) {
                return Err(format!("drift {drift:?}"));
            }
            println!(
                "NEXUS_PLANAR_SHELVES {}",
                json!({
                    "ticks":[FIRST,LAST],"expected_y":HEIGHTS.map(|y|y+THICKNESS+RADIUS),
                    "positions_100":earlier.map(|p|p.to_array()),"positions_120":positions.map(|p|p.to_array()),
                    "drift":drift,"shared_device":p.shared_device,"body_count":p.active_bodies,
                    "collider_count":p.active_colliders,"peak_pairs":o.peak_pairs,"sample_bytes":o.readback_bytes,
                    "total_mapped_bytes":p.mapped_readback_bytes,
                })
            );
            exit.write(AppExit::Success);
        } else {
            ex.first = Some(positions);
            status.observe_at(LAST, &ex.selection)?;
            clock.unpause();
        }
        Ok(())
    })();
    if let Err(reason) = result {
        eprintln!("NEXUS_PLANAR_SHELVES_ERROR {reason}");
        exit.write(AppExit::error());
    }
}
