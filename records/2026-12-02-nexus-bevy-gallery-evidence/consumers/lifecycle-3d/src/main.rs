use std::time::{Duration, Instant};

use bevy::{
    app::AppExit,
    diagnostic::FrameCount,
    prelude::*,
    render::{RenderPlugin, settings::RenderCreation},
    time::TimeUpdateStrategy,
    window::{ExitCondition, WindowCloseRequested},
    winit::WinitSettings,
};
use bevy_nexus3d::{
    NexusCollider, NexusFixedInput, NexusPhysicsObservation, NexusPhysicsPlugin,
    NexusPhysicsSettings, NexusPhysicsStatus, NexusRigidBody, NexusVisual, nexus_wgpu_settings,
};

const FIXED_HZ: f32 = 60.0;
const FIXED_UPDATES_PER_FRAME: u32 = 4;
const BEFORE_TICK: u64 = 4;
const REMOVE_TICK: u64 = 6;
const INSERT_TICK: u64 = 7;
const AFTER_TICK: u64 = 24;
const BODY_CAPACITY: u32 = 64;
const ORIGINAL: [Vec3; 3] = [
    Vec3::new(-3.0, 4.5, 0.0),
    Vec3::new(0.0, 4.5, 0.0),
    Vec3::new(3.0, 6.0, 0.0),
];
const REPLACEMENT: Vec3 = Vec3::new(0.0, 7.5, 0.0);
// The pinned adapter copies seven u32 health fields plus one 32-byte pose
// per live selection. The missing entity does not get a pose allocation.
const HEALTH_BYTES: u64 = 28;
const SAMPLE_BYTES: u64 = HEALTH_BYTES + 3 * 32;

#[derive(Clone, Copy)]
struct Edit {
    tick: u64,
    frame: u32,
    submitted_before: u64,
}

#[derive(Resource)]
struct Probe {
    started: Instant,
    entities: [Entity; 3],
    mesh: Handle<Mesh>,
    replacement_material: Handle<StandardMaterial>,
    authored_tick: u64,
    before: Option<NexusPhysicsObservation>,
    removal: Option<Edit>,
    insertion: Option<Edit>,
    replacement: Option<Entity>,
    edit_frame_ticks: Vec<(u64, u32)>,
    error: Option<&'static str>,
}

