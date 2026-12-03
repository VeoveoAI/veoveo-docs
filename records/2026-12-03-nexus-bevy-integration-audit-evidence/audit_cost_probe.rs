use std::{
    fs,
    sync::{Arc, Mutex},
    time::{Duration, Instant},
};

use bevy::{
    app::FixedPostUpdate,
    prelude::*,
    time::TimeUpdateStrategy,
};
use serde_json::{Value, json};

use crate::{
    NexusCollider, NexusInitialVelocity, NexusRigidBody, NexusVisual,
    fixed_input::{self, FixedQueue},
};

fn app_with_bodies(count: usize) -> (App, Arc<Mutex<FixedQueue>>) {
    let mut app = App::new();
    app.add_plugins(MinimalPlugins);
    app.insert_resource(Time::<Fixed>::from_hz(60.0));
    let shared = Arc::new(Mutex::new(FixedQueue::default()));
    fixed_input::install(&mut app, shared.clone(), 16);
    {
        let world = app.world_mut();
        for id in 0..count {
            let x = (id % 100) as f32;
            let y = (id / 100) as f32;
            world.spawn((
                NexusRigidBody::Dynamic,
                NexusCollider::cuboid(Vec3::splat(0.5)),
                Transform::from_xyz(x, y, 0.0),
                NexusVisual(Transform::from_scale(Vec3::splat(0.5))),
                NexusInitialVelocity::default(),
            ));
        }
        world.flush();
    }
    (app, shared)
}

fn run_seal(app: &mut App, shared: &Arc<Mutex<FixedQueue>>) -> (f64, u64, usize) {
    let start = Instant::now();
    app.world_mut().run_schedule(FixedPostUpdate);
    let elapsed_ms = start.elapsed().as_secs_f64() * 1_000.0;
    let mut shared = shared.lock().expect("fixed queue");
    let packet = shared.packets.pop_back().expect("sealed packet");
    let tick = packet.tick;
    let captures = packet.captures.len();
    shared.packets.clear();
    (elapsed_ms, tick, captures)
}

fn percentile(values: &[f64], fraction: f64) -> f64 {
    let mut sorted = values.to_vec();
    sorted.sort_by(f64::total_cmp);
    sorted[((sorted.len() - 1) as f64 * fraction).round() as usize]
}

fn stats(values: &[f64]) -> Value {
    json!({
        "samples": values.len(),
        "min_ms": values.iter().copied().reduce(f64::min),
        "median_ms": percentile(values, 0.50),
        "p95_ms": percentile(values, 0.95),
        "max_ms": values.iter().copied().reduce(f64::max),
    })
}

fn bench_count(count: usize) -> Value {
    let mut first_capture = Vec::new();
    let mut idle_samples = Vec::new();
    let mut insert_samples = Vec::new();
    let mut observed_first_capture_count = None;
    let mut observed_insert_counts = Vec::new();
    let mut setup_counts = Vec::new();

    for repeat in 0..3 {
        let (mut app, shared) = app_with_bodies(count);
        let (duration, _, captures) = run_seal(&mut app, &shared);
        first_capture.push(duration);
        observed_first_capture_count = Some(captures);

        for _ in 0..20 {
            let (_, _, captures) = run_seal(&mut app, &shared);
            assert_eq!(captures, 0);
        }
        for _ in 0..500 {
            let (duration, _, captures) = run_seal(&mut app, &shared);
            assert_eq!(captures, 0);
            idle_samples.push(duration);
        }

        for offset in 0..100 {
            let id = (count + repeat * 100 + offset) as u32;
            let x = (id % 100) as f32;
            let y = (id / 100) as f32;
            app.world_mut().spawn((
                NexusRigidBody::Dynamic,
                NexusCollider::cuboid(Vec3::splat(0.5)),
                Transform::from_xyz(x, y, 0.0),
                NexusVisual(Transform::from_scale(Vec3::splat(0.5))),
                NexusInitialVelocity::default(),
            ));
            app.world_mut().flush();
            let (duration, _, captures) = run_seal(&mut app, &shared);
            insert_samples.push(duration);
            observed_insert_counts.push(captures);
        }
        setup_counts.push(count + 100 * (repeat + 1));
    }

    assert_eq!(observed_first_capture_count, Some(count));
    assert!(observed_insert_counts.iter().all(|&c| c == 1));
    json!({
        "starting_bodies_per_repeat": count,
        "repeat_count": 3,
        "first_full_capture": {
            "samples": first_capture.len(),
            "captured_bodies_each": observed_first_capture_count,
            "durations_ms": first_capture,
            "median_ms": percentile(&first_capture, 0.5),
            "p95_ms": percentile(&first_capture, 0.95),
        },
        "idle_tick_sealing": stats(&idle_samples),
        "single_body_incremental_insert": {
            "samples": insert_samples.len(),
            "captured_bodies_each": 1,
            "base_population_range": [count, count + 299],
            "durations": stats(&insert_samples),
        },
        "repeat_end_population": setup_counts,
    })
}

