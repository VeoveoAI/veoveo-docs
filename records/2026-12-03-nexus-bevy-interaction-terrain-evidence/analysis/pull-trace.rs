// Qualification checkout only. Observe the selected solver body and nearby participants.
use super::Runtime;
use khal::backend::Backend;
use nexus_rbd3d::{math::Pose, queries::GpuIndexedContact, Velocity};
use serde_json::json;
use std::{collections::BTreeSet, sync::OnceLock, time::{SystemTime, UNIX_EPOCH}};

struct Settings {
    watch: Option<u32>,
    extra: Vec<u32>,
    from: u64,
    until: u64,
}

fn settings() -> Option<&'static Settings> {
    static C: OnceLock<Option<Settings>> = OnceLock::new();
    C.get_or_init(|| {
        std::env::var_os("NEXUS_PULL_TRACE")?;
        let read = |k| std::env::var(k).ok();
        Some(Settings {
            watch:read("NEXUS_PULL_WATCH").and_then(|s|s.parse().ok()),
            extra:read("NEXUS_PULL_EXTRA").unwrap_or_default().split(',').filter_map(|s|s.parse().ok()).collect(),
            from:read("NEXUS_PULL_FROM").and_then(|s|s.parse().ok()).unwrap_or(0),
            until:read("NEXUS_PULL_UNTIL").and_then(|s|s.parse().ok()).unwrap_or(u64::MAX),
        })
    }).as_ref()
}

pub(super) fn observe(world: &Runtime, tick:u64) -> Result<(),String> {
    let Some(config)=settings() else { return Ok(()) };
    if !(config.from..=config.until).contains(&tick) {return Ok(())}
    let Some(interactions)=world.interactions.as_ref() else {return Ok(())};
    let status=interactions.qualification_status();
    let s=status.spring;
    let hit=status.pick.and_then(|p|p.hit);
    let chosen=config.watch.or_else(|| hit.and_then(|h|world.slots.by_entity.get(&h.entity).map(|b|b.index)));
    let Some(chosen)=chosen else {return Ok(())};
    if config.watch.is_none() {
        if let Some(x)=s {
            if x.released_tick.is_some_and(|r|tick>r+20) || tick>x.first_applied_tick+240 {return Ok(())}
        } else if status.pick.and_then(|p|p.sampled_tick).is_some_and(|t|tick>t+12) {return Ok(())}
    }
    let wall_us=SystemTime::now().duration_since(UNIX_EPOCH).unwrap().as_micros() as u64;
    let rbd=world.scene.rbd.as_ref().ok_or("uninitialized trace state")?;
    let (poses,vels,manifolds)=bevy::tasks::block_on(async{
        let a=world.backend.slow_read_vec::<Pose>(rbd.body_poses().buffer()).await.map_err(|e|e.to_string())?;
        let b=world.backend.slow_read_vec::<Velocity>(rbd.vels().buffer()).await.map_err(|e|e.to_string())?;
        let c=world.backend.slow_read_vec::<GpuIndexedContact>(rbd.contacts().buffer()).await.map_err(|e|e.to_string())?;
        Ok::<_,String>((a,b,c))
    }).map_err(|e|e.to_string())?;
    let count=world.slots.in_slot.len();
    let Some(anchor)=poses.get(chosen as usize).filter(|_|(chosen as usize)<count) else {return Err("selected body missing from trace".into())};
    let mut touching=BTreeSet::new();
    for m in &manifolds {
        if m.contact.len>0 {
            if m.bodies.x==chosen {touching.insert(m.bodies.y);}
            if m.bodies.y==chosen {touching.insert(m.bodies.x);}
        }
    }
    let mut nearest:Vec<_>=(0..count).filter(|&i|i!=chosen as usize).map(|i|((poses[i].translation-anchor.translation).length_squared(),i as u32)).collect();
    nearest.sort_unstable_by(|a,b|a.0.total_cmp(&b.0).then(a.1.cmp(&b.1)));
    let mut ids=touching.clone();ids.extend(nearest.iter().take(8).map(|pair|pair.1));ids.extend(config.extra.iter().copied());ids.insert(chosen);
    let records:Vec<_>=ids.into_iter().filter(|&id|(id as usize)<count).map(|id|{
        let n=id as usize;let p=poses[n];let v=vels[n];
        json!({"slot":id,"entity":world.slots.in_slot[n].to_bits().to_string(),"p":p.translation.to_array(),"q":p.rotation.to_array(),"v":v.linear.to_array(),"w":v.angular.to_array()})
    }).collect();
    println!("NEXUS_PULL_TRACE {}",json!({"tick":tick,"wall_us_before_diagnostic_read":wall_us,"bodies":count,"selected":chosen,"contact_slots":touching,"sampled_bodies":records,"interaction":status,"diagnostic_only_bytes":std::mem::size_of_val(poses.as_slice())+std::mem::size_of_val(vels.as_slice())+std::mem::size_of_val(manifolds.as_slice())}));
    Ok(())
}
