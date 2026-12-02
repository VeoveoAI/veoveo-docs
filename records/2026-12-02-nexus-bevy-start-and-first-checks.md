# Nexus/Bevy implementation start and first checks

Date: 2026-12-02. The user adopted the integration plan as an active goal and
required **Bevy exactly 0.20.1, with no older-version compatibility**. This record
captures the first build boundary; it does not qualify a working physics example.

## Source and responsibilities

The implementation branch is `bevy-0.20.1` in `/Users/rozgo/VeoveoAI/nexus`, based
on upstream `c94e14bd1a8a20408a1fb159364b57a5347c0198`, tree
`5544b2f829e31fe680f042ed7aaf07bf8c8beacf`. The coordinator wrote
`crates/bevy_nexus3d/DESIGN.md` and `VEOVEO_FORK.md` before implementation. The
adapter is optional, depends on Bevy `=0.20.1`, and preserves the original default
workspace members so a bare workspace build does not select Bevy implicitly.

The active implementation worker is the custom coder **GPT-6.2 Sol**. The earlier
GPT-6.1 research worker finished and was not assigned this implementation. The
custom builder **GPT-6 Luna** owns tool installation, builds, probes and Chrome.
The coordinator owns architecture and review; its saved model is GPT-6.2 Astra,
without an independently exposed provider execution identifier. Workers did not
spawn agents. Coding and validation of the implementation tree were serialized.

The primary fixture is a ground, 64 boxes and an impulse-joint motorized hinge,
with 600 ticks at 1/60 second. A separate reserved-slot scene exercises live
insertion/removal: Nexus's jointed initialization and reserved append path have
different capabilities. Jointed topology edits are explicitly rejected; the
reserved path uses native append/remove operations and swap-remaps. These are
designed behavior and source implementation at this point, not executed results.

The sole approved core API addition exposes the existing GPU coloring-convergence
flag for read-only inspection. The adapter accumulates per-tick invalidity on the
GPU and reads it with selected observations. The solver algorithm is unchanged.

## Environment preparation

Host inventory: Apple M3 Max, 40-core GPU, rustc/cargo 1.100.0, WASM target already
installed, and approximately 4.0 TiB free disk. `~/k3s-builds` was absent. Evidence
and unattended scripts are under `/tmp/nexus-bevy-qualification-2026-12-02/`.

| Operation | Result and measured duration |
|---|---|
| `cargo install cargo-gpu --version 0.10.0 --locked` | Exit 0, 44 seconds; cargo-gpu 0.10.0, source commit `0a9d096f`. |
| Initial `cargo gpu install` in scratch | Failed because the scratch directory lacked a Cargo manifest. No toolchain was installed by that invocation. |
| Corrected shader-toolchain install | Exit 0, 101 seconds, 20:28:13–20:29:54 UTC. Used `--shader-crate /tmp/nexus-bevy-audit.Ft91Rx/nexus/crates/nexus_rbd_shaders3d --auto-install-rust-toolchain`, against the clean audited upstream tree. |
| Installed shader compiler | `nightly-2026-07-03-aarch64-apple-darwin`, rustc 1.98.0-nightly `c397dae80` (2026-07-02), rustc_codegen_spirv 0.10.0. |
| Bindgen CLI alignment | After the lock resolved 0.2.129, `cargo install --locked wasm-bindgen-cli@0.2.129` exited 0 in 22 seconds, 20:38:38–20:39:00 UTC. Previous CLI was 0.2.118. |

A brief shader-toolchain invocation against the active workspace was interrupted
before rustup changed anything; the successful install used the clean upstream
checkout. The locked cargo-gpu installation reported yanked transitive versions
`pin-project-lite 0.2.17` and `yoke-derive 0.8.3` and nevertheless completed; no
unrelated dependency upgrade was introduced to silence those warnings.

## Owner Chrome baseline

No relay listener or pending relay process existed. After the coordinator's
approval notice, the builder established one connection through
`tools/devtools-relay/relay.mjs`, PID 77595, listening on `127.0.0.1:9334`. That
connection remains for subsequent checks; no alternate Chrome was launched.

