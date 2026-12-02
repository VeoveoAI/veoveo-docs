#!/bin/bash
set -u
root=/tmp/nexus-bevy-qualification-2026-12-02
repo=/Users/rozgo/VeoveoAI/nexus
summary=$root/checks-ninth-summary.txt
: > "$summary"
printf 'source_snapshot=%s\n' "$(shasum -a 256 "$root/source-snapshot-ninth-freeze.txt" | awk '{print $1}')" >> "$summary"
printf 'source_head=%s\nbranch=%s\nlock_sha256=%s\n' "$(git -C "$repo" rev-parse HEAD)" "$(git -C "$repo" branch --show-current)" "$(shasum -a 256 "$repo/Cargo.lock" | awk '{print $1}')" >> "$summary"
run(){
  name=$1; shift
  log=$root/checks-ninth-$name.log
  start_utc=$(date -u +%FT%TZ); start=$(date +%s)
  printf 'START %s %s\n' "$name" "$start_utc" >> "$summary"
  (cd "$repo" && "$@") > "$log" 2>&1
  rc=$?; end=$(date +%s); end_utc=$(date -u +%FT%TZ)
  printf 'END %s %s exit=%s elapsed_seconds=%s\nLOG %s\n' "$name" "$end_utc" "$rc" "$((end-start))" "$log" >> "$summary"
  if [ "$rc" -ne 0 ]; then printf 'FAILED_AT=%s\n' "$name" >> "$summary"; exit "$rc"; fi
}
run finalization-test cargo test --locked -p bevy_nexus3d --features reference --bin nexus-bevy-reference finalization_requires_final_draw_and_timestamp_tags
run adapter-lib-tests cargo test --locked -p bevy_nexus3d --features reference --lib
run native-check cargo check --locked -p bevy_nexus3d --features reference --all-targets
run wasm-check cargo check --locked -p bevy_nexus3d --features reference --bin nexus-bevy-reference --target wasm32-unknown-unknown
run fmt-check cargo fmt --all -- --check
run clippy cargo clippy --locked -p bevy_nexus3d --features reference --all-targets --no-deps -- --deny warnings
printf 'ALL_CHECKS_PASSED\n' >> "$summary"
