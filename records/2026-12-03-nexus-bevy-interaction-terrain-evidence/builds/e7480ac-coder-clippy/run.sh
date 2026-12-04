#!/bin/sh
set -u
export CARGO_TARGET_DIR=/private/tmp/nexus-bevy-rigid-expansion-2026-12-03/nexus-target-011ac
output=$1
cd /Users/rozgo/VeoveoAI/nexus || exit 1
git rev-parse HEAD > "$output/source.txt"
result=0
for package in bevy_nexus2d bevy_nexus3d; do
    start=$(date +%s)
    cargo clippy --locked -p "$package" --features gallery --all-targets --no-deps -- -D warnings > "$output/$package.log" 2>&1
    code=$?
    end=$(date +%s)
    printf '%s exit=%s elapsed=%ss\n' "$package" "$code" "$((end - start))" | tee -a "$output/summary.txt"
    if [ "$code" -ne 0 ]; then result=1; fi
done
exit "$result"
