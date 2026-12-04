use bevy::{
    prelude::*,
    render::{RenderPlugin, renderer::RenderAdapterInfo, settings::RenderCreation},
    time::TimeUpdateStrategy,
    winit::WinitSettings,
};
use bevy_nexus3d::{
    NexusCollider, NexusFixedInput, NexusMpmBoundary, NexusMpmSettings, NexusParticleBatch,
    NexusParticleEmitter, NexusPhysicsPlugin, NexusPhysicsSettings, NexusPhysicsStatus,
    NexusParticleMeasurements, NexusParticleProbe, NexusParticleRegion,
    NexusRigidBody, Particle, ParticleModel, nexus_wgpu_settings,
};
use serde_json::json;

const SPACING: f32 = 0.3;
const RADIUS: f32 = SPACING / 2.0;
const CHECKPOINTS: [u64; 5] = [1, 61, 63, 180, 300];
const WATER_PER_BATCH: usize = 242;

#[derive(Resource)]
struct Run {
    dry_control: bool,
    initial: Option<Vec<Particle>>,
    sand_count: usize,
    tick: u64,
    time: f32,
    next_check: usize,
    previous_drop: Option<(u32, f32)>,
}

fn sand_mound() -> Vec<Particle> {
    let sand = ParticleModel::cohesive_sand_with_strength(1.0e7, 0.2, 3.0e3);
    let mut mound = Vec::new();
    let n = (14.0 / SPACING).ceil() as i32;
    for x in -n..=n {
        for layer in 0..(12.0 / SPACING).ceil() as usize {
            let y = (layer as f32 + 0.5) * SPACING;
            let radius_at_y = 14.0 * (1.0 - y / 12.0);
            for z in -n..=n {
                let p = Vec3::new(x as f32 * SPACING, y, z as f32 * SPACING);
                if p.x * p.x + p.z * p.z <= radius_at_y * radius_at_y {
                    let band = ((layer / 6) % 2) as u32;
                    mound.push(Particle::with_group(p, RADIUS, 1800.0, sand, band));
                }
            }
        }
    }
    mound
}

fn jet(time: f32) -> Vec<Particle> {
    let center = Vec3::new(8.0 * (1.35 * time).sin(), 26.0, 4.0);
    let water = ParticleModel::water_for_depth(1000.0, 9.81, 8.0, 0.01);
    let mut batch = Vec::with_capacity(WATER_PER_BATCH);
    for x in -5..=5 {
        for y in 0..2 {
            for z in -5..=5 {
                let p = center + Vec3::new(x as f32, y as f32, z as f32) * SPACING;
                let mut particle = Particle::with_group(p, RADIUS, 1000.0, water, 2);
                particle.dynamics.velocity = Vec3::NEG_Y * 14.0;
                particle.dynamics.set_boundary_friction(0.05);
                batch.push(particle);
            }
        }
    }
    batch
}

fn main() -> AppExit {
    let fixed = Time::<Fixed>::from_hz(60.0);
    let step = fixed.timestep();
    let initial = sand_mound();
    let sand_count = initial.len();
    let closest = |target: Vec3| initial.iter().enumerate()
        .min_by(|(_, a), (_, b)| a.position.distance_squared(target).total_cmp(&b.position.distance_squared(target)))
        .expect("mound has particles").0 as u32;
    let probes = NexusParticleMeasurements {
        positions: vec![
            NexusParticleProbe::at("sand-under-jet", closest(Vec3::new(4.0, 7.0, 4.0))),
            NexusParticleProbe::at("sand-outer-flank", closest(Vec3::new(-12.0, 0.5, -2.0))),
            NexusParticleProbe::latest("newest"),
        ],
        regions: vec![
            NexusParticleRegion::range("dry-sand", 0..sand_count as u32).with_plane([0., -1., 0.], -8.0),
            NexusParticleRegion::from("water", sand_count as u32),
        ],
    };
    App::new()
        .add_plugins(DefaultPlugins.set(RenderPlugin {
            render_creation: RenderCreation::Automatic(Box::new(nexus_wgpu_settings())),
            ..default()
        }))
        .insert_resource(fixed)
        .insert_resource(TimeUpdateStrategy::ManualDuration(step))
        .insert_resource(WinitSettings::continuous())
        .insert_resource(Run {
            dry_control: std::env::args().any(|arg| arg == "--dry-control"),
            initial: Some(initial), sand_count, tick: 0, time: 0.0,
            next_check: 0, previous_drop: None,
        })
        .insert_resource(NexusPhysicsSettings {
            body_capacity: 5,
            mpm: Some(NexusMpmSettings {
                particle_capacity: (sand_count + 200_000usize.div_ceil(WATER_PER_BATCH) * WATER_PER_BATCH) as u32,
                cell_width: 0.6, particle_measurements: Some(probes), substeps: 20, ..default()
            }),
            ..default()
        })
        .add_plugins(NexusPhysicsPlugin)
        .add_systems(Startup, basin)
        .add_systems(FixedUpdate, inject.in_set(NexusFixedInput))
        .add_systems(Update, measure)
        .run()
}

