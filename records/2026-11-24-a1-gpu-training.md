# Cold start of the A1 training worker

Bioma's pilot requests 25 native RSL-RL optimizer updates over 256 Unitree A1 environments, seed 17. Its separate Open Court scenario consumes the resulting checkpoint and tests standing, forward travel, turning and stopping from a rotated start. The hours and durations below are UTC and wall time unless marked as simulation time. [Pinned inputs](2026-11-23-shared-locomotion-inputs.md)

## Model admission and cold start

GPT-6 Astra retrieved the robot library through Rozgo's Computer, cloned at native revision `7a6ad4b1cc1c2048440159c91f1dda8829bb03252abe2b5eba327e46ab947727`, and exported its robot packages through OpenShell for the component check. The first implementation confused a COLLADA surface's image identifier, `trunk_A1_png`, with a path. The actual image element names `trunk_A1.png`. The exported manufacturer's texture is 71,835 bytes, SHA-256 `512e8cfa5ebedfc4199afe172590d3d486461e42244ab5d439020111f9fc7e78`. [Authenticated library revision](https://veoveo.bioma.ai/view/lore/11f87ec3020fba766819ac5e44e1f8e8/@7a6ad4b1cc1c2048440159c91f1dda8829bb03252abe2b5eba327e46ab947727/README.md)

GPT-6.1 Sol corrected the package reader to follow COLLADA image URIs. GPT-6 Luna ran 34 passing Python checks and the actual four-package readback with the pinned Linux Python 3.12.12. All four selected URDFs and their package dependencies resolved. GPU host evidence is in `~/k3s-builds/robot-wars-20261123/runtime-collada-image-uris-inms0vu/admitted-models.json`. [Runtime change](https://github.com/VeoveoAI/veoveo-runtime-sim/commit/168a102834a08168621ce0a5d383177c6728c057)

Luna built local image configuration `sha256:aecdebb5e1ff2e016d0cc1d1447274a23371ed1cbb2a0ad4d929b880848d5bf9`, staged the native A1 package and launched the pilot under UID 10001 on the reference RTX 4090 with runtime network access disabled. Isaac Lab reached the registered flat terrain and tried to download its NVIDIA ground-plane layer. It stopped before the learner became ready. The worker was reaped after 73 s. Completed optimizer updates and checkpoint files from this attempt were both zero. The GPU host retained `~/k3s-builds/robot-wars-20261123/a1-native-pilot-168a102/worker.stderr.log`. This was a component invocation.

The plane has a Z-axis physics collider and references two packaged PNGs and the OmniPBR renderer material. Astra downloaded the three official scene files and measured the following identities. The stage header specifies BSD-3-Clause. [Official Isaac 6.2 ground-plane source](https://omniverse-content-production.s3-us-west-2.amazonaws.com/Assets/Isaac/6.2/Isaac/IsaacLab/Environments/Grid/default_ground_plane_checker_v1/default_ground_plane.usda)

| Filename | Bytes | SHA-256 |
| --- | ---: | --- |
| `default_ground_plane.usda` | 3,369 | `8d86d2473acd68f6e4f3763c52347eee283b521303c56d29b8bd733c72811636` |
| `default_ground_plane_albedo.png` | 2,129 | `77e892ff1af1b2495b85d62b4db2666fc3f890db0810a528b4f5deb789cc8d33` |
| `default_ground_plane_roughness.png` | 1,386 | `05174665e989af098f6e0a3d38ebfe09d3e8ce71a7bc2c3e65bbebe74b113a27` |
