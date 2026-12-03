use std::time::{Duration, Instant};

use bevy::{
    app::AppExit,
    prelude::*,
    render::{RenderPlugin, settings::RenderCreation},
    time::TimeUpdateStrategy,
    window::{ExitCondition, WindowCloseRequested},
    winit::WinitSettings,
};
use bevy_nexus2d::{
    NexusCollider, NexusPhysicsPlugin, NexusPhysicsStatus, NexusRigidBody, NexusVisual,
    nexus_wgpu_settings,
};

const OBSERVATION_TICK: u64 = 30;
const INITIAL_Y: f32 = 3.0;

#[derive(Resource)]
struct Probe {
    body: Entity,
    started: Instant,
    request: Result<(), &'static str>,
}

fn main() -> AppExit {
    let fixed = Time::<Fixed>::from_hz(60.0);
    let timestep = fixed.timestep();
    App::new()
        .add_plugins(
            DefaultPlugins
                .set(WindowPlugin {
                    primary_window: Some(Window {
                        title: "Independent Nexus 2D consumer".into(),
                        resolution: (640, 480).into(),
                        ..default()
                    }),
                    exit_condition: ExitCondition::DontExit,
                    close_when_requested: false,
                    ..default()
                })
                .set(RenderPlugin {
                    render_creation: RenderCreation::Automatic(Box::new(nexus_wgpu_settings())),
                    ..default()
                }),
        )
        .add_plugins(NexusPhysicsPlugin)
        .insert_resource(fixed)
        .insert_resource(TimeUpdateStrategy::ManualDuration(timestep))
        .insert_resource(WinitSettings::continuous())
        .add_systems(Startup, spawn_body)
        .add_systems(FixedUpdate, checkpoint)
        .add_systems(Update, verify)
        .run()
}

fn spawn_body(
    mut commands: Commands,
    mut meshes: ResMut<Assets<Mesh>>,
    status: Res<NexusPhysicsStatus>,
) {
    let body = commands
        .spawn((
            NexusRigidBody::Dynamic,
            NexusCollider::rectangle(Vec2::splat(0.5)),
            Transform::from_xyz(0.0, INITIAL_Y, 0.0),
            NexusVisual(Color::srgb(0.2, 0.7, 0.9).to_linear()),
            Mesh2d(meshes.add(Rectangle::new(1.0, 1.0))),
        ))
        .id();
    commands.spawn((
        Camera2d,
        Projection::from(OrthographicProjection {
            scaling_mode: bevy::camera::ScalingMode::FixedVertical {
                viewport_height: 6.0,
            },
            ..OrthographicProjection::default_2d()
        }),
        Transform::from_xyz(0.0, 2.0, 0.0),
    ));
    commands.insert_resource(Probe {
        body,
        started: Instant::now(),
        request: status.observe_at(OBSERVATION_TICK, &[body]),
    });
}

fn checkpoint(mut tick: Local<u64>, mut clock: ResMut<Time<Virtual>>) {
    *tick += 1;
    if *tick == OBSERVATION_TICK {
        clock.pause();
    }
}

fn verify(
    probe: Res<Probe>,
    status: Res<NexusPhysicsStatus>,
    mut close: MessageReader<WindowCloseRequested>,
    mut exit: MessageWriter<AppExit>,
) {
    let progress = status.progress();
    let failure = probe
        .request
        .err()
        .or(progress.error.as_deref())
        .or_else(|| {
            close
                .read()
                .next()
                .map(|_| "window closed before qualifying")
        })
        .or_else(|| {
            (probe.started.elapsed() > Duration::from_secs(45))
                .then_some("timed out waiting for exact GPU observation")
        });
    if let Some(reason) = failure {
        eprintln!("NEXUS_CONSUMER_ERROR 2D: {reason}");
        exit.write(AppExit::error());
        return;
    }
    let Some(sample) = progress
        .latest_observation
        .filter(|sample| sample.tick == OBSERVATION_TICK)
    else {
        return;
    };
    let [pose] = sample.poses.as_slice() else {
        eprintln!("NEXUS_CONSUMER_ERROR 2D: expected exactly one observed pose");
        exit.write(AppExit::error());
        return;
    };
    let valid = progress.shared_device
        && progress.submitted_tick == OBSERVATION_TICK
        && progress.active_bodies == 1
        && pose.entity == probe.body
        && sample.missing.is_empty()
        && sample.readback_bytes > 0
        && sample.first_invalid_tick.is_none()
        && pose.translation.is_finite()
        && pose.translation.x.abs() < 0.001
        && (1.60..1.95).contains(&pose.translation.y)
        && pose.angle.abs() < 0.001;
    if !valid {
        eprintln!(
            "NEXUS_CONSUMER_ERROR 2D: invalid tick {} pose {:?}, shared_device={}, submitted={}, active={}, bytes={}, invalid_tick={:?}",
            sample.tick,
            pose,
            progress.shared_device,
            progress.submitted_tick,
            progress.active_bodies,
            sample.readback_bytes,
            sample.first_invalid_tick,
        );
        exit.write(AppExit::error());
        return;
    }
    println!(
        r#"NEXUS_CONSUMER_REPORT {{"dimension":2,"shared_device":true,"tick":{},"active_bodies":{},"entity_bits":{},"readback_bytes":{},"initial_y":{},"translation":{:?}}}"#,
        sample.tick,
        progress.active_bodies,
        pose.entity.to_bits(),
        sample.readback_bytes,
        INITIAL_Y,
        pose.translation.to_array(),
    );
    exit.write(AppExit::Success);
}
