# Sealed worker recordings and native decisions

Four Go2 trials on the reference RTX 4090 ran for 24 simulated seconds apiece. A separate cancelled batch stopped all four worlds after one measured 5 ms tick. NVDEC decoded every one of the 1,932 frames into GPU memory. The normal batch retained an independent score for each trial and the cancelled batch retained its measured endpoints. These are component runs. The existing hosted Open Court report has separate recordings. [Open the hosted match](https://sim.apps.veoveo.bioma.ai/review/01a20be0-498b-74d1-96b0-dbac9afe2bcc?view=trials)

## Component and checks

GPT-6 Luna ran the production Rust GameBatch bridge and sealed private runtime through the native worker protocol, with two Go2s per world on Newton/MuJoCo Warp. The image revision is `9585819e1869fc501c08748b5a04a37f7f0e2c35`, registry digest `sha256:090a847655f0d0ea05bd88931cfb653f1d1a08c842b1196f31f110fb88c6f9ad`. The four seeds were 17, 27183, 31415 and 16180. The scenario SHA-256 is `9d3bf0aa83f2821c1740128b08d6eb1934da8b9c30b6280def514289eeccd93d`, both Go2 URDFs are `6a39d3ef547d3165d957e42b6c11d59279814dbb28e7449486213818b6aee7b3`, and the controller is `82962630f834b1dde33f0fd3e16827ec0469538aad939dfa36420bd5838f58c0`. The bridge SHA-256 is `f90e19df7f5adfc713dbfc09a7b4866d84e75e4aed0dae648a31a78f04721894`. The worker ran directly from the sealed image.

An earlier driver stopped after 400 steps because it omitted the presentation acknowledgement required before advancing again. The subsequent scratch runner needed traversable directories for its confined user. The successful checks used the production acknowledgement sequence and writable, isolated scratch directories.

Each header reports H.264 at 1,280 × 720 and 20 frames per second. The media verifier matched each original film and frame map digest, then decoded CUDA device frames using PyNvVideoCodec 2.2.4. The verifier reduced color masks on CUDA and returned scalar counts. No raw frame pixels were transferred to host memory. The 24-second physical endpoint falls at frame 480 in a 481-frame film. The cancellation at 5 ms falls between the ordinary frame times and has its own terminal frame.

| Run | Trial | Final red–blue | Frames | Bytes | MP4 SHA-256 |
|---|---|---|---:|---:|---|
| normal | trial-0000 | 2–2 | 481 | 3,971,261 | `44e9eb7868e4e770c8e3f80c501c99104d460fd3098cde6c57a8c90f4b23e4ed` |
| normal | trial-0001 | 0–0 | 481 | 4,030,033 | `70872436edb75628ed7955d2daa0ebc6987df17b6bb659abd887a5a2215b74c4` |
| normal | trial-0002 | 2–2 | 481 | 3,917,583 | `246e32bb9967a54a6e70fc9e1b411d7842a92418a299e557e733e2712b8104f5` |
| normal | trial-0003 | 2–2 | 481 | 3,991,546 | `ec2209e58639477c52abe63c21d6d06b9f02df37b2d9b5fb23591666699791a1` |
| cancel | trial-0000 | 0–0 | 2 | 29,869 | `2816282f285e13006ab31705de14700d35408468366cb0cae843c7c8e7056f2e` |
| cancel | trial-0001 | 0–0 | 2 | 29,814 | `a4ec6f5bb72646c192b44573ad6d827578467b876f4e0ea30e8876c459379be9` |
| cancel | trial-0002 | 0–0 | 2 | 29,840 | `d03d4aba68b51bdb912e750ff600541c50308ecc64bfeba06677d7ddc36ffb25` |
| cancel | trial-0003 | 0–0 | 2 | 29,799 | `dad2ebd60d3b478731fa4598082771a7aac900012e99e5babd9f6bea8f1541ff` |

At frame 440, step 4,400 and 22 simulated seconds, the GPU returned red/blue pixel counts of 143/181, 0/0, 143/164 and 170/170 in trial order. The first, third and fourth histories recorded scores. The second recorded a miss. These counts describe the sampled frames.

| Run | Invocation | Whole check, s | Component, s | Report bytes and SHA-256 | Native snapshot bytes and SHA-256 |
|---|---|---:|---:|---|---|
| normal | `49f309f4-af52-4073-97b6-22c81c5cf36e` | 143.688 | 139.641 | 184,211 · `00dd5cb2c86eea6e94cf211191a0f94726e18ece65bd190ef788ccfec824468f` | 1,118,208 · `f83edfe39c91b1105fc1f2d9f910b217a4df821ba1ced05a91eccbe272d5c7a7` |
| cancel | `0ec3b9d1-f086-4bff-83a1-2f920637be7a` | 106.725 | 102.351 | 36,007 · `0ca9a9ee52a97f91881d80d005878ea52600ad0564612088053933dd07214b0b` | 159,744 · `80ec783f9b27d114304a82a60d463ab057ef09a3d6cf6dfcb46227a826fa6c88` |

GPT-6 Astra independently opened copies of the original Axionomy stores in native Studio. For each acknowledged observation the check reopened its document and ancestor path, read both game exchanges, and queried the Rhai balances. All 48 observation points in the completed batch and all four points in the cancelled batch matched their film metadata. The eight terminal branch references matched. Native inspection took 0.896 s and 0.100 s respectively. The new-image hosted recording, independent early termination of one world, and signed-in Chrome four-camera playback remain open.