fn basin(mut commands: Commands) {
    commands.spawn(NexusParticleEmitter);
    for (center, half) in [
        (Vec3::new(0., -1., 0.), Vec3::new(20., 1., 20.)),
        (Vec3::new(0., 6., -20.), Vec3::new(20., 7., 1.)),
        (Vec3::new(0., 6., 20.), Vec3::new(20., 7., 1.)),
        (Vec3::new(-20., 6., 0.), Vec3::new(1., 7., 20.)),
        (Vec3::new(20., 6., 0.), Vec3::new(1., 7., 20.)),
    ] {
        commands.spawn((NexusRigidBody::Fixed, NexusCollider::cuboid(half),
            NexusMpmBoundary::Separate { friction: 0.8 }, Transform::from_translation(center)));
    }
}

fn inject(
    emitter: Single<Entity, With<NexusParticleEmitter>>, mut run: ResMut<Run>,
    status: Res<NexusPhysicsStatus>, mut batches: MessageWriter<NexusParticleBatch>,
    mut clock: ResMut<Time<Virtual>>, fixed: Res<Time<Fixed>>,
) {
    if let Some(particles) = run.initial.take() {
        batches.write(NexusParticleBatch { emitter: *emitter, particles });
    }
    let water = (run.tick.div_ceil(3) as usize) * WATER_PER_BATCH;
    if !run.dry_control && run.tick.is_multiple_of(3) && water < 200_000 {
        batches.write(NexusParticleBatch { emitter: *emitter, particles: jet(run.time) });
    }
    run.time += fixed.delta_secs();
    run.tick += 1;
    if CHECKPOINTS.get(run.next_check) == Some(&run.tick) {
        status.observe_at(run.tick, &[]).expect("exact observation");
        clock.pause();
    }
}

fn measure(
    mut run: ResMut<Run>, status: Res<NexusPhysicsStatus>, adapter: Option<Res<RenderAdapterInfo>>,
    mut clock: ResMut<Time<Virtual>>, mut exit: MessageWriter<AppExit>,
) {
    let progress = status.progress();
    assert!(progress.error.is_none(), "solver error: {:?}", progress.error);
    let Some(obs) = &progress.latest_observation else { return };
    if CHECKPOINTS.get(run.next_check) != Some(&obs.tick) { return }
    let expected_water = if run.dry_control { 0 } else { (obs.tick.div_ceil(3) as usize) * WATER_PER_BATCH };
    assert_eq!(progress.particles, run.sand_count + expected_water);
    assert_eq!((progress.active_bodies, progress.active_colliders), (5, 5));
    assert!(progress.shared_device && obs.first_invalid_tick.is_none() && obs.invalid_reason.is_none());
    let newest = obs.measured_particles.iter().find(|p| p.name == "newest").expect("newest particle");
    let last_slot = newest.slot;
    let last = Vec3::from_array(newest.translation);
    assert_eq!(last_slot as usize + 1, progress.particles);
    assert_eq!(obs.measured_particles.len(), 3);
    assert!(obs.measured_particles.iter().all(|p| Vec3::from_array(p.translation).is_finite()));
    assert_eq!(obs.particle_regions.len(), 2);
    for (region, expected) in obs.particle_regions.iter().zip([run.sand_count, expected_water]) {
        assert_eq!(region.count as usize, expected);
        assert_eq!(region.count, region.finite_count);
    }
    assert!(obs.readback_bytes < 1024, "unexpected readback size {}", obs.readback_bytes);
    if !run.dry_control {
        if obs.tick == 61 { run.previous_drop = Some((last_slot, last.y)); }
        if obs.tick == 63 {
            let (slot, y) = run.previous_drop.expect("preceding water sample");
            assert_eq!(last_slot, slot);
            assert!(y - last.y > 0.1, "jet failed to descend");
        }
    }
    let device = adapter.as_deref().map(|a| (a.name.clone(), format!("{:?}", a.backend)));
    println!("EXTERNAL_EROSION {}", json!({
        "tick":obs.tick, "device":device, "sand":run.sand_count,"water":expected_water,
        "particle_samples":obs.measured_particles, "regions":obs.particle_regions,
        "observation_bytes":obs.readback_bytes, "shared_device":progress.shared_device,
        "cpu_step_ms":progress.last_cpu_step_ms,
    }));
    run.next_check += 1;
    if run.next_check == CHECKPOINTS.len() { exit.write(AppExit::Success); }
    else { clock.unpause(); }
}
