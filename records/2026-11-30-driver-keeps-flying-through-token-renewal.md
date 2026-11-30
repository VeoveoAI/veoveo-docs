# 2026-11-30: a driver keeps flying through token renewal

Earth's reference driver, `earth-drive`, stopped three times on 11-30 while feeding the `swarm-1` scene. The owner
asked that renewal stay invisible and that nothing but Ctrl-C stop a driver, since a driver may control a live
simulation. The changes below are on `main` in three repositories and are **not deployed**: another session deploys
them.

## What stopped it

Three faults in three layers, measured from the driver's logs and the Hub's database.

| UTC | Driver log | Reached the Hub's token endpoint? | Effect |
|---|---|---|---|
| 08:43 | `cannot reach the Hub's token endpoint ... dns error` | No | The SDK kept the refresh token; the driver exited on the error anyway |
| 16:23:31 | `the renewal's answer did not arrive (... connection error: Can't assign requested address (os error 49))` | No | The SDK dropped the refresh token and the driver exited |
| 20:32:38 | `the renewal's answer did not arrive (the token endpoint answered HTTP 404 Not Found)` | No | The same. Another session's Hub deploy replaced the Hub pod at 20:32:37 (image `fd7fc427…`), and the gateway answered for it |

The Hub's `hub.refresh_token` rows, read by timestamp only (no digests, no identities), show that neither dropped refresh
token was ever spent:

| Sign-in (refresh family) | Signed in | Last refresh token | Spent | Family |
|---|---|---|---|---|
| `01a22abc…` | 04:34:58 | generation 20, issued 16:05:18 | never | not revoked |
| `01a22e1f…` | 20:22:37 | generation 0, issued 20:22:37 | never | not revoked |

Both sign-ins were still valid at the Hub when the CLI gave them up.

- **Driver (Earth).** A failed connection was retried every 2 s, but an error from the sign-in returned from `main`.
- **SDK CLI grant.** Before sending a refresh token the CLI stored the grant without it, and restored it only for a
  request reqwest reported as a connect failure. Any other failure left the grant with no refresh token, though the
  Hub answers a spent refresh token presented again within its delivery window (`VEOVEO_REFRESH_DELIVERY_WINDOW_SECONDS`,
  5 s by default) with the same successor.
- **Hub.** An app-origin WebSocket opened with a bearer closed when that token expired, at most 15 minutes after the
  opening, and a program cannot give an open connection a new token: the Hub joins the connections byte for byte. The
  morning's swarm run joined 13 times in 2 h 04 min, 12 of them after a connection reset. How many were expiry and how
  many Hub restarts is not known: that Hub pod's logs went with it.

The renewal at 20:32:38 fell exactly ten minutes after the 20:22:37 login, at two thirds of the 15-minute token.

## Changes

| Where | Revision | What |
|---|---|---|
| VeoveoAI/veoveo-hub-sdk | `81fa9ca` | The grant keeps its refresh token until a successor replaces it or the Hub refuses it (an RFC 6749 error other than `server_error`), and then stores it without one. A request with no usable answer is sent again with the same refresh token after 0.2, 0.5 and 1 s, each attempt bounded to 3 s, inside the Hub's default delivery window. While a renewal gets no answer the bearer serves its held token as long as it is unexpired and tries again after 5 s. `renewal_sent_at` is gone from the grant. `crates/veoveo-hub-sdk-cli/DESIGN.md` says so |
| VeoveoAI/veoveo-hub | `07032f9` | A bearer issued in a refresh family keeps its WebSocket, and its streamed answer, for as long as the family, still re-admitted every five seconds (bearer unrevoked, family unrevoked and unexpired, person still allowed). A bearer in no family still ends with its token. The design states the consequence: a token taken from its program and used to open a connection keeps it until sign-out, revocation or the family's expiry, as a taken session cookie would |
| VeoveoAI/veoveo-mcp-earth | `808d743` | The driver stops only on Ctrl-C. It joins again at once when a connection ends; a failed join or a sign-in that gives no token is retried after a pause doubling from 1 s to 30 s, each failure told once with its UTC time; a 401 asks the sign-in for a renewed token. A driver that starts without a usable sign-in still stops at once, before sending anything. Earth pins the SDK `81fa9ca` |

The Hub cannot send a WebSocket close frame when it ends a connection, since it reads no frames; that part of the
proposal was dropped.

## Gates

| Gate | Mac | Box (Linux) |
|---|---|---|
| SDK `81fa9ca`, `docker build --target check .` | 394 passed, 3 skipped, 253 s | 394 passed, 3 skipped, 292 s |
| Hub `07032f9` | 568 passed, 3 skipped, 536 s | 568 passed, 3 skipped, 180 s |
| Earth `808d743` | 84 passed, 330 s | 84 passed, 76 s |

New and changed tests:

- **SDK `tests/sign_in.rs`.** Its fake authorization server now gives the same successor for a spent refresh token
  presented again within a delivery window, and revokes the family after it.
  - A lost answer is recovered by the first repeat (`rt-1` presented twice, one rotation, no replay).
  - A gateway answering 404 for a Hub that is down: the held token keeps serving, the grant keeps `rt-1`, no request
    is sent until the bearer's next try, and once the Hub is back the same `rt-1` renews.
  - A repeat after the delivery window is a replay: the fake revokes the family, and only then does the sign-in end
    and the grant drop its refresh token.
  - A refused renewal drops the refresh token.
  - An unreachable endpoint keeps it.
- **Hub `apps::tests::an_app_origin_carries_websockets_and_streams_only_while_the_person_is_admitted`.** A WebSocket
  opened with a 2-second bearer of the person's family still echoes 2.5 s later. It closes, with the session's, when
  the family is revoked. The server's places are now two.
- **Earth.** The pause schedule: 1, 2, 4, 8, 16, 30, 30 s.

**Counterfactual.** The Hub test with the Hub's previous `server_origin.rs` (`c98d7e8`), on the box: 567 passed,
and this test failed at `tests.rs:1403` with `UnexpectedEof` on the echo 2.5 s after the opening. The previous Hub closed
the connection when its 2-second token expired, so the test catches the old behavior.

**Startup.** The new driver, given the owner's grant file as the old CLI left it (no refresh token, an obsolete
`renewal_sent_at` field), exits before sending anything with: `the sign-in's access token has expired and the sign-in
holds no refresh token; run veoveo-hub-sdk-cli login`.

## Not proved

- Nothing here is deployed. The live Hub still closes a bearer's connection at its token's expiry until another session
  deploys `07032f9`.
- The new driver has not run against the live Hub. The owner's CLI sign-in was spent at 20:32:38 under the old SDK, so a
  new `login` comes first.
- The Hub's delivery window is its setting, not part of its metadata. The CLI's repeats fit the default of 5 s; a Hub
  configured shorter turns a lost answer into a replay, which ends the sign-in, as before this change.
- A request that reached the Hub, whose answer was lost and whose repeats all failed, still ends the sign-in at the next
  renewal, as a replay the Hub records (`refresh_token_replay`). Only this case remains, and the Hub decides it.
