#!/bin/bash
set -u
root=/tmp/nexus-bevy-qualification-2026-12-02
log=$root/browser-ninth-full-ui-run.log
printf 'START %s\nscript_sha256=%s\n' "$(date -u +%FT%TZ)" "$(shasum -a 256 "$root/browser-ninth-full-ui.mjs" | awk '{print $1}')" > "$log"
node "$root/browser-ninth-full-ui.mjs" >> "$log" 2>&1
rc=$?
printf 'END %s exit=%s\n' "$(date -u +%FT%TZ)" "$rc" >> "$log"
printf 'exit=%s\n' "$rc" > "$root/browser-ninth-full-ui-exit.txt"
exit "$rc"
