#!/bin/zsh
set -u
ROOT=/tmp/nexus-bevy-mpm-2026-12-04
BIN=$ROOT/native-c46-official-preserved
OUT=$ROOT/native-legacy-c46-paced-retry
ACT=$ROOT/activate-own-window
mkdir -p "$OUT"
run_one() {
  local name="$1"; shift
  local exe="$1"; shift
  local ticks="$1"; shift
  local d="$OUT/$name"
  mkdir -p "$d"
  shasum -a 256 "$exe" > "$d/binary.sha256"
  "$exe" --deterministic false --probe-ticks "$ticks" --fixed-per-frame 1 --screenshot "$d/capture.png" > "$d/run.log" 2>&1 &
  local pid=$!
  printf '%s\n' "$pid" > "$d/pid"
  sleep 1
  "$ACT" "$pid" > "$d/window-activation.txt" 2>&1 || true
  wait "$pid"
  local rc=$?
  printf '%s\n' "$rc" > "$d/exit"
  echo "$name exit=$rc pid=$pid"
}
run_one dynamic-insertion "$BIN/dynamic-insertion" 1,2,3,999,1000
run_one sand-emitter "$BIN/sand-emitter" 1,11,21,1381,1391
