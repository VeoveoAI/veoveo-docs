#!/bin/zsh
set -u
out=/tmp/nexus-bevy-integration-audit-2026-12-03
src=$out/source
log=$out/seal-cost-probe.log
report=$out/seal-cost-probe.json
start=$(date +%s)
cd "$src" || exit 90
NEXUS_COST_REPORT="$report" CARGO_TARGET_DIR=/Users/rozgo/VeoveoAI/nexus/target CARGO_BUILD_JOBS=8 cargo test --locked --release -p bevy_nexus3d --features reference --lib audit_cost_probe::release_probe_fixed_post_update_cost_and_retiming -- --exact --nocapture >"$log" 2>&1
code=$?
printf '%s\n' "$code" > "$out/seal-cost-probe.exit"
printf '%s\n' "$(( $(date +%s) - start ))" > "$out/seal-cost-probe.elapsed-seconds"
exit "$code"
