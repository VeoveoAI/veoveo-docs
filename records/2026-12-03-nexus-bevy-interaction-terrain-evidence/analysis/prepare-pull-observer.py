from pathlib import Path
from shutil import copyfile
s=Path(__file__).resolve().parent;p=s/'pull-observe';rs=p/'crates/bevy_nexus3d/src'
copyfile(s/'pull-trace.rs',rs/'physics/qualification_pull.rs')
f=rs/'physics/interaction_gpu.rs';t=f.read_text();i='impl Interactions {';assert t.count(i)==1;f.write_text(t.replace(i,i+'''
    #[cfg(all(feature="gallery", not(target_arch="wasm32")))]
    pub(super) fn qualification_status(&self)->crate::NexusInteractionStatus {self.shared.status()}
'''))
f=rs/'physics.rs';t=f.read_text();a='mod interaction_gpu;';assert t.count(a)==1;t=t.replace(a,a+'\n#[cfg(all(feature="gallery",not(target_arch="wasm32")))]\nmod qualification_pull;')
a='''        self.audit.as_ref().expect("Nexus tick audit").record(''';assert t.count(a)==1;t=t.replace(a,'''        #[cfg(all(feature="gallery",not(target_arch="wasm32")))]
        qualification_pull::observe(self,packet.tick)?;
'''+a);f.write_text(t)
f=p/'crates/bevy_nexus3d/examples/common/mod.rs';t=f.read_text();a='    #[cfg(target_arch = "wasm32")]\n    STATUS.with_borrow_mut(|status| *status = report.to_string());';assert t.count(a)==1;f.write_text(t.replace(a,'''    #[cfg(not(target_arch = "wasm32"))]
    if std::env::var_os("NEXUS_PULL_TRACE").is_some() {
        let wall=std::time::SystemTime::now().duration_since(std::time::UNIX_EPOCH).unwrap().as_micros() as u64;
        println!("NEXUS_PULL_LIVE {}",serde_json::json!({"wall_us":wall,"tick":report["submitted_tick"],"interaction":report["interaction"],"observation":report["observation"],"device":report["diagnostics"]["device"],"shared":report["shared_device"],"paused":report["diagnostics"]["physics"]["paused"],"error":report["error"],"body_count":report["active_bodies"]}));
    }
'''+a))