#[derive(Clone, Copy, Debug, Resource, Default)]
struct RateChange {
    fixed_delta_before: Option<Duration>,
    timestep_before: Option<Duration>,
    timestep_after: Option<Duration>,
    changed: bool,
}

fn change_fixed_rate(mut time: ResMut<Time<Fixed>>, mut sample: ResMut<RateChange>) {
    if sample.changed {
        return;
    }
    sample.fixed_delta_before = Some(time.delta());
    sample.timestep_before = Some(time.timestep());
    time.set_timestep_hz(120.0);
    sample.timestep_after = Some(time.timestep());
    sample.changed = true;
}

#[test]
fn release_probe_fixed_post_update_cost_and_retiming() {
    let counts = [1_000, 4_000, 50_000];
    let populations: Vec<_> = counts.into_iter().map(bench_count).collect();

    let mut app = App::new();
    app.add_plugins(MinimalPlugins);
    app.insert_resource(Time::<Fixed>::from_hz(60.0));
    app.insert_resource(TimeUpdateStrategy::ManualDuration(Duration::from_secs_f64(1.0 / 60.0)));
    app.init_resource::<RateChange>();
    app.add_systems(FixedUpdate, change_fixed_rate);
    let shared = Arc::new(Mutex::new(FixedQueue::default()));
    fixed_input::install(&mut app, shared.clone(), 16);
    app.world_mut().spawn((
        NexusRigidBody::Dynamic,
        NexusCollider::cuboid(Vec3::splat(0.5)),
        Transform::IDENTITY,
        NexusVisual(Transform::IDENTITY),
        NexusInitialVelocity::default(),
    ));
    let mut packet_durations = Vec::new();
    let mut packet_ticks = Vec::new();
    for _ in 0..5 {
        app.update();
        let mut queue = shared.lock().expect("fixed queue");
        for packet in queue.packets.drain(..) {
            packet_ticks.push(packet.tick);
            packet_durations.push(packet.duration.as_nanos());
        }
        if !packet_durations.is_empty() {
            break;
        }
    }
    let rate_change = *app.world().resource::<RateChange>();
    let packet_timestep_probe = json!({
        "fixed_delta_in_first_fixed_update_ns": rate_change.fixed_delta_before.map(|d| d.as_nanos()),
        "timestep_before_ns": rate_change.timestep_before.map(|d| d.as_nanos()),
        "timestep_after_ns": rate_change.timestep_after.map(|d| d.as_nanos()),
        "sealed_packet_ticks": packet_ticks,
        "sealed_packet_durations_ns": packet_durations,
        "expected_consumed_delta_ns": rate_change.fixed_delta_before.map(|d| d.as_nanos()),
        "first_packet_duration_matches_consumed_delta": packet_durations.first().copied() == rate_change.fixed_delta_before.map(|d| d.as_nanos()),
    });
    assert!(rate_change.changed && !packet_durations.is_empty(), "fixed loop did not produce the rate-change packet: {rate_change:?}");

    let report = json!({
        "source_commit": "02dbc27b108a7a04e83906fcec4ba84dd1e0862b",
        "probe": "bevy_nexus3d fixed-input seal_tick in FixedPostUpdate",
        "build": "release cargo test; native-only CPU schedule; no RenderApp, NexusPhysicsPlugin, NexusState, solver submission, or GPU",
        "population_measurements": populations,
        "retiming": packet_timestep_probe,
    });
    let path = std::env::var("NEXUS_COST_REPORT").expect("NEXUS_COST_REPORT must be set");
    fs::write(path, serde_json::to_vec_pretty(&report).expect("json")).expect("write report");
    println!("NEXUS_COST_PROBE {}", report);
}
