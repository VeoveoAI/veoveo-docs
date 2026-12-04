set -eu
ARCHIVE=/tmp/nexus-bevy-interaction-terrain-2026-12-03/nexus-d31379.tar
ROOT=/tmp/nexus-bevy-interaction-terrain-2026-12-03
SRC=$ROOT/source/nexus-d31379
TARGET=/home/rozgo/VeoveoAI-reference/target
ARTIFACTS=$ROOT/artifacts
mkdir -p "$ROOT/source" "$ARTIFACTS"
export PATH="$HOME/.cargo/bin:$HOME/.rustup/toolchains/stable-x86_64-unknown-linux-gnu/bin:$PATH"
export CARGO_TARGET_DIR="$TARGET"
export DISPLAY=:0
export XAUTHORITY=/run/user/1000/gdm/Xauthority
export XDG_RUNTIME_DIR=/run/user/1000
export VK_ICD_FILENAMES=/usr/share/vulkan/icd.d/nvidia_icd.json
printf 'START_UTC=%s\n' "$(date -u +%Y-%m-%dT%H:%M:%SZ)"
sha256sum "$ARCHIVE"
rm -rf "$SRC"
mkdir -p "$SRC"
tar -xf "$ARCHIVE" -C "$SRC" --strip-components=1
printf 'SOURCE_REVISION=d31379dadf9db3e9e52d7aa99ffa53d947ad1b8e\n'
sha256sum "$SRC/Cargo.lock"
printf 'RUSTC='; rustc --version
printf 'CARGO='; cargo --version
printf 'CARGO_GPU='; cargo-gpu --version
printf 'GPU='; nvidia-smi --query-gpu=name,uuid,pci.bus_id,driver_version --format=csv,noheader
printf 'DISPLAY=%s XAUTHORITY=%s VK_ICD=%s\n' "$DISPLAY" "$XAUTHORITY" "$VK_ICD_FILENAMES"
cd "$SRC"
/usr/bin/time -p cargo build --locked --release -p bevy_nexus3d --features gallery --example box-pile
BIN=$TARGET/release/examples/box-pile
cp "$BIN" "$ARTIFACTS/box-pile-d31379"
sha256sum "$BIN" "$ARTIFACTS/box-pile-d31379"
stat -c 'binary_bytes=%s' "$ARTIFACTS/box-pile-d31379"
strings "$ARTIFACTS/box-pile-d31379" | grep -E 'Nexus pick primitives|Nexus fixed-tick point spring|point spring' | head -12
printf 'END_UTC=%s\n' "$(date -u +%Y-%m-%dT%H:%M:%SZ)"
