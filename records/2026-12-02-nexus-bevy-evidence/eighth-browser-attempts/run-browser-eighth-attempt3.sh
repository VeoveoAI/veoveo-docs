#!/bin/bash
set -u
root=/tmp/nexus-bevy-qualification-2026-12-02
log=$root/browser-eighth-full-ui-run-attempt3.log
start=$(date -u +%FT%TZ)
printf 'START %s\nscript_sha256=%s\n' "$start" "$(shasum -a 256 "$root/browser-eighth-full-ui.mjs" | awk '{print $1}')" > "$log"
node "$root/browser-eighth-full-ui.mjs" >> "$log" 2>&1
rc=$?
printf 'END %s exit=%s\n' "$(date -u +%FT%TZ)" "$rc" >> "$log"
printf 'exit=%s\n' "$rc" > "$root/browser-eighth-full-ui-exit-attempt3.txt"
exit "$rc"
