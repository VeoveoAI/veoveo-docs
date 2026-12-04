# 2026-12-04: Earth draws shapes, on the ground and at their heights, and edits a scene with one Rhai tool

The owner asked for geographic shapes in Earth, with clamping to the ground from the start, a consistent API in which
Earth's existing Rhai is the one scripting interface instead of more tools, and `open_view` that only opens a view. Earth
`main` is `b7fa6f8` and is served by the factory. The design is in
[Earth's DESIGN.md](https://github.com/VeoveoAI/veoveo-mcp-earth/blob/main/crates/veoveo-mcp-earth/DESIGN.md): Shapes,
Editing A Scene, Earth's Rhai, Shapes On The Globe.

## What changed

| Revision | What |
|---|---|
| VeoveoAI/veoveo-mcp-earth `7b9df16` | A shape is GeoJSON's geometry (`LineString`, `MultiLineString`, `Polygon` with holes, `MultiPolygon`) or Earth's `Circle`, `absolute` or `clampToGround` (KML's names), or an area made a volume between `floor` and `ceiling`. A shape is an entity with `shape` instead of `model`, with no pose. `edit_scene` runs a Rhai script against a copy of a scene as the person who calls it and applies its changes together or not at all: `entities()`, `get`, `put`, `remove` and `lore(repository, branch, path)`, beside Earth's Rhai (`destination`, `bearing`, `distance`, `line`, `polygon`, `circle`, `volume`, `ground`, `geojson`), now one library in `earth-scene` that flights, cameras and edits share. An edit's entities belong to its person and outlive every connection. `open_view` takes a `scene` and no markers; the page's address carries no markers. The globe paints ground shapes on the tiles' surface; the camera keeps Bevy's depth prepass with FXAA instead of MSAA; models stay out of the prepass. Skills `fly-earth` (updated) and `draw-earth` (new) |
| VeoveoAI/veoveo-mcp-earth `b7fa6f8` | A ground shape's columns reach only as high as the tiles drawn over its footprint, not the horizon's coarse tiles |

`crates/earth-scene/tests/data/stockholm-county.geojson` is Natural Earth's Stockholm County (public domain, 1:10m
Admin 1 v5.1.2, source file SHA-256 `22d0e3ad…`, a `MultiPolygon` of 902 positions), the real dataset the shape reader,
the globe's geometry tests and the live check use. Its README names the source and digest.

## How the ground is painted, and why

Bevy 0.20.1's own decals do not fit, read in its source: clustered decals need bindless textures, which WebGPU lacks,
and forward decals are a flat quad that fades with distance from its plane. What Bevy does give is the depth prepass's
copy, which a material reads on WebGPU. Earth draws each triangle of a ground area, and each part of a ground line, as a
column standing on the ellipsoid along the rays from the Earth's centre; a column's back faces give one fragment per
pixel, which rebuilds the tiles' surface point from the prepass's depth and is painted only inside the column's planes,
each through the Earth's centre, so an edge follows its great circle at any length. Models take a material outside the
prepass, so the prepass holds the tiles alone and a model in front is not painted.

## Spike measurements

Owner's Chrome, Apple silicon Mac, 120 Hz display, 1600×900 CSS pixels at 2 device pixels (3200×1800), local globe
(`local_globe` with the installation's development Map Tiles key), 6 s of `requestAnimationFrame` intervals after the
tiles settle. Frame times in ms: median / p95 / max.

| View | Today's globe (MSAA 4) | Spike |
|---|---|---|
| Stockholm, 14 km, pitch −40 | 8.3 / 9.9 / 10.4 | 8.2 / 9.9 / 16.4 (prepass, FXAA) |
| Same, prepass with MSAA 4 | | 8.3 / 9.9 / 17.1; the fill darkens and the outlines break: the prepass's depth is read for one sample |
| Low oblique, 4 km, pitch −12 | 8.2 / 10.1 / 10.4 | 8.3 / 9.7 / 10.3 |
| Close-up, 900 m, pitch −35 | | 8.2 / 9.8 / 10.4 |
| 2.2 km, pitch −25, camera 100 m up | 8.3 / 9.9 / 10.4; FXAA alone 8.3 / 9.8 / 32.9; prepass + FXAA 8.3 / 9.8 / 10.4 | columns −500 to 9,000 m: 9.0 / 17.8 / 35.0; columns stretched to the tiles drawn: 8.3 / 9.1 / 9.3 |

Two cubes in a painted area, read from the screenshot: the one with a model's material stayed `255 255 118`, the one
with a plain `StandardMaterial` was painted `242 215 104`.

## Gates

| Gate | Mac | Box (Linux) |
|---|---|---|
| `docker build --target check .`, the tree of `7b9df16` (checked as `ff24923`, same tree) | 109 passed, 206 s | 109 passed, 66 s |
| The same, `b7fa6f8` | 110 passed, 179 s | 110 passed, 33 s |

New tests: earth-scene's shapes (every type read back, Stockholm County on the ground, refused as `absolute` without
heights and read as a volume, 16 refusals, the 1 MiB shape bound) and Earth's Rhai (both forms of the measures, every
builder, a `FeatureCollection` whose geometry passes as a shape); `edit_scene` (puts and removals read back, eight
failing edits leaving the scene unchanged, line and column, another person refused, the operations bound, Lore's byte
bound); scenes (an edit's entities outlive the connections, a whole-or-nothing edit, a shape refuses a pose, the 16 MiB
scene bound); an end-to-end test of `edit_scene` through the SDK's in-process Hub to WebSocket pages, one joined before
and one after every connection closed; the globe's geometry (columns, holes, a 400 km edge within 2 m of the surface,
absolute lines, areas, volumes, circles, footprints).

