# 2026-12-05: veoveo.ai is published from veoveo-website

At the owner's request, veoveo.ai now serves the build of
[veoveo-website](https://github.com/VeoveoAI/veoveo-website) instead of the monolith's build of 2026-10-11 (PLAN
section 26). The site is the one already serving, with its GitHub links pointed at the VeoveoAI organization. The
whitepaper is version 3.0: it describes the current platform and the services still to be ported, and it reprints
to 30 pages. The design is the repository's [DESIGN.md](https://github.com/VeoveoAI/veoveo-website/blob/main/DESIGN.md).

## What was published

| Item | Value |
|---|---|
| Source | VeoveoAI/veoveo-website `d2b67aa`, clean tree, pushed |
| Tool | `npm run deploy` (`node build.mjs && wrangler deploy`), Wrangler 4.171.0, token from the environment |
| Worker | `veoveo-website`, its static assets from `dist/` (73 files, 73 MB, of which the PDF is 20,368,369 bytes) |
| Version before | `dc17f883-a3fc-476f-b897-d9c69747b8ef`, created 2026-10-11T03:16:35Z, the monolith's build |
| Version after | `36ee389a-86d9-4254-9c9c-48bbb1d1b1a4` |
| Upload | 20 files uploaded and 52 already present, 20.7 s; the Worker uploaded in 24.5 s; the deploy exited 0 after 27 s |

The script wrote its log unattended (started 01:11:20 UTC, done 01:13:06 UTC). Before the deploy,
`https://veoveo.ai/whitepaper/` read "Version 2.1 · September 2026". Afterwards it read "Version 3.0 · December 2026".

## Checks after the deploy

- **Served bytes.** At 01:12:05 UTC, all 72 files in `dist/` except `_headers` (the
  Worker's header rules, which it does not serve) were fetched from `https://veoveo.ai`. Redirects were followed, and
  all 72 matched the build by SHA-256, with none differing. The PDF in `dist/` is identical to the committed
  `whitepaper/veoveo-whitepaper.pdf`.
- **Status.** `/`, `/whitepaper/` and `/whitepaper/veoveo-whitepaper.pdf` answered 200 with `text/html`, `text/html`
  and `application/pdf`. `/whitepaper/images/platform-map.html` answered 307 to its extensionless path, which is the
  configured `auto-trailing-slash` handling. An unknown path answered 404 with the site's 404 page.
- **The owner's Chrome.** The checks used the workspace DevTools relay, in a tab of their own in a new window, closed
  afterwards.
  - The whitepaper was checked in light and dark at 1440×900 and at phone width (390×844, mobile).
  - In all three, none of the 18 images failed to load, and the page did not overflow horizontally.
  - Neither `Runtime.exceptionThrown` nor error-level `Log.entryAdded` reported anything.
  - The dark scheme loaded 14 dark figure variants.
  - At 1440 wide, the platform map loaded in its frame (`images/platform-map.html?theme=dark`, 1011 px tall) and the
    static map stayed hidden. At phone width, the frame had no source and the static map showed.
  - Screenshots of the cover, the map, sections 5, 6 and 13 were inspected.

## Boundaries

- The byte comparison ran over HTTPS from one host, through the Cloudflare edge that host reached. No other edge
  location was compared.
- The home page's links go to `https://github.com/VeoveoAI`, which listed 26 public repositories at the time.
  veoveo-website itself is still private.
- To roll back, run `npx wrangler rollback dc17f883-a3fc-476f-b897-d9c69747b8ef` from the repository.
