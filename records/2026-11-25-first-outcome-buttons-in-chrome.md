# Selecting a scored or missed point opens its original frame

GPT-6 Astra opened the [four-trial Pillars report](https://sim.apps.veoveo.bioma.ai/review/01a21000-123e-70a2-b3dc-fc5a825d9b79?trial=trial-0000&view=trials) in a new tab in the owner's signed-in Chrome. The report contained four original video players. This was a deployed browser check on an existing match.

| Action | Displayed observation | Original video |
| --- | --- | --- |
| Click **Review first score** on seed 17 | Boundary and captured frame both at step 4,400, or 22.000 simulated seconds | First player paused at 22.000 s |
| Click **Review first missed tag** on seed 27183 | Boundary and captured frame both at step 800, or 4.000 simulated seconds | Second player paused at 4.000 s |

Chrome DevTools opened the page, read the accessible buttons, dispatched each click and read back the visible evidence and the players' media state. The first click returned in 259 ms on the client. At the final readback all four players had ready state 4 and no media error. The first and second stayed at their selected observations, and the third and fourth stayed at zero. The temporary tab was closed afterwards.