An initial `about:blank` probe reported no `navigator.gpu` in its insecure context.
The corrected probe used a temporary localhost page in the builder's own new-window
tab. Its final bounded-cleanup run lasted from **20:34:02.230 to 20:34:02.561 UTC**.
The browser-side operation reported **19.2 ms**, encompassing capability/device
setup, compute and readback; this is not GPU kernel time.

- Secure context, WebGPU and OPFS were available. `timestamp-query` was advertised.
- Adapter limits: buffer/storage-binding size 4,294,967,292 bytes; 10 storage
  buffers per stage; 32,768 bytes of workgroup storage; 1,024 workgroup invocations.
- A device created with defaults exposed lower limits: 268,435,456-byte buffer,
  134,217,728-byte storage binding, eight storage buffers, 16,384-byte workgroup
  storage and 256 invocations. The adapter must request its required limits.
- Sixteen unsigned integers, 64 bytes, passed through WGSL `output[i] = input[i] * 2 + 1`.
  All 16 read-back values matched `1, 3, …, 31`, totaling 64 bytes.
- Close returned `{success:true}` and a filtered target check confirmed the task's
  tab was absent. A preceding script had hung waiting for a close acknowledgement
  and was terminated after writing its result; its tab was already gone. Bounded
  close handling resolved that probe-script defect without another handshake.

Final result `browser-capability-final.json` is **2,295 bytes**, SHA-256
`e4ef9540fa3eb0e7488f65c3c3346c2e483e2fcff08ef78aabc837ce1bb73145`.
The script is **5,663 bytes**, SHA-256
`f9de8730604c977e95fa97e1aa02b3bf32bd8e09ae992f57fabef47d05b47ba5`.
This is a real GPU capability probe with synthetic arithmetic test inputs. It
does not establish Nexus shader validity, physics, rendering or performance.

## First compiler iterations

Source snapshots include the base HEAD, tracked binary diff, changed-file hashes,
untracked adapter sources and the resolved lockfile. HEAD alone still identifies
the upstream base, not the uncommitted implementation used by these checks.

1. Lock generation succeeded in six seconds. The native check failed after
   76 seconds in upstream `src/state.rs:319`: `NexusState::set_deterministic`
   unconditionally references `self.mpm` when the umbrella crate is compiled
   without MPM. The coordinator verified this line exists in unmodified upstream
   HEAD. The adapter uses only `RbdState`/`RbdPipeline`, so its dependency was changed
   to the dedicated `nexus_rbd3d` crate rather than enabling unused MPM. No umbrella
   workaround or solver change was added.
2. The next check reached adapter code and found the wgpu 30 vertex-buffer layout
   requires `Option<VertexBufferLayout>`. Wrapping the layout in `Some` corrected it.
3. The following check found Bevy 0.20.1's `RenderCreation::Automatic` takes a boxed
   `WgpuSettings`. The reference application was corrected to that exact API.
4. The fourth freeze's native all-targets check passed. Cargo reported 0.41 seconds
   from cache; the wrapper's integer-second timer recorded zero. WASM checking
   then failed after 16 seconds in `getrandom 0.2.17`, before adapter compilation.
   Package-scoped feature tracing showed `rand_core → rand → bvh → nexus_rbd3d`
   reaches `getrandom` without its `js` feature. The workspace's unrelated browser
   examples enable that feature, but their selection does not enable it in this
   package. Target-specific activation was assigned for the next iteration.

Fourth-freeze source snapshot:
`source-snapshot-fourth-freeze.txt`, SHA-256
`95be11ae311584ba548c587becbdbca424d5c27c480ab0be4e33faabb8c5da94`.
Its Cargo.lock is **208,930 bytes**, SHA-256
`a8c3c1d9bd17928ce9facaa9e9b4ff15093cecd109cd1e8415d948adc9dde407`.
Commands, timestamps and exit codes are in `lock-and-check-summary.txt`,
`lock-and-check2-summary.txt`, `check-third-freeze-summary.txt`,
`check-fourth-freeze-summary.txt`, and their corresponding scripts/logs. The
package-specific dependency trace is `getrandom-feature-trace-package.log`.

At this boundary there is **one successful native compile check**, no executed
unit test suite, no linked native fixture, no successful WASM check, no running
Nexus browser scene, and no deployment or OpenCode model call. The active goal
continues through those gates; neither the source implementation nor the generic
GPU probe is presented as physics qualification.
