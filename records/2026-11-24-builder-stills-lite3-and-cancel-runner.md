# Builder stills, Lite3 static preview and cancellation runner

Builder (GPT-6 Luna) completed the following source, media and staging work on
November 24. It did not submit a new simulation Task, cancel a Task or publish a
Simulation server revision.

## Hosted recording stills

Three stills were made from the original retained videos for reports
`01a20dd4-5500-7203-aac8-5913dd8c418e` (A1/Go2),
`01a20e45-3d1c-7683-aa77-d5ec7ae85e8e` (Lite3/Go2), and the retained sideline
batch. The images and `provenance.json` are in
`/private/tmp/robot-dev-team-camera-stills/`.

| Still | Source frames and mapped time | Bytes | SHA-256 |
|---|---|---:|---|
| `a1-go2-open-court-4-camera-10s.jpg` | Trials 0000–0003, frame 200, 10.000 s, physics step 2000 | 104,124 | `00441176e079fd00176fa6b719735468b9ea77877f65500ea65756bf6a190a0d` |
| `lite3-go2-open-court-12s.jpg` | Trial 0000, frame 240, 12.000 s, physics step 2400 | 71,244 | `f93700aa1e46a6d591ed7fd78deb5951eb37762b3f9d91379aea91a7a15f1dec` |
| `go2-sideline-trial-0002-last-frame-11.7s.jpg` | Trial 0002, last frame 234, 11.700 s, physics step 2340; map records Blue fallen | 59,326 | `a657d81e746435cc9f243b57ba179a228551b0e22745a75fed56e9dd3a59390a` |

The images are 1280×720. PyNvVideoCodec decoded with `use_device_memory=True`; CUDA
PyTorch resized/composed the four-camera still and CUDA `torchvision.io.encode_jpeg`
used nvJPEG. Only compressed JPEG bytes were copied to host. No CPU raw-pixel
transfer, image transform or image encoding was used. The provenance file binds
each still to the source video/map digest, report, trial, and mapped frame.

## Lite3 static model and project pin

The source was Lite3 URDF
`robots/deeprobotics/lite3_description/urdf/lite3.urdf` at SHA
`178428b97e7d0820e93c200b333f39f0b3b60a81f97d99cd06559d8957c58865`, from library
revision `9c149aa15e4c393d49f6b8bbc6ea70c62eea0b7ec2cc6a77f731c674fed2566b`.
The USD was packaged for static display only; original URDF physics inputs were
not changed. The USDZ is 2,800,592 bytes, SHA
`583bd0e03bee684250f030411274f09dbfd474a4f09475438cf1191d73b26ce1`. Apple
`usdchecker`, `usdchecker --arkit`, and Metal `usdrecord` completed successfully.
The approved orbit view showed the full articulated body and four legs. The
NVIDIA validator reported missing inertia for foot rigid bodies; no physical
reuse is claimed for this presentation asset.

Artifact `01a20e61-16d6-7362-b395-5265d64b9bc1` was uploaded as
`lite3-source-model.usdz`. Owner and Alex downloaded it through their own grants
and matched the exact byte count and SHA. Library branch
`lite3-static-preview-583bd0e0` is revision
`e3c2e64427d5367e205fcc57bf7c70f4162cb7a461e42a944883c71e2200e2fa`; its only
SOURCE change points `preview.model` at this Artifact (candidate SHA
`56bb5263a9a6be950c15a608ec76c40a32d60702321ac777f889edff9f4d77d9`). Project
branch `lite3-go2-static-preview-583bd0e0` is revision
`37f90e72668745912057346da79f433450256e0284035a6ccc19525cbbca2ac3`, a child of
the original Lite3/Go2 project pin `ad61971fcf836a29df4906a0dd9c0e7afd8b58a8defb89814dcd8c7b1013bdfe`.
The new project changes only the library link; all 50 project-owned files were
verified unchanged. Both native users independently read the new project and
the Lite3 model Artifact.

## Retained Lite3/Go2 video decoding

