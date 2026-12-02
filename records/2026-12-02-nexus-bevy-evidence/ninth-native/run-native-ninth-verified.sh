#!/bin/bash
set -u
root=/tmp/nexus-bevy-qualification-2026-12-02
log=$root/native-probes-ninth-verified-run.log
printf 'START %s\nscript_sha256=%s\n' "$(date -u +%FT%TZ)" "$(shasum -a 256 "$root/native-probes-ninth.py" | awk '{print $1}')" > "$log"
NEXUS_PROBE_SUFFIX=ninth-verified python3 "$root/native-probes-ninth.py" >> "$log" 2>&1
rc=$?
printf 'END %s exit=%s\n' "$(date -u +%FT%TZ)" "$rc" >> "$log"
printf 'exit=%s\n' "$rc" > "$root/native-probes-ninth-verified-exit.txt"
exit "$rc"
