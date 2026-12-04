# Nexus material point gallery qualification protocol

The reference is Dimforge Nexus revision `523fe683f1a173b607bde9c219efc8a55f13127b`.
Its example registries contain nine planar and eight spatial MPM scenes. The
fork integration starts at `173175d252e2d4f1168ddffc3f8a1e0d5a2469fb` and
targets Bevy exactly 0.20.1. This protocol precedes the new scene measurements.
[Upstream revision](https://github.com/dimforge/nexus/commit/523fe683f1a173b607bde9c219efc8a55f13127b)

## Inputs and timing

Run the upstream scene initializers and fixed-step callbacks at their authored
scale. Match initial positions, insertion order, constitutive parameters,
particle-specific overrides, geometry orientation, body velocities, gravity,
fixed timestep, MPM substeps, and the emission callback's pre-step phase. Save
commit, platform, backend, device, command, mode, exact submitted tick and time
for each run. Qualification instrumentation in upstream may read positions
after a completed tick. Keep changes to the witness available for review.
Count its transfer cost separately from the adapter.

Compare ticks 1, 60 and 180. Also compare tick 300 for Hourglass and Erosion.
Where motion has yet to reach its feature, run both implementations longer,
retain prior checkpoints and identify the reason and extra tick. Exercise the
emission-cap boundary separately by checking the last accepted batch and the
first skip. Use the cap predicate on the count before adding a complete batch.
For Erosion it applies only to water. Qualify new browser and native examples
with their normal GPU presentation and a clean finite capture. Repeat the 14
existing URLs, including camera and grab/release controls used in earlier
qualification. Chrome uses the owner's existing approved relay.

## Physics comparisons

Require exact tick, particle and collider counts, material groups, callback
cadence, and finite selected measurements. Compare stable particle slots
across steps. Record positions in scene units and also divide errors by cell
width for cross-scene interpretation. At tick 1 allow 0.25 cell difference
in positions, then one cell for position, extent, or displacement metrics.
Allow two percentage points absolute difference for normalized population
counts. Compare kinematic rotation using a wrapped angle or a quaternion
geodesic angle with a 0.01 radian bound. Record misses in the original mode,
even when a deterministic rerun matches. A frozen scene fails even if it
remains finite. Population-wide checks state the precise selection of
particles being counted.

| Upstream scene | Measurements in addition to counts and runtime health |
| --- | --- |
| Cantilever beam, both dimensions | Vertical displacement of an anchored particle and a free-end particle from their authored positions. Compare free-end deflection relative to the anchor. |
| Sand, both dimensions | Particle extent and signed rotor motion. Sample counter-rotating planar bodies and the initially tilted spatial blade. |
| Sand emitter, both dimensions | First particle, most recently appended batch, first skip and sweep or orbit of the injection position. |
| Elasticity, planar | Falling block height, horizontal extent after contact and selected material points. |
| Elastic cut, both dimensions | Bounds and selected particles on opposite sides of a cutter before and after contact. Match the authored planar polylines and the oriented spatial triangles. |
| Dam break, planar | Water count, surge-front distribution and the established matched-tick comparison. |
| Cohesion sweep, planar | Weakest and strongest columns' individual horizontal widths and heights. |
| Snowballs, planar and Snow, spatial | Selected initial projectile and bank or wall positions before and after impact, with per-group extents. |
| Hourglass, planar | Count particles below Y = 0. Divide differences between successive counts by the simulated interval to measure net flow across the neck. Require measurable flow with sand remaining in the apparatus. |
| Heightfield, spatial | For the sampled near-bed particles calculate signed vertical clearance from the actual triangle under each X/Z point with barycentric interpolation. Report depth, sample count and points outside the mesh separately. Require observed terrain contact. |
| Erosion, spatial | Compare a dry-sand sample in the jet's path and an outer sample, dry-only extents, water count and latest injection. Add a dry control run if needed to attribute displacement specifically to water. |
| Jelly drop, spatial | Vertical extent and compression for the softest and stiffest blobs through floor contact. |

Use the upstream initializers and GPU results as the reference, including
cases in which a title or comment implies features the initializer omits.
The spatial Snow initializer supplies a floor, snow wall and three projectiles.
The commented spatial Dam Break entry is outside the registered catalog.

## Public API, execution cost and delivery

Build Erosion as a separate Cargo workspace depending on the published Git
revision and Bevy. It independently authors a sand mound, water batches and
the basin with public types. Verify fixed-step injection, two material
populations and an observation showing motion on a named native GPU. Archive
the small consumer and its dependency identity.

For each platform report frame and solver diagnostics with units, sampling
interval, GPU backend and adapter identity. Record allocations or mapping
observed during idle and exact observation, the payload sizes and rejected
requests. Compare shared per-dimension WASM and standalone output using the
same profile and inputs. Record artifact bytes, build duration and cold and
same-dimension repeat page transfer/timing where measurable. Retain the stable
URLs. A successful compilation, visual capture, executed physical comparison,
and independent consumer each establish different properties.
