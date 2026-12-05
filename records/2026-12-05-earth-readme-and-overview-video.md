# 2026-12-05: Earth's README shows what Earth does, and its overview video covers shapes and datasets

The owner found Earth's README poor on visuals and its description poor, asked for screenshots and syntax-highlighted
Rhai showing what Earth can do, with the tiles named as 3D tiles and not by their vendor, and for the overview video in
the README as Axionomy has its own; and to update the video if needed. Earth `main` is `d22745c`, served as Lore
`540e4443…`. This follows [the typed Rhai record](2026-12-05-earth-typed-rhai-and-country-sized-shapes.md).

## What changed

| Revision | What |
|---|---|
| VeoveoAI/veoveo-mcp-earth `8d3cca4` | The README: what Earth does, a heading picture and a gallery of six, all screenshots of the deployed globe (`assets/readme/*.webp`, 101 to 373 KB each), one edit script drawing an airspace, a route and an area with a hole, a script drawing Natural Earth's Nordic places from a public URL, the reference flight (`flights/circle.rhai`) and the `follow` camera, quoted verbatim; the MCP tools and skills; the crates. A test (`every_example_in_the_readme_runs_and_quotes_its_file`) runs the README's edit scripts against a fake fetch and asserts the two quoted files match the repository and that no vendor is named. The server's instructions, tool and App descriptions and doc comments name the tiles and the place search by what they are |
| VeoveoAI/veoveo-mcp-earth `d22745c` | The README plays the overview video: a GitHub attachment URL in angle brackets and a `<sub>` caption, as Axionomy's README does |
| GitHub repository description | Was "Earth: Google Photorealistic 3D Tiles in a WebGPU globe on the server's app origin, for people and their agents"; now "A 3D globe for people and their agents: fly over 3D tiles in the browser, and fill it with live scenes, shapes and datasets written in typed Rhai" |

The README still names `GOOGLE_MAPS_API_KEY` in its local run command: it is the environment variable the local example
reads, named as "your own key for the tiles source".

## The video

An fframes project (fframes 1.4.2, Skia on Metal), kept with its footage and recorder in
`~/Movies/earth-mcp/project/`. It plays the first cut (`earth-mcp-overview-first-cut.mp4`, 78 s) as rendered up to
69.53 s, where its Rhai panel began, then three new shots of 7 s with captions in the first cut's style, and a 9 s
closing panel with an excerpt of `flights/swarm.rhai` and an `earth__edit_scene` script (the README's airspace and a
`geojson(fetch(…))` loop over countries).

| Shot | Scene, view | Caption |
|---|---|---|
| Airspace | `readme-air` with the swarm driver, 38 km out, turning about the centre | Shapes in the air: the airspace from the ground to 1,200 m and the route climbing to it |
| Ground | `readme-ground`, 1.7 km over Old Town, orbiting | Painted on the ground: an area with a hole, a ring and a line, over streets and roofs |
| Data | `readme-data`, 2,800 km out, the globe spun | Datasets by URL: Natural Earth's Nordic countries and capitals, fetched by one script |

The shots are screencasts of the deployed globe in the owner's Chrome through the DevTools relay, one new window per
take, encoded at their real timing. Each shot starts 0.5 s into the camera move the recorder logged (`loaded` at
28.361, 28.186 and 28.179 s). The first takes' moves (1 to 1.5 px per 50 ms) turned the view only 15 to 25° in 20 s
and read as stills; they were recorded again at 2.2 to 3.6 px per step, about 30° in 10 s. Recorded at real speed rather
than sped up, because the airspace shot holds live aircraft. `inspect` found no problems; `inspect --pops` reports 57
single-frame changes in the airspace and data shots, which are imagery tiles sharpening under the moving camera.

| Output | Bytes | Picture | SHA-256 (first 16) |
|---|---|---|---|
| `~/Movies/earth-mcp/earth-mcp-overview.mp4`, CRF 18 | 153,395,082 | 1920×1080, 2,943 frames, 98.1 s | `c7dc12426517bb2a` |
| `~/Movies/earth-mcp/earth-mcp-overview-github.mp4`, 720p, CRF 34, `slower` | 9,509,904 | 1280×720, 2,943 frames, 98.1 s | `372401a964908ad0` |

## The attachment

GitHub's new-issue editor makes its file input only when "Paste, drop, or click to add files" is clicked, so the upload
script (`project/recorder/upload.mjs`) clicks it with a real mouse event, intercepts the chooser
(`Page.setInterceptFileChooserDialog`), gives it the file, waits for the link, empties the body and closes the window;
no issue was created. A 1080p copy of 31,205,086 bytes was refused about 1 s after it started, the body reading
`<!-- Failed to upload … -->` with no message shown; the 9,509,904-byte copy uploaded in 4 s. That the refusal is
GitHub's 10 MB video limit for this account is an inference from those two results. The repository page renders the
attachment as a 1280×720, 98.1 s player, and the README's seven images load.

## Gates

`d22745c`, `docker build --target check .`: the Mac 155 s and the box 31 s, `check_exit=0`, 125 of 125 tests on each.
Pushed by `gate-and-push.sh`.

## Deployed

Published to Lore through the owner's Computer, `c03b6262…` to `540e4443…` (106 files, 3,986,293 bytes, Git
`d22745c`). Earth stopped at 02:21:47 UTC and served `540e4443` 64 s later. The showcase driver rejoined 64.3 s after
it was dropped. The restart emptied the scenes; at 02:23 UTC one edit put the showcase back, 15 entities with Norway as
`NOR` on the first pass, 31 in the scene with the driver's 16 aircraft. The `readme-*` scenes were left empty and their
driver stopped.

## Not proved

- The video was judged on contact sheets and full frames, not watched end to end by the owner.
- Whether GitHub refused the 31 MB copy for its size or for some other reason: no message was shown.