## Deployed

Before the publish, Earth's sandbox was stopped on another session's revision `0c265afe…` with "Admitted supervisor
generation terminated; fresh runtime required", serving nothing; another session had applied an installation change at
11:33 that day. Publishing `7b9df16` as Lore revision `73f6544a…` (96 files, each verified by size and SHA-256 before the
push and again from a fresh clone) started a fresh sandbox, which served it 471 s later.

From the owner's Computer, as the owner, through the Hub (`veoveo-hub-sdk-cli call`), three calls in 2.4 s:

- `earth__edit_scene` on `shapes-live`: put `SE-AB` (Stockholm County read with `lore()` from Earth's own repository as
  the owner, 18 polygons, on the ground), `arlanda-ctr` (a 9 km circle from −100 to 1,200 m), `route-a` (600–900 m),
  `old-town` (a ground area with a hole), `to-gothenburg` (a 400 km ground line) and `city-hall` (a point).
- A failing edit, a rename on line 3 and a point without a place on line 4: refused, "the script failed, and nothing
  changed: … (line 4, position 1)"; the rename did not apply.
- `earth__open_view` with the scene: its link names `scene=shapes-live`.

The owner's Chrome opened the link with no connection holding the scene: the edit's entities were there.

| View, live `73f6544a…` (3200×1800) | ms median / p95 / max |
|---|---|
| The link's view, 90 km, pitch −50 | 8.3 / 9.9 / 10.5 |
| Old Town, 1.4 km, pitch −50 | 8.3 / 9.9 / 32.2 |
| Arlanda, 24 km, pitch −14, measured in a new window | 8.3 / 9.1 / 9.4 |
| Route, 26 km, pitch −22, measured in a new window | 8.3 / 9.2 / 13.3 |
| Arlanda at 4800×2700, with and without the scene | 8.3 / 9.1 / 9.8 and 8.3 / 9.3 / 10.8 |

The same two oblique views measured later in one reused window read 16.1 / 17.4 and 8.8 / 17.3, and a view without the
scene measured first in that window 8.3 / 9.2. Measured each in a new window, as above, they match the views without the
scene. Chrome draws a window it no longer treats as in front at a lower rate, so a measurement here opens a new window per
view. `b7fa6f8` came from the first, misread numbers; it is kept because it only lowers columns, and the screenshots show
the county painted to its edges with it, but no measurement here shows a difference: this GPU has headroom at both
resolutions.

`b7fa6f8` was published as Lore revision `e8bec39b…` (96 files, verified the same way) and served 126 s later. The
restart had emptied the scene, as the design says; the same three calls, in 2.2 s, put the same six entities, refused the
same failing edit at line 4, position 1, and gave the same link. One new window per view, 3200×1800:

| View, live `e8bec39b…` | ms median / p95 / max |
|---|---|
| The link's view, 90 km, pitch −50 | 8.3 / 9.2 / 9.3 |
| Arlanda, 24 km, pitch −14 | 8.3 / 16.7 / 33.1 |
| Old Town, 1.4 km, pitch −50 | 8.3 / 9.2 / 16.6 |
| Route, 26 km, pitch −22 | 8.3 / 9.1 / 16.9 |

The screenshots show Stockholm County painted on the ground to its edges and not on the sea outside it, the Arlanda
volume's walls with their floor and ceiling outlined, the route at 600–900 m, Old Town's area and its hole painted over the
buildings, and City Hall still labelled "City Hall": the failing edit's rename did not apply.

## Not proved

- GPU time is not measured: every number above is the display's frame rate on one Apple silicon Mac. A weaker GPU, such
  as a client's, may show the columns' cost; the footprint bound of `b7fa6f8` is meant for it and is unmeasured.
- Only Chrome was checked; Safari and Firefox WebGPU were not.
- Scenes live in memory: an edit's entities are gone when the server restarts, as the design says; each publish restarts
  it.
- `ARCHITECTURE.md`'s Earth row still says Earth has a tool that opens a place; another agent's uncommitted edits are in
  that file, so this record does not change it.
- `open_view` refuses `markers` now: a caller that sends them gets an error.
- The globe's console shows a `DebandDither` warning about `Tonemapping::None`, not checked against the previous build.