fn main() -> AppExit {
    let fixed = Time::<Fixed>::from_hz(f64::from(FIXED_HZ));
    let update = fixed.timestep() * FIXED_UPDATES_PER_FRAME;
    App::new()
        .add_plugins(
            DefaultPlugins
                .set(WindowPlugin {
                    primary_window: Some(Window {
                        title: "Independent Nexus lifecycle probe".into(),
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
        .insert_resource(NexusPhysicsSettings {
            body_capacity: BODY_CAPACITY,
            ..default()
        })
        .insert_resource(fixed)
        .insert_resource(TimeUpdateStrategy::ManualDuration(update))
        .insert_resource(WinitSettings::continuous())
        .add_systems(Startup, setup)
        .add_systems(FixedUpdate, author.in_set(NexusFixedInput))
        .add_systems(Update, verify)
        .run()
}

fn sphere(
    commands: &mut Commands,
    position: Vec3,
    mesh: Handle<Mesh>,
    material: Handle<StandardMaterial>,
) -> Entity {
    commands
        .spawn((
            NexusRigidBody::Dynamic,
            NexusCollider::ball(0.5),
            Transform::from_translation(position),
            NexusVisual::default(),
            Mesh3d(mesh),
            MeshMaterial3d(material),
        ))
        .id()
}

fn setup(
    mut commands: Commands,
    mut meshes: ResMut<Assets<Mesh>>,
    mut materials: ResMut<Assets<StandardMaterial>>,
    status: Res<NexusPhysicsStatus>,
) {
    let mesh = meshes.add(Sphere::new(0.5));
    let material = materials.add(Color::srgb(0.2, 0.7, 0.9));
    // Enqueue left, middle, right in that order, so removing the middle
    // physical slot must move the right survivor from the end of the array.
    let entities =
        ORIGINAL.map(|position| sphere(&mut commands, position, mesh.clone(), material.clone()));
    commands.spawn((
        Camera3d::default(),
        Transform::from_xyz(0.0, 5.0, 12.0).looking_at(Vec3::new(0.0, 5.0, 0.0), Vec3::Y),
    ));
    commands.spawn((
        DirectionalLight::default(),
        Transform::from_xyz(2.0, 7.0, 6.0).looking_at(Vec3::new(0.0, 4.0, 0.0), Vec3::Y),
    ));
    commands.insert_resource(Probe {
        started: Instant::now(),
        entities,
        mesh,
        replacement_material: materials.add(Color::srgb(0.9, 0.45, 0.2)),
        authored_tick: 0,
        before: None,
        removal: None,
        insertion: None,
        replacement: None,
        edit_frame_ticks: Vec::new(),
        error: status.observe_at(BEFORE_TICK, &entities).err(),
    });
}

fn author(
    mut commands: Commands,
    mut probe: ResMut<Probe>,
    mut clock: ResMut<Time<Virtual>>,
    mut fixed: ResMut<Time<Fixed>>,
    frame: Res<FrameCount>,
    status: Res<NexusPhysicsStatus>,
) {
    probe.authored_tick += 1;
    let tick = probe.authored_tick;
    if (5..=8).contains(&tick) {
        probe.edit_frame_ticks.push((tick, frame.0));
    }
    let [left, retired, right] = probe.entities;
    match tick {
        BEFORE_TICK | AFTER_TICK => {
            clock.pause();
            let overstep = fixed.overstep();
            fixed.discard_overstep(overstep);
        }
        REMOVE_TICK => {
            commands.entity(retired).despawn();
            probe.removal = Some(Edit {
                tick,
                frame: frame.0,
                submitted_before: status.progress().submitted_tick,
            });
        }
        INSERT_TICK => {
            let replacement = sphere(
                &mut commands,
                REPLACEMENT,
                probe.mesh.clone(),
                probe.replacement_material.clone(),
            );
            probe.replacement = Some(replacement);
            probe.insertion = Some(Edit {
                tick,
                frame: frame.0,
                submitted_before: status.progress().submitted_tick,
            });
            probe.error = status
                .observe_at(AFTER_TICK, &[left, retired, right, replacement])
                .err();
        }
        _ => {}
    }
}

fn check_sample(
    sample: &NexusPhysicsObservation,
    tick: u64,
    expected: [(Entity, Vec3, u64); 3],
    missing: &[Entity],
) -> Result<[Vec3; 3], String> {
    if sample.tick != tick
        || sample.poses.len() != expected.len()
        || sample.missing.as_slice() != missing
        || !sample.discarded.is_empty()
        || sample.first_invalid_tick.is_some()
        || sample.invalid_reason.is_some()
        || sample.readback_bytes != SAMPLE_BYTES
    {
        return Err(format!("invalid sample at tick {tick}: {sample:?}"));
    }

    let mut translations = [Vec3::ZERO; 3];
    for ((entity, initial, age), output) in expected.into_iter().zip(&mut translations) {
        let pose = sample
            .poses
            .iter()
            .find(|pose| pose.entity == entity)
            .ok_or_else(|| format!("missing requested live entity {entity:?} at tick {tick}"))?;
        let seconds = age as f32 / FIXED_HZ;
        let predicted_y = initial.y - 0.5 * 9.81 * seconds * seconds;
        let position = pose.translation;
        if !position.is_finite()
            || !pose.rotation.is_finite()
            || position.y >= initial.y
            || (position.y - predicted_y).abs() > 0.025
            || (position.x - initial.x).abs() > 0.001
            || (position.z - initial.z).abs() > 0.001
        {
            return Err(format!(
                "incorrect continued trajectory {position:?} for {entity:?} at tick {tick}, expected y={predicted_y}"
            ));
        }
        *output = position;
    }
    Ok(translations)
}

fn verify(
    status: Res<NexusPhysicsStatus>,
    mut probe: ResMut<Probe>,
    mut clock: ResMut<Time<Virtual>>,
    mut close: MessageReader<WindowCloseRequested>,
    mut exit: MessageWriter<AppExit>,
) {
    let progress = status.progress();
    let failure = probe
        .error
        .or(progress.error.as_deref())
        .or_else(|| {
            close
                .read()
                .next()
                .map(|_| "window closed before qualifying")
        })
        .or_else(|| {
            (probe.started.elapsed() > Duration::from_secs(45))
                .then_some("exact observation timed out")
        });
    if let Some(reason) = failure {
        eprintln!("NEXUS_LIFECYCLE_ERROR {reason}");
        exit.write(AppExit::error());
        return;
    }
    let Some(sample) = progress.latest_observation.as_ref() else {
        return;
    };
    let [left, retired, right] = probe.entities;
    if probe.before.is_none() && sample.tick == BEFORE_TICK {
        let targets =
            std::array::from_fn(|index| (probe.entities[index], ORIGINAL[index], BEFORE_TICK));
        if let Err(reason) = check_sample(sample, BEFORE_TICK, targets, &[]) {
            eprintln!("NEXUS_LIFECYCLE_ERROR {reason}");
            exit.write(AppExit::error());
            return;
        }
        if !progress.shared_device
            || progress.submitted_tick != BEFORE_TICK
            || progress.active_bodies != 3
            || progress.additions != 3
            || progress.removals != 0
            || progress.moved_slots != 0
        {
            eprintln!("NEXUS_LIFECYCLE_ERROR invalid initial state {progress:?}");
            exit.write(AppExit::error());
            return;
        }
        probe.before = Some(sample.clone());
        clock.unpause();
        return;
    }
    if sample.tick != AFTER_TICK {
        return;
    }

    let result = (|| -> Result<(), String> {
        let before = probe.before.as_ref().ok_or("missing before observation")?;
        let remove = probe.removal.ok_or("missing removal command")?;
        let insert = probe.insertion.ok_or("missing insertion command")?;
        let replacement = probe.replacement.ok_or("missing replacement entity")?;
        if !progress.shared_device
            || progress.submitted_tick != AFTER_TICK
            || progress.active_bodies != 3
            || progress.additions != 4
            || progress.removals != 1
            || progress.moved_slots != 1
            || progress.mapped_readback_bytes < 2 * SAMPLE_BYTES
            || progress.mapped_readback_bytes > 2 * SAMPLE_BYTES + HEALTH_BYTES
            || probe.entities.contains(&replacement)
            || remove.tick != REMOVE_TICK
            || insert.tick != INSERT_TICK
            || remove.frame != insert.frame
            || probe.edit_frame_ticks != [5, 6, 7, 8].map(|tick| (tick, remove.frame))
            || remove.submitted_before != BEFORE_TICK
            || insert.submitted_before != BEFORE_TICK
        {
            return Err(format!("invalid lifecycle state: {progress:?}"));
        }
        let translations = check_sample(
            sample,
            AFTER_TICK,
            [
                (left, ORIGINAL[0], AFTER_TICK),
                (right, ORIGINAL[2], AFTER_TICK),
                (replacement, REPLACEMENT, AFTER_TICK - INSERT_TICK + 1),
            ],
            &[retired],
        )?;
        let old_translations: Vec<_> = before
            .poses
            .iter()
            .map(|pose| pose.translation.to_array())
            .collect();
        println!(
            r#"NEXUS_LIFECYCLE_REPORT {{"shared_device":true,"body_capacity":{BODY_CAPACITY},"fixed_updates_per_frame":{FIXED_UPDATES_PER_FRAME},"before_tick":{before_tick},"authored_remove_tick":{remove_tick},"authored_insert_tick":{insert_tick},"removal_frame":{removal_frame},"insertion_frame":{insertion_frame},"submitted_before_edits":{submitted_before_edits:?},"authored_edit_frame_ticks":{edit_frame_ticks:?},"after_tick":{after_tick},"active_bodies":{active_bodies},"additions":{additions},"removals":{removals},"moved_slots":{moved_slots},"left_entity":"{left_entity}","retired_entity":"{retired_entity}","right_entity":"{right_entity}","replacement_entity":"{replacement_entity}","entity_index_reused":{entity_index_reused},"retired_missing":true,"before_translation":{old_translations:?},"after_translation":{after_translations:?},"before_bytes":{before_bytes},"after_bytes":{after_bytes},"total_mapped_bytes":{total_mapped_bytes}}}"#,
            before_tick = before.tick,
            remove_tick = remove.tick,
            insert_tick = insert.tick,
            removal_frame = remove.frame,
            insertion_frame = insert.frame,
            submitted_before_edits = [remove.submitted_before, insert.submitted_before],
            edit_frame_ticks = probe
                .edit_frame_ticks
                .iter()
                .map(|(tick, _)| *tick)
                .collect::<Vec<_>>(),
            after_tick = sample.tick,
            active_bodies = progress.active_bodies,
            additions = progress.additions,
            removals = progress.removals,
            moved_slots = progress.moved_slots,
            left_entity = left.to_bits(),
            retired_entity = retired.to_bits(),
            right_entity = right.to_bits(),
            replacement_entity = replacement.to_bits(),
            entity_index_reused = retired.index() == replacement.index(),
            after_translations = translations.map(|position| position.to_array()),
            before_bytes = before.readback_bytes,
            after_bytes = sample.readback_bytes,
            total_mapped_bytes = progress.mapped_readback_bytes,
        );
        Ok(())
    })();
    match result {
        Ok(()) => {
            exit.write(AppExit::Success);
        }
        Err(reason) => {
            eprintln!("NEXUS_LIFECYCLE_ERROR {reason}");
            exit.write(AppExit::error());
        }
    }
}
