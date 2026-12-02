#!/bin/bash
set -euo pipefail
root=/tmp/nexus-bevy-qualification-2026-12-02
repo=/Users/rozgo/VeoveoAI/nexus
out=$root/site-ninth
mkdir -p "$out"
start=$(date -u +%FT%TZ)
wasm-bindgen --target web --no-typescript --out-name nexus_bevy_reference --out-dir "$out" "$repo/target/wasm32-unknown-unknown/release/nexus-bevy-reference.wasm"
cp "$repo/crates/bevy_nexus3d/web/index.html" "$out/index.html"
end=$(date -u +%FT%TZ)
{
  printf 'start=%s\nend=%s\nsource_head=%s\nsource_snapshot_sha256=%s\n' "$start" "$end" "$(git -C "$repo" rev-parse HEAD)" "$(shasum -a 256 "$root/source-snapshot-ninth-freeze.txt" | awk '{print $1}')"
  printf 'wasm_bindgen=%s\nwasm_source_sha256=%s\n' "$(wasm-bindgen --version)" "$(shasum -a 256 "$repo/target/wasm32-unknown-unknown/release/nexus-bevy-reference.wasm" | awk '{print $1}')"
  for f in "$out"/*; do stat -f '%N %z bytes' "$f"; shasum -a 256 "$f"; done
} > "$root/package-ninth-wasm-summary.txt"
