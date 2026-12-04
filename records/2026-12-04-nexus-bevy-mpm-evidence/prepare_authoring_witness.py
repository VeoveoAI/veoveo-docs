#!/usr/bin/env python3
"""Apply the CPU sealed-input qualification overlay to a fresh disposable c46 tree."""

import subprocess
from pathlib import Path
import sys


C46 = "c46fd5552d9d043e8ccd5ff137205d33b06601ef"
asset = Path(__file__).with_name("authoring_witness.rs.in").read_text()
root = Path(sys.argv[1]).resolve()
base = subprocess.check_output(["git", "rev-parse", "HEAD"], cwd=root, text=True).strip()
if base != C46 or subprocess.check_output(["git", "status", "--porcelain"], cwd=root):
    raise SystemExit("Use a clean detached worktree at exact c46.")


BRIDGE = {
    2: '''
/// Qualification-only access to the real planar input sealing system.
#[doc(hidden)]
pub fn install_authoring_witness(app: &mut App)
    -> impl FnMut() -> (u64, Duration, Vec<NexusParticleBatch>) + use<>
{
    let count = app.world().resource::<NexusPhysicsSettings>().pending_ticks;
    install_input(app);
    app.insert_resource(PendingTicks(count));
    let status = app.world().resource::<NexusPhysicsStatus>().clone();
    move || {
        let mut bridge = status.0.lock().expect("Nexus planar bridge");
        assert!(bridge.progress.error.is_none(), "{:?}", bridge.progress.error);
        let tick = bridge.deck.pop_front().expect("planar tick sealed");
        (tick.number, tick.duration, tick.batches)
    }
}
''',
    3: '''
/// Qualification-only access to the real spatial input sealing system.
#[cfg(feature = "mpm")]
#[doc(hidden)]
pub fn install_authoring_witness(app: &mut App)
    -> impl FnMut() -> (u64, std::time::Duration, Vec<NexusParticleBatch>) + use<>
{
    use std::sync::{Arc, Mutex};

    let count = app.world().resource::<NexusPhysicsSettings>().pending_ticks;
    let queue = Arc::new(Mutex::new(fixed_input::FixedQueue::default()));
    fixed_input::install(app, queue.clone(), count);
    move || {
        let mut shared = queue.lock().expect("Nexus fixed input lock");
        assert!(shared.error.is_none(), "{:?}", shared.error);
        let packet = shared.packets.pop_front().expect("spatial tick sealed");
        (packet.tick, packet.duration, packet.particles)
    }
}
''',
}

for dim in (2, 3):
    crate = root / f"crates/bevy_nexus{dim}d"
    library = crate / "src/lib.rs"
    library.write_text(library.read_text() + BRIDGE[dim])
    module = crate / "examples/common/mod.rs"
    before = module.read_text()
    anchor = "pub fn app(name: &'static str, mut settings: NexusPhysicsSettings) -> App {\n"
    assert before.count(anchor) == 1
    begin = '''#[cfg(not(target_arch = "wasm32"))]
mod authoring;

'''
    branch = '''    #[cfg(not(target_arch = "wasm32"))]
    if let Some(ticks) = option("authoring-ticks") {
        return authoring::app(name, settings, &ticks);
    }
'''
    module.write_text(before.replace(anchor, begin + anchor + branch))
    (module.parent / "authoring.rs").write_text(asset.replace(
        "    MATERIAL_ASSETS\n", "    app.init_resource::<Assets<StandardMaterial>>();\n" if dim == 3 else ""
    ).replace("DIM", str(dim)))
