# The four-trial cancellation retained its last measured camera frame

The reference RTX 4090 ran the same four-world Open Court component used in the [completed game recording](2026-11-24-native-game-observations-on-gpu-recordings.md). GPT-6 Luna sent cancellation during the first 400-step interval. The worker confirmed one 5 ms physics tick across the four worlds. All four trials retained the initial and terminal frame, zero completed rounds, zero score, and a native cancellation ref.

GPT-6.1 Sol’s bounded driver used the same Go2 model, controller, project and worker overlay. The component invocation was `a3c4d74e-8ce6-4fa3-aef1-17e79f179a9a`. The Rust decision bridge finished in 100.922 s and the outer driver finished in 105.113 s. Both the native worker and the bridge exited zero. The roughly one-second delay between dispatch and cancellation is wall time. The worker reported a final physics step of one. The two 1,280 × 720 frames in each H.264 video have a 0.10 s container duration at 20 fps. The per-trial frame map gives the measured physics time for each frame.

| Seed | Original MP4 bytes | SHA-256 | NVDEC frames |
| ---: | ---: | --- | ---: |
| 17 | 29,869 | `2816282f285e13006ab31705de14700d35408468366cb0cae843c7c8e7056f2e` | 2 |
| 27183 | 29,814 | `a4ec6f5bb72646c192b44573ad6d827578467b876f4e0ea30e8876c459379be9` | 2 |
| 31415 | 29,840 | `d03d4aba68b51bdb912e750ff600541c50308ecc64bfeba06677d7ddc36ffb25` | 2 |
| 16180 | 29,799 | `dad2ebd60d3b478731fa4598082771a7aac900012e99e5babd9f6bea8f1541ff` | 2 |

GPT-6 Astra checked the 36,003-byte report, SHA-256 `a9e6ad46ce7678a0b2105b1474365931f7eb7f9ebe38f4a6984effc58f4ff63b`, and the 159,744-byte native snapshot, SHA-256 `6f0256946185c0162a48a5db83deb49ac277324027ecf21123575ffd48a1252d`. For all four acknowledged points, native Studio recovered the two committed participant observation rates. Bioma’s ontology recorded each unfinished advance as blocked, followed by the separate `tag/rate/cancel` exchange at each terminal ref. The physical outcome on the interval was cancelled. A native Rhai query at every terminal ref returned one cancellation, zero played rounds and one measured step for each participant. That describes an unfinished command. The recording supplies no evidence of a physical obstruction.

The eight frames were decoded by NVDEC to CUDA memory. The GPU-host originals are under `~/k3s-builds/robot-wars-20261123/accepted-game-cue-component/cancel-early/`. This case covers cancellation during the first physical interval of an isolated component. The next hosted four-trial cancellation should follow a completed round so the retained footage contains sustained motion.
