"""Audit the upstream MPM registry, Cargo entries and the packaged gallery."""

import argparse
import json
import re
import subprocess
import tomllib
from collections import Counter
from html.parser import HTMLParser
from pathlib import Path

UPSTREAM = "523fe683f1a173b607bde9c219efc8a55f13127b"
DUPLICATE_PLANAR = {"sand", "sand-emitter", "cantilever-beam", "elastic-cut"}
OLD_ROUTES = {
    "box-pile", "compound-colliders", "compound-colliders-2d", "dam-break",
    "dynamic-insertion", "dynamic-insertion-2d", "joint-lattice", "joints",
    "multibody-pendulum", "polyline", "prismatic-joints", "pyramid", "sand-emitter", "trimesh",
}


class Index(HTMLParser):
    def __init__(self):
        super().__init__()
        self.section = None
        self.routes = {}

    def handle_starttag(self, tag, attributes):
        attrs = dict(attributes)
        if tag == "section":
            self.section = attrs.get("aria-labelledby")
        if tag == "a" and self.section and attrs.get("href", "").endswith("/"):
            self.routes.setdefault(self.section, []).append(attrs["href"].rstrip("/"))

    def handle_endtag(self, tag):
        if tag == "section":
            self.section = None


def audit(repo, package):
    catalog = Index()
    catalog.feed((package / "index.html").read_text())
    all_routes = [route for section in catalog.routes.values() for route in section]
    if any(n != 1 for n in Counter(all_routes).values()):
        raise ValueError("duplicate gallery link")
    registry = []
    standalone = set()
    for dim in (2, 3):
        index_path = f"crates/examples{dim}d/all_examples{dim}.rs"
        source = subprocess.check_output(["git", "-C", repo, "show", f"{UPSTREAM}:{index_path}"], text=True)
        adapter = repo / f"crates/bevy_nexus{dim}d"
        examples = {entry["name"]: entry["path"] for entry in tomllib.loads((adapter / "Cargo.toml").read_text())["example"]}
        for title, module in re.findall(r'^\s*"([^"]+)"\s*=>\s*Mpm\s*:\s*(\w+)', source, re.M):
            slug = title.lower().replace(" ", "-")
            if dim == 2 and slug in DUPLICATE_PLANAR:
                slug += "-2d"
            assert (adapter / examples[slug]).is_file(), slug
            assert (package / slug / "index.html").is_file(), slug
            registry.append({"upstream_module": module, "title": title, "dimension": dim, "route": slug})
        standalone.update(n for n in examples if n in all_routes)
    mpm = {row["route"] for row in registry}
    assert mpm == set(catalog.routes["mpm"]), "MPM subsection differs from active registry"
    assert set(all_routes) == mpm | OLD_ROUTES == standalone, "missing or extra gallery/Cargo route"
    for route in all_routes:
        assert (package / route / "index.html").is_file(), route
    wasm = list(package.rglob("*.wasm"))
    files = [p for p in package.rglob("*") if p.is_file()]
    return {
        "upstream": UPSTREAM, "source": subprocess.check_output(["git", "-C", repo, "rev-parse", "HEAD"], text=True).strip(),
        "registered_mpm": registry, "gallery_routes": len(all_routes), "preserved_existing_routes": len(OLD_ROUTES),
        "wasm_count": len(wasm), "wasm_bytes": sum(p.stat().st_size for p in wasm),
        "all_files": len(files), "total_bytes": sum(p.stat().st_size for p in files),
    }


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("repo", type=Path)
    parser.add_argument("package", type=Path)
    options = parser.parse_args()
    print(json.dumps(audit(options.repo, options.package), indent=2))
