// Instrumented qualification-only WASM build. The shipping application has no diagnostic pass.
use super::Runtime;
use crate::graphics::{compute,raw,storage_group};
use nexus_rbd3d::queries::{GpuContactManifold,GpuIndexedContact};
use std::{cell::{Cell,RefCell},collections::BTreeSet};
use serde_json::json;
use wasm_bindgen::prelude::*;
use wgpu::util::DeviceExt;

#[wasm_bindgen]
extern "C" {
    #[wasm_bindgen(js_namespace=console,js_name=log)]
    fn trace_console(message:&str);
    #[wasm_bindgen(js_namespace=Date,js_name=now)]
    fn wall_ms()->f64;
}
struct Config {watch:Option<u32>,extra:Vec<u32>,from:u64,until:u64}
thread_local! {
    static CONFIG:Option<Config>=(||{
        let search=web_sys::window()?.location().search().ok()?;
        let q=web_sys::UrlSearchParams::new_with_str(&search).ok()?;
        if q.get("qual-trace").as_deref()!=Some("1"){return None}
        Some(Config{watch:q.get("qual-watch").and_then(|v|v.parse().ok()),extra:q.get("qual-extra").unwrap_or_default().split(',').filter_map(|v|v.parse().ok()).collect(),from:q.get("qual-from").and_then(|v|v.parse().ok()).unwrap_or(0),until:q.get("qual-until").and_then(|v|v.parse().ok()).unwrap_or(u64::MAX)})
    })();
    static BUSY:Cell<bool>=const{Cell::new(false)};
    static PIPE:RefCell<Option<wgpu::ComputePipeline>>=const{RefCell::new(None)};
}
const CS:&str=r#"
struct Params { chosen:u32, count:u32, stride:u32, total:u32, len_offset:u32, bodies_offset:u32, pad1:u32, pad2:u32 }
@group(0) @binding(0) var<storage,read> manifolds:array<u32>;
@group(0) @binding(1) var<storage,read_write> bits:array<atomic<u32>>;
@group(0) @binding(2) var<uniform> p:Params;
@compute @workgroup_size(64) fn inspect(@builtin(global_invocation_id) id:vec3<u32>){
 let i=id.x;if i>=p.total{return;}
 let n=i*p.stride;if manifolds[n+p.len_offset]==0u{return;}
 let a=manifolds[n+p.bodies_offset];let b=manifolds[n+p.bodies_offset+1u];
 if a!=p.chosen&&b!=p.chosen{return;}
 let other=select(a,b,a==p.chosen);if other<p.count{atomicOr(&bits[other/32u],1u<<(other%32u));}
}"#;
pub(super) fn observe(world:&Runtime,device:&wgpu::Device,queue:&wgpu::Queue,tick:u64)->Result<(),String>{
    if BUSY.with(Cell::get){return Ok(())}
    CONFIG.with(|cfg| {
        let Some(cfg)=cfg else{return Ok(())};
        if !(cfg.from..=cfg.until).contains(&tick){return Ok(())}
        let Some(interactions)=world.interactions.as_ref() else{return Ok(())};let status=interactions.qualification_status();
        let chosen=cfg.watch.or_else(||status.pick.and_then(|p|p.hit).and_then(|h|world.slots.by_entity.get(&h.entity).map(|b|b.index)));
        let Some(chosen)=chosen else{return Ok(())};
        if cfg.watch.is_none() && status.spring.is_some_and(|s|s.released_tick.is_some_and(|r|tick>r+25)||tick>s.first_applied_tick+240){return Ok(())}
        let rbd=world.scene.rbd.as_ref().ok_or("empty contact probe state")?;
        let identity=world.slots.in_slot.clone();let count=identity.len();if chosen as usize>=count{return Err("contact probe target outside population".into())};
        let words=count.div_ceil(32);let bits_len=(words*4) as u64;let poses_len=(count*32) as u64;let total=bits_len+2*poses_len;
        let make=|name,n,usage|device.create_buffer(&wgpu::BufferDescriptor{label:Some(name),size:n,usage,mapped_at_creation:false});
        let flags=make("Contact probe bits",bits_len,wgpu::BufferUsages::STORAGE|wgpu::BufferUsages::COPY_SRC);
        let stage=make("Contact probe readback",total,wgpu::BufferUsages::COPY_DST|wgpu::BufferUsages::MAP_READ);
        let m=rbd.contacts().len() as u32;
        let param=[chosen,count as u32,(size_of::<GpuIndexedContact>()/4) as u32,m,((std::mem::offset_of!(GpuIndexedContact,contact)+std::mem::offset_of!(GpuContactManifold,len))/4)as u32,(std::mem::offset_of!(GpuIndexedContact,bodies)/4)as u32,0,0];
        let p=device.create_buffer_init(&wgpu::util::BufferInitDescriptor{label:Some("Contact probe offsets"),contents:bytemuck::cast_slice(&param),usage:wgpu::BufferUsages::UNIFORM});
        let wall_us=(wall_ms()*1000.) as u64;
        PIPE.with_borrow_mut(|pipe|->Result<(),String>{
            let pipe=pipe.get_or_insert_with(||compute(device,"Contact probe",CS,"inspect"));
            let group=storage_group(device,pipe,&[raw(rbd.contacts().buffer())?,&flags,&p]);
            let mut enc=device.create_command_encoder(&Default::default());{
                let mut ps=enc.begin_compute_pass(&Default::default());ps.set_pipeline(pipe);ps.set_bind_group(0,&group,&[]);ps.dispatch_workgroups(m.div_ceil(64),1,1);
            }
            enc.copy_buffer_to_buffer(raw(rbd.body_poses().buffer())?,0,&stage,0,poses_len);
            enc.copy_buffer_to_buffer(raw(rbd.vels().buffer())?,0,&stage,poses_len,poses_len);
            enc.copy_buffer_to_buffer(&flags,0,&stage,2*poses_len,bits_len);queue.submit([enc.finish()]);Ok(())
        })?;
        let owned=stage.clone();let extra=cfg.extra.clone();BUSY.with(|b|b.set(true));
        stage.slice(..).map_async(wgpu::MapMode::Read,move|result|{
            if let Err(e)=result{trace_console(&format!("NEXUS_PULL_ERROR {e}"));BUSY.with(|b|b.set(false));return;}
            let Ok(view)=owned.slice(..).get_mapped_range() else {trace_console("NEXUS_PULL_ERROR failed to access mapped probe data");owned.unmap();BUSY.with(|b|b.set(false));return;};
            let all=bytemuck::cast_slice::<u8,u32>(&view);
            let at=|i:usize,k:usize|f32::from_bits(all[i*8+k]);
            let at_vel=|i:usize,k:usize|f32::from_bits(all[(count+i)*8+k]);
            let rank=|i:usize|(4..7).map(|a|(at(i,a)-at(chosen as usize,a)).powi(2)).sum::<f32>();
            let mut near:Vec<_>=(0..count).filter(|i|*i!=chosen as usize).map(|i|(rank(i),i as u32)).collect();near.sort_unstable_by(|a,b|a.0.total_cmp(&b.0).then(a.1.cmp(&b.1)));
            let contact:BTreeSet<_>=(0..count as u32).filter(|i|all[16*count+(*i as usize/32)] & (1u32<<(*i%32))!=0).collect();
            let mut ids=contact.clone(); ids.extend(near.into_iter().take(8).map(|x|x.1));ids.extend(extra);ids.insert(chosen);
            let rows:Vec<_>=ids.into_iter().filter(|&j|(j as usize)<count).map(|id|{let i=id as usize;json!({"slot":id,"entity":identity[i].to_bits().to_string(),"p":[at(i,4),at(i,5),at(i,6)],"q":[at(i,0),at(i,1),at(i,2),at(i,3)],"v":[at_vel(i,0),at_vel(i,1),at_vel(i,2)],"w":[at_vel(i,4),at_vel(i,5),at_vel(i,6)]})}).collect();
            trace_console(&format!("NEXUS_PULL_TRACE {}",json!({"tick":tick,"wall_us_before_diagnostic_read":wall_us,"selected":chosen,"bodies":count,"contact_slots":contact,"sampled_bodies":rows,"interaction":status,"diagnostic_only_bytes":total})));
            drop(view);owned.unmap();BUSY.with(|b|b.set(false));
        });
        Ok(())
    })
}
