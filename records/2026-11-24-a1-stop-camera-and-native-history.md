# A1’s failed stop matches the final camera frame

At 15 s the saved A1 recording reaches frame 300 and the native Axionomy exchange records `observe/stop/fail`. The final recorded body position and quaternion agree with the physical observation in all seven coordinates. The same check passed at each of the preceding command boundaries. [Open the stop on the run timeline](https://sim.apps.veoveo.bioma.ai/review/01a20c45-f308-71c1-ac8f-7664a6e1dea3?point=run-a102a6b20279c4f40000000000000007%3A8) · [Walking measurements and criteria](2026-11-24-a1-full-width-open-court.md)

| Axionomy observation | Physics step | Frame | Camera and simulated time |
|---|---:|---:|---:|
| Stand passed | 1,000 | 100 | 5.00 s |
| Forward passed | 1,600 | 160 | 8.00 s |
| Turn passed | 2,000 | 200 | 10.00 s |
| Stop failed | 3,000 | 300 | 15.00 s |

GPT-6 Luna recovered the original failed report through Rozgo’s Computer and downloaded all its members. A readback verifier initially mistyped the expected project revision. Checking the original request and the retained report showed the same actual revision; the corrected verifier checked those original bytes. The report declared no missing members. GPT-6 Astra independently joined the observations and the 301 frame-map rows by physics step. For every command end, the mapping identified one 20 fps video frame, with the exact endpoint pose. The recording declared a 1280 × 720 native Newton ViewerGL EGL camera, CUDA color conversion and NVIDIA NVENC, with zero raw-pixel transfers and no CPU video processing. The measured camera and encode API time was 1.051 s over all frames. The new recording’s interactive Chrome seek remains unverified.

| Member | Downloaded bytes | SHA-256 |
|---|---:|---|
| MP4 | 4,199,449 | `d95d2067f6c1053f4e4627e178b752656f8f31f6cfeab6bb5e05fb969b1873db` |
| Frame map | 163,903 | `7faad1f23a9b6962b286c575b746caaf2660f4b26fc2029d8c02f75386403b7e` |
| Native Axionomy snapshot | 143,360 | `f7e18e73c0585ed37f33b390efca40d9bf35156e69076679d3bdc147793d2cca` |
| Worker log | 16,360 | `9962b8923bc2619c64c322195e1912ffb167dd240d62e7ec198f0f8a3b90812f` |

The first three member hashes matched the report. The worker log hash was independently measured on download. The physical cause of the short final dwell remains unmeasured.
