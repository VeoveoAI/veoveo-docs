# Pinned simulation definitions from MCP and Hub

Bioma's shared Open Court definition identifies Red as Unitree Go2 and Blue as Unitree Go2W. Alex's fork selects two Go2s and has its own arena preview. A project link now carries the repository, revision and scenario into the Simulation App. Opening a native scenario tool result uses the definition already returned to that caller. [Shared Open Court definition](https://veoveo.bioma.ai/apps/sim/runs?view=projects&repository=fe56854e227c8a2d4c0f3c98d24cda59&revision=2390f7b88f15b6962f23faa9f8ee7536953d1a7e9c024298b08d06eaa1cbda46&scenario=scenarios%2Ftag-go2-go2w.json) · [Alex's source definition](https://veoveo.bioma.ai/apps/sim/runs?view=projects&repository=55a164b326fc0d5b8c26158eb91a863c&revision=78b56fb7ccb4a6b24b7536859d10a258187f4a278a9d54191ab20faa4a01c148&scenario=scenarios%2Ftag-open-court-team.json)

GPT-6.1 Sol froze the viewer source on Git `5728fd93fd857c6efe7fb6f6dea09527746d4736`. GPT-6 Luna verified 86 viewer checks, the application build and Rust checks. Factory applied and served Lore revision `fb964a39e8f0f07171df896ec56fb749deccd76e0a09ac183b4cf6a8cfd61d1f` on deployment `01a2008c-04a9-7c70-831f-e06e1eef9b35`. The worker remained at digest `28b9a38ae1ee854bfc2d9ab05269633c6cf82bf4b50228d125448b07ff7af70c`.

GPT-6 Astra used each person's Computer, checked its principal and Computer identity, read the native Simulation App resource, then called `sim__inspect_scenario` with each exact source pin. Both users received the same 405,193-byte App, SHA-256 `2c3b3c726e4485a6644923659f58444348e66448d0d5196e02cad028d07ee4e7`. The probe used its actual result and URL functions in a JavaScript VM and verified that each successful result round-tripped the exact source. The hash of those functions was `972b82f8db5717db06f42e0e5ec0b289b9a8a4aa7e79eb49ecde9a73718ef3fa`.

| Caller | Scenario | Observed caller-authorized selections | Request time |
| --- | --- | --- | ---: |
| Alex | Shared mixed Open Court | Go2 and Go2W, nine governing files per selection, same 7,760-byte arena picture | 26.611 s |
| Alex | Alex's team fork | Two Go2 selections, nine files each, same 8,243-byte team picture | 13.634 s |
| Rozgo | Shared mixed Open Court, first request | Only one of the expected two selections. The original check stopped before logging its role or elapsed time. | Unmeasured |
| Rozgo | Shared mixed Open Court, fresh request | Go2 and Go2W, nine files each, same 7,760-byte picture, no notices | 18.420 s |
| Rozgo | Alex's team fork | Two Go2 selections, nine files each, private arena picture unavailable | 10.734 s |

The missing selection remains open. The server groups participant reads, gives each group 35 seconds, and returns one generic notice if a group errors or exceeds its deadline. The available evidence does not identify which condition occurred. The fresh read used the same caller and inputs. These checks measure native source access and the deployed URL contract. Opening this release in signed-in Chrome and verifying the project view visually remain outstanding.
