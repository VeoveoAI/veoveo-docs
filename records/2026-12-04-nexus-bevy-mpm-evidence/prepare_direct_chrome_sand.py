"""Generate the planar Sand setup from the unmodified registered initializer."""

from pathlib import Path
import subprocess
import sys

UPSTREAM = "523fe683f1a173b607bde9c219efc8a55f13127b"
root = Path(sys.argv[1])
assert subprocess.check_output(["git", "rev-parse", "HEAD"], cwd=root, text=True).strip() == UPSTREAM
source = root / "crates/examples2d/mpm_sand2.rs"
text = source.read_text()
begin = text.index("    let mut state = NexusState::default();")
end = text.index("    let mut timestamps", begin)
setup = text[begin:end]
colors_begin = setup.index("    let shades:")
colors_end = setup.index("    let mut particles", colors_begin)
setup = setup[:colors_begin] + setup[colors_end:]
setup = setup.replace("viewer.backend()", "backend").replace("        viewer,\n", "")
for name, x in (("rotor_left", 5), ("rotor_middle", 35)):
    anchor = (
        "    insert_boundary(\n        &mut state,\n        RigidBodyBuilder::kinematic_velocity_based()\n"
        f"            .translation(glamx::vec2({x}.0, 35.0))"
    )
    assert setup.count(anchor) == 1
    setup = setup.replace(anchor, f"    let {name} = "+anchor.lstrip())
header = '''//! Compute setup mechanically extracted from the registered mpm_sand2.rs.
use glamx::Vec2;
use khal::backend::GpuBackend;
use nexus2d::mpm::solver::{BoundaryCondition, Particle, ParticleModel, SimulationParams};
use nexus2d::prelude::{NexusState, RbdCoupling};
use rapier2d::prelude::{Collider, ColliderBuilder, RigidBody, RigidBodyBuilder, RigidBodyHandle};

fn insert_boundary(state: &mut NexusState, body: RigidBody, collider: Collider) -> RigidBodyHandle {
    let friction = BoundaryCondition::separate(1.0);
    state.insert_rigid_body(body, collider, RbdCoupling::MpmOneWay(friction))
}

pub(crate) fn setup(backend: &GpuBackend) -> anyhow::Result<(NexusState, [RigidBodyHandle; 2])> {
'''
(source.parent / "planar_sand_authored.rs").write_text(
    header + setup + "    Ok((state, [rotor_left, rotor_middle]))\n}\n"
)
