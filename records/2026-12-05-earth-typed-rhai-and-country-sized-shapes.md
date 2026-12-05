# 2026-12-05: Earth's Rhai is typed, and a country-sized shape no longer crashes the globe

The owner judged the first `geojson()` (a JSON parser handing scripts maps) crippled, and asked that Rhai know Earth's
types instead of loose JSON wherever the types are known. Earth `main` is `2be894f` and is served by the factory. This
follows [the shapes record](2026-12-04-earth-shapes-on-the-ground-and-edit-scene.md). The design is
[Earth's DESIGN.md](https://github.com/VeoveoAI/veoveo-mcp-earth/blob/main/crates/veoveo-mcp-earth/DESIGN.md): Earth's
Rhai, Shapes, Editing A Scene, Cameras.

## What changed

| Revision | What |
|---|---|
| VeoveoAI/veoveo-mcp-earth `a2dadbc` | Every value Earth gives a script and every value a script gives back is one of Earth's types, registered with its fields and functions: `Position`, `Shape`, `Feature`, `Model`, `Pose`, `Entity`, and for cameras `Scene`, `SceneEntities`, `SeenEntity`, `Input`, `Drag` and `Camera`. Only an entity's `props` and a feature's `properties` stay maps. A field out of its bounds is refused where it is set, with the script's line. `geojson` reads any form of GeoJSON straight into `Feature`s (their numbers never pass through Rhai or Serde), splitting `MultiPoint` and `GeometryCollection`; `Point` is a shape, a dot and label; a shape's `problem` says why Earth would refuse it, so a script leaves a feature out instead of failing its edit; `simplify`, `combine`, `with_alt` and `slug`. The 80° bound holds for each part, not the whole shape. `edit_scene`'s `put`, `get` and `entities`, flights (`entities()`, `pose(id, t)`) and the four built-in cameras speak these types; a map is refused where an `Entity` is due. The `draw-earth` skill is typed, and a test runs every example in it |
| VeoveoAI/veoveo-mcp-earth `2be894f` | A shape too large for 10 km edges within 40,000 triangles and 20,000 parts is drawn with longer edges, halved across its longest edge, and its ground columns are raised by its chords' sag |

New fixtures, Natural Earth v5.1.2 (public domain), named with their sources and digests in
`crates/earth-scene/tests/data/README.md`: Fiji, Russia and Sweden at 1:110m, and the five Nordic capitals as points.

## The crash, and its fix

`a2dadbc` served at 00:12:27 UTC. The live check at 00:12:46 put Russia and Sweden on the ground in the test scene
`typed-live`; the owner's Chrome then showed "Loading the Earth…" and the console a wasm `RuntimeError: unreachable`,
then winit's "RefCell already borrowed". A plain view without a scene loaded clean. The cause: the globe cut every
triangle of an area into an n × n grid until no edge passed 10 km, so a triangle thousands of kilometres across became
millions of columns (Sweden at 1:110m about 380,000; Russia far more) and the allocation failed, which wasm reports as
`unreachable`. The grid had been there since `7b9df16`; no earlier scene held a shape that large. At 00:16:55 Russia and
Sweden were removed from `typed-live`, the only scene that held them, and its link loaded again.

`2be894f` gives each shape one edge length, 10 km or longer where 40,000 triangles and 20,000 parts require; halving
across the longest edge leaves triangles of about an eighth of the edge's square, which the length allows for. Measured in
the test: Fiji 1,386 columns, Russia 41,411 with chords sagging 67 m, Sweden 36,090, Stockholm County still 10 km edges;
each country builds in well under a second. Locally the three countries and the capitals drew without a panic at every
view, 8.2–8.3 ms median. `2be894f` served at 00:30:56 UTC.

## Gates

| Gate | Mac | Box (Linux) |
|---|---|---|
| `docker build --target check .`, the tree of `a2dadbc` (checked as `000bf71`, same tree) | 119 passed, 161 s | 119 passed, 41 s |
| The same, `2be894f` | 121 passed, 227 s | 121 passed, 25 s |

## Deployed

From the owner's Computer, as the owner, through the Hub, on `2be894f` (Lore `66d74fbd…`), three calls in 2.9 s:

- A typed `edit_scene` read three Natural Earth files from Earth's own repository with `lore()` and put ten entities: the
  five capitals as ground `Point`s with slugs for ids (`Reykjav-k`, `K-benhavn`), Fiji, Russia and Sweden on the ground,
  Stockholm County simplified at 100 m (902 to 771 positions, 19,807 to 16,947 bytes) and the Arlanda volume. No feature
  was left out; `get("SWE")` read back as an `Entity` whose shape is a `Polygon`.
- An edit renaming Sweden on line 3 and putting a map on line 4: "an Entity, not map (line 4, position 1)"; the rename
  did not apply.
- `open_view` with the scene.

| View, live `2be894f`, one new window each, 3200×1800 | ms median / p95 / max |
|---|---|
| The Nordic countries, 3,500 km | 8.3 / 9.2 / 9.5 |
| Fiji across the antimeridian, 1,200 km | 8.3 / 9.1 / 9.4 |
| Russia whole, 9,000 km | 8.3 / 9.1 / 9.3 |
| Stockholm, 160 km | 8.3 / 9.1 / 9.4 |

No error in the console. The screenshots show Sweden and Russia painted with the capitals labelled, both Fiji islands
painted across the antimeridian, Russia whole, and the simplified county with the Arlanda volume inside Sweden.

## Not proved

- `mount` was not checked in the browser: locally Lore answers 503, so no model, no mounts; its unit test covers it.
- The edge bound keeps a shape within about 41,000 columns, some tens of megabytes of vertex data; many such shapes in one
  scene add up, and a scene's 16 MiB of descriptions is the only bound on how many.
- Absolute shapes drawn with long edges sag below their altitudes by the same amount, 67 m for Russia.
- GPU time is not measured; Chrome alone.

## `fetch(url)` in place of `lore()`, and a skill that names no installation

The `draw-earth` skill's examples named Bioma's repository id, so they failed in any other installation, and the skill
explained Lore, another server's concern. The owner asked that the skill say only how to use Earth, and that files be
named by URL, the standard way, with what Earth may reach left to the Hub and OpenShell rather than refused by Earth.

| Revision | What |
|---|---|
| VeoveoAI/veoveo-mcp-earth `e9c5341` | `fetch(url)` replaces `lore()`: a GET of any `http` or `https` URL, its redirects followed, its body as text. A URL on the installation's Hub is sent with the caller's Hub token, exchanged for the person's forwarded token as for models, and its redirects are not followed, so the token reaches the Hub alone; a file in Lore is fetched by its Hub URL like any other. Earth adds no network rule and refuses no URL of its own; a refusal, an unreachable host or an unsuccessful answer comes back as the script's error with the status and the start of the answer. 30 s per fetch, 16 MiB per edit. The skill's examples fetch Natural Earth's public files; a test fails when the skill names a repository's id or `lore` |
| VeoveoAI/veoveo-mcp-earth `7574891` | The `fetch` tests install the TLS crypto provider themselves |

`e9c5341` reached `main` with two failing tests. The check failed on both machines (122 of 124: under the check's runner
each test is its own process, and the two new `fetch` tests built a client before any test had installed the crypto
provider, which passed locally in one process), and the command that pushed read the check's output without testing its
result. Nothing was published from it. `7574891` passed 124 of 124 on the Mac (155 s) and the box (29 s), and the push
now runs only when both report `check_exit=0`.

Live on `7574891` (Lore `c03b6262…`), as the owner through the Hub:

- `fetch` of Natural Earth's 1:110m populated places on `raw.githubusercontent.com` answered in full, 166,033 characters
  (Rhai counts characters; the file is 166,071 bytes): the installation's policy admits that host.
- `fetch` of `crates/earth-scene/tests/data/places-nordic.geojson` in Earth's Lore repository by its Hub URL, under the
  caller's profile `computer`, was read as the owner, and its five capitals were put on the ground; the owner's Chrome
  showed them labelled, 8.3 / 9.1 / 9.4 ms.
- `fetch("file:///etc/passwd")` was refused: "fetch takes an http or https URL".

The first run of that check failed to compile on the check's own script, which named a variable `public`, a reserved word
in Rhai.
