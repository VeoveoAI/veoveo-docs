# Scripted multibody audit latch

The detached source adds one native example to product revision
`5422fbca04fd0c8f27564b3177a25351914b7e7d`. It uses the production
`health.wgsl` unchanged and initializes a native hardware wgpu device
through Bevy 0.20.1. There is no window and no solver. Input values are
scripted counter data, separate from the physical plate-contact fixture.

From `source/`, build the locked example and pin the actual executable:

```sh
cargo build --locked --release -p bevy_nexus3d --example audit_latch
shasum -a 256 target/release/examples/audit_latch
target/release/examples/audit_latch > ../native.stdout.log 2> ../native.stderr.log
```

Use the actual Cargo output path if the target directory is shared. Run
once after other GPU work completes. The binary rejects a CPU adapter.
It submits six dispatches in one buffer with ordered copies providing demand
`[0, 24, 25, 12, 41, 0]`. One staging map reads the equality and final
receipts at 40 bytes each. The equality receipt at tick 2 must be healthy
with peak 24. The final receipt at tick 6 must contain peak 41, first
multibody overflow tick 3 and general audit code 3. Broad-phase pair demand
stays seven and coloring succeeds throughout. Each expected value is
asserted before the `NEXUS_SCRIPTED_MULTIBODY_AUDIT` JSON is emitted.
