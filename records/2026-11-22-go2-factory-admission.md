# Publishing the simulation server and its linked inputs

The owner’s Veoveo Computer pushed the Rust simulation server to Lore
repository `c5115e2706a42636c7bf5461be4d9b20`. Console reported
`1f734481675a3b710d0062134a0b169d165803b72eafd3ffa18eb23d82f04e68`
as both applied and serving. This deployment used Git source
`9efdc912a54cafd1a35d72ef859a64e335aa3c88`, factory image
`sha256:38635b9935f3fe0701f532f350f97dddc1dc5f4b3486b9e22aab2c54251a9944`
and runtime manifest
`sha256:853cadb623021188bb6a65f44001c7f600c3b80d5ecb8cc8ec1de42ceda701f3`.
Both test Computers could discover `sim__run`.

## Reading native mounts through Hub

GPT-6 Astra ran the same authenticated GET for two independently created Lore
mounts. The signed-in owner used the local Hub audience. Hub returned HTTP 200
and `Cache-Control: private, no-store` for both. The shared repository was
`11f87ec3020fba766819ac5e44e1f8e8` at revision
`b9f827b29923cdce22a1002ae350116c5137bc326bb008fa24724ea39a67fb3e`.

| Project mount | Target path | Time | Response bytes | SHA-256 |
|---|---|---:|---:|---|
| `library` | `/` | 1,032 ms | 292 | `556f9bb1f5a4220d6f174d84815630320aa59f64cbd0448ad04e764603f3cba2` |
| `samples/warehouse` | `scenes/warehouse` | 404 ms | 317 | `809c41d88af89c025a7f33c3d74055f9c2be98ea5ab6c8faf9d0b99106e52cb4` |

## Why both first requests stopped before admission

At 00:06 UTC on November 22 both Computers opened the parent tree. The
factory's OpenShell proxy refused the subsequent GET of the linked input.
Both callers received JSON-RPC `-32603`. The refusals occurred upstream of
Hub's per-caller decision and established nothing about isolation between the
two people.

The Linux installer had published the new Hub image and claim. Its live
control-plane revision still named `factory-base-4a241fc790c6.yaml`.
The separate `hub-control-plane` plan showed exactly one changed configuration
field. Applying it selected `factory-base-fa55d6576ee2.yaml` and activated
`gcp-01a20097-931f-73f0-b949-6ffa2fb69a6e`. Restart and cleanup took
15.4 and 4.0 seconds. A subsequent plan reported one of one steps matched.

## GPU initialization inside the shipped confinement boundary

GPT-6 Luna launched the shipped Thumb GPU confinement command in the exact
runtime image with the production environment allowlist. Its read-only project
and controller inputs covered 25 files and 30,551,373 bytes. Invocation
`c737e71f-96e6-4b15-872b-99d873c2d277` resolved all three composed station
transforms and returned READY in 38.647 seconds. Shutdown completed with exit
zero at 42.467 seconds. The worker reported Newton's MuJoCo Warp manager,
underlying `SolverMuJoCo`, CUDA device 0 and the RTX 4090. The result JSON had
SHA-256 `a0225e62eb7a4da159e707bb126b79bba6d456484ffc6d18e9f78ac8d33dc8eb`.
This probe exercised confined startup and shutdown. The separate
[three-station component run](2026-11-22-go2-physical-mission.md) exercised navigation.
