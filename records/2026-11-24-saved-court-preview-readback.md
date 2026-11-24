# One saved Pillars review returned the court picture to only one participant

Rozgo opened Alex’s shared Pillars trial three times through Rozgo’s own Computer. On the third read the primary selection and Red had the correct stage link and no arena image. Blue had the same stage link and the correct 7,994-byte image in the same response. Both robot portraits were present. The native request took 4.055 seconds. [Open the shared Pillars trial](https://sim.apps.veoveo.bioma.ai/review/01a20be4-ec5a-7702-86b7-70457da423e0?trial=trial-0002)

GPT-6 Astra called `sim__inspect_assets` three times for each of two saved trial selections under each caller's Computer grant. Each selection used `trial-0002`. The probe checked the primary and both participant projections against the JPEG digests from native USD. The deployed Simulation revision was `714db3897396c8454d7b17964fb15e7cc1504a4b55398420f2748a2dc7749957`. [Native USD reference images and digests](2026-11-24-hosted-composed-arena-previews.md)

| Caller | Retained arena | Both robots received the expected arena image | Request times in milliseconds |
|---|---|---:|---|
| Rozgo | Bioma Open Court | 3/3 | 5,007 · 4,301 · 4,256 |
| Rozgo | Alex Pillars | 2/3 | 4,357 · 4,291 · 4,055 |
| Alex | Bioma Open Court | 3/3 | 4,756 · 4,296 · 4,193 |
| Alex | Alex Pillars | 3/3 | 4,306 · 4,253 · 4,193 |

The failed response ended at 07:58:33.302 UTC. At 07:58:31.704 the serving Simulation log recorded a caller-bound Lore file read that received HTTP 503. The USD log showed no warning in the sampled interval. The warning lacks a per-request and layer identifier, so it locates a concurrent service failure without proving which layer failed. The saved-run source independently resolves the same scene for both participants. An eight-second presentation timeout exceeds the whole measured response time.

The required correction is one authorized stage presentation per request for the selected court. Qualification must still show a consistent picture for both participants, current grant checks for private overlays and the result in signed-in Chrome. These twelve probes exercised the serving MCP and image bytes.
