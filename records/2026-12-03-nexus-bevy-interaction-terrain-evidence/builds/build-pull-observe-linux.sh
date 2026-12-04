#!/usr/bin/env bash
set -euo pipefail
source /home/rozgo/.cargo/env
BASE=/tmp/nexus-bevy-interaction-terrain-2026-12-03
mkdir -p "$BASE/pull-source/tree" "$BASE/pull-builds/artifacts"
tar -xf "$BASE/pull-source/source.tar" -C "$BASE/pull-source/tree"
SRC="$BASE/pull-source/tree"
OUT="$BASE/pull-builds"
export CARGO_TARGET_DIR=/home/rozgo/VeoveoAI-reference/target
export DISPLAY=:0 XAUTHORITY=/run/user/1000/gdm/Xauthority XDG_RUNTIME_DIR=/run/user/1000 VK_ICD_FILENAMES=/usr/share/vulkan/icd.d/nvidia_icd.json
rustc --version > "$OUT/pull-linux-build.log" 2>&1
cargo --version >> "$OUT/pull-linux-build.log" 2>&1
nvidia-smi --query-gpu=name,uuid,pci.bus_id,driver_version --format=csv,noheader >> "$OUT/pull-linux-build.log" 2>&1
cd "$SRC"
cargo build --locked --release -p bevy_nexus3d --features gallery --example box-pile >> "$OUT/pull-linux-build.log" 2>&1
cp "$CARGO_TARGET_DIR/release/examples/box-pile" "$OUT/artifacts/box-pile-pull-observe-linux"
sha256sum "$OUT/artifacts/box-pile-pull-observe-linux" > "$OUT/pull-linux-artifact.sha256"
stat -c 'bytes=%s' "$OUT/artifacts/box-pile-pull-observe-linux" >> "$OUT/pull-linux-build.log"
strings "$OUT/artifacts/box-pile-pull-observe-linux" | grep -m1 -E 'NEXUS_PULL_TRACE' >> "$OUT/pull-linux-build.log"