The four original hosted MP4s for report `01a20e45-3d1c-7683-aa77-d5ec7ae85e8e`
were SHA-checked against retained report members and decoded one at a time with
H.264 NVDEC to CUDA output and a null sink. Each had 481 decoded frames at
1280×720. No pixel data was transferred to CPU. The logs and result table are at
`~/k3s-builds/robot-wars-20261124/nvdec-lite3-go2-hosted/` on the reference host.

| Trial | Bytes | SHA-256 | Decode time |
|---|---:|---|---:|
| 0000 | 4,563,760 | `91c7eab658cae67d71390146a3c359afb6c67264d18c926eaa9471f3b041ddbb` | 813 ms |
| 0001 | 4,461,606 | `67e6013f655e96adc22b1bb51f77e94ad1387a885395d595db69bd22ce5cc907` | 828 ms |
| 0002 | 4,491,711 | `b6fabf6096ed76795980549268c666293391dd6eaa8c83814cb629553ff95d90` | 829 ms |
| 0003 | 4,531,338 | `796aaed8e1b057f72bc5f39e6d9cf470c703e160367292916a92da78c9f0a313` | 819 ms |

## Sustained-cancellation runner preparation

The frozen scratch runner source is
`/private/tmp/hosted-paired-sustained-cancel-20261124/`, six files with manifest
SHA `be4f5e99a6175fbdb89a05cb04688dfe171d475ee9a447ca1fcc5a33d8a60460`, Rust
source SHA `820151271fbda07fc0558e715a068f047f041f40bc0205a08b9c0b9d0404e9e4`.
Its exact dependencies are Hub SDK `18a6e8c5f8a69ca57a6e12f8b752203574efa231`
and Simulation contract `45bbd62411caed0ba0d0a901ff3ec0ec4f5e61ae`; no source
revision was changed. It checks the original Lite3/Go2 batch, admitted controllers
and current serving worker/source, observes acknowledged paired work, and only
then cancels its own native Task handle. It has not been executed.

Rust 1.100.0 Linux build at
`~/k3s-builds/robot-wars-20261124/hosted-paired-sustained-cancel/` on the
reference host passed 4/4 Rust tests and built the x86-64 release ELF. The
generated lock SHA is
`fc2655ba72d954c108590ff444acfa882517ab1d273156cbbe1f142a13daa9b9`; binary
`hosted-paired-sustained-cancel` is 22,174,352 bytes, SHA
`3a1049c63729a408acbe755bce3840a82135638ef202c9a17661ecf2bf242a03`. Node
fixtures passed 9/9, `node --check check.mjs` passed and `bash -n run.sh` passed.
The binary was uploaded through OpenShell to the owner Computer at
`/tmp/hosted-paired-sustained-cancel-20261124/hosted-paired-sustained-cancel`;
the staged SHA matched and mode is 700. It was not run, and no Task was submitted.
The matching `run.sh`, `check.mjs`, `README.txt` and source manifest were also
uploaded and hash-checked in that directory; only `run.sh` was made executable.
The only remaining action is held until the already-running Go2W training and its
held-out evaluation both have terminal receipts.

At 17:30 UTC, the existing owner Computer training launcher and held-out watcher
were both still live. Their host logs showed only the training source preflight and
a retry after a temporary parent-observation interruption. A read-only
`tasks get` for the invocation ID the watcher tracks returned `-32602 unknown task
id`; it did not return an opaque Task handle. The installed owner CLI exposes
`tasks get` and `tasks cancel`, but no Task list. No other ID was tried and the
runner remains unexecuted. The same-owner `sim__list_runs` watcher is the pending
terminal-report observer.

The exact final Simulation source candidate checked while work remained pending
is c9660ae0a6c63ea8454fd6aa61bb10d9290f19b4 (87-file manifest
`347cb3c32c02bbaaa88673e4010d6ef7f7ab208045387266b7f7a2a5142fea15`). Frozen
pnpm install, typecheck, build, Node 143/143, Rust fmt, all-feature/all-target
check, serial library 153/153, mission 10/10, motion 6/6, training 3/3, game
12/12 and Clippy `-D warnings` passed. The log is
`/private/tmp/sim-c9660ae-recording-recovery-launch-20261124.log`; the manifest
remained 87/87. This is build/test evidence only, not Factory deployment or
runtime behavior evidence. Promotion was held for a separate final viewer follow-up;
the serving revision remains e61d.
