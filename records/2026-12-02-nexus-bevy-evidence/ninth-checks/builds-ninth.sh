#!/bin/bash
set -u
repo=/Users/rozgo/VeoveoAI/nexus
out=/tmp/nexus-bevy-qualification-2026-12-02
summary=$out/builds-ninth-summary.txt
: > "$summary"
printf 'source_snapshot=%s\nsource_head=%s\nbranch=%s\nlock_sha256=%s\n' "$(shasum -a 256 "$out/source-snapshot-ninth-freeze.txt" | awk '{print $1}')" "$(git -C "$repo" rev-parse HEAD)" "$(git -C "$repo" branch --show-current)" "$(shasum -a 256 "$repo/Cargo.lock" | awk '{print $1}')" >> "$summary"
run(){
 local name="$1";shift;local start end rc
 start=$(date -u +%FT%TZ);printf 'START %s %s\n' "$name" "$start" >> "$summary"
 (cd "$repo" && "$@") > "$out/builds-ninth-$name.log" 2>&1
 rc=$?;end=$(date -u +%FT%TZ);printf 'END %s %s exit=%s\nLOG %s\n' "$name" "$end" "$rc" "$out/builds-ninth-$name.log" >> "$summary"
 if [ "$rc" -ne 0 ]; then printf 'FAILED_AT=%s\n' "$name" >> "$summary";return "$rc";fi
}
run native cargo build --locked --release -p bevy_nexus3d --features reference --bin nexus-bevy-reference || exit $?
native="$repo/target/release/nexus-bevy-reference"
printf '\nNATIVE ARTIFACT\n' >> "$summary";stat -f '%N %z bytes' "$native" >> "$summary";shasum -a 256 "$native" >> "$summary"
run wasm cargo build --locked --release -p bevy_nexus3d --features reference --bin nexus-bevy-reference --target wasm32-unknown-unknown --message-format=json-render-diagnostics || exit $?
wasm="$repo/target/wasm32-unknown-unknown/release/nexus-bevy-reference.wasm"
printf '\nWASM ARTIFACT\n' >> "$summary";stat -f '%N %z bytes' "$wasm" >> "$summary";shasum -a 256 "$wasm" >> "$summary"
python3 - "$out/builds-ninth-wasm.log" "$summary" <<'PY'
import json,sys
for line in open(sys.argv[1]):
 try:m=json.loads(line)
 except:continue
 if m.get('reason')=='build-script-executed' and 'nexus_rbd3d' in m.get('package_id','') and '/target/wasm32-unknown-unknown/release/build/nexus_rbd3d/' in m.get('out_dir',''):
  with open(sys.argv[2],'a') as f:f.write(f"nexus_rbd3d_package={m.get('package_id')}\nnexus_rbd3d_out_dir={m.get('out_dir')}\nshader_spirv_dir={m.get('out_dir')}/shaders-spirv\n")
PY
printf '\nLOG IDENTITIES\n' >> "$summary"
for f in "$out"/builds-ninth-*.log;do [ -f "$f" ]&&{ stat -f '%N %z bytes' "$f";shasum -a 256 "$f";};done >> "$summary"
printf 'ALL_BUILDS_PASSED\n' >> "$summary"
cat "$summary"
