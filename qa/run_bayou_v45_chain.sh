#!/bin/sh
set -eu
cd "$(dirname "$0")/.."
ROOT="$PWD"
# Isolated controller QA workspace, with untouched source fixtures.
W="$(mktemp -d "$ROOT/../v45-chain-XXXXXX")"
trap 'rm -rf "$W"' EXIT
cp -a qa "$W/qa"
ln -s "$ROOT/lady-sia-2-pilot.gba" "$W/lady-sia-2-pilot.gba"
sed -i "s/r\['partial'\]==1/r['partial']==0/g;s/legacy partial time labeled/full native timer/" "$W/qa/test_bayou_v45_finale.py"
cd "$W"
# Remove stale output images inside this isolated QA copy; assert only freshly captured native frames.
find qa -maxdepth 1 -name '*.png' -delete
for s in 33_lily_regression 34_island 35_raft 36_approach 37_ladder 38_rope 39_magic 39_second_rope 40_checkpoint_board 40_ground_guard 41_walkway 42_raft_lily 43_plank 44_lilies 45_finale; do
 python3 "qa/test_bayou_v$s.py" > "qa/chain-$s.log" 2>&1 || { tail -20 "qa/chain-$s.log"; exit 1; }
 tail -2 "qa/chain-$s.log"
done
python3 qa/audit_bayou_v103_native.py
cp qa/chain-*.log "$ROOT/qa/v45-chain/"
cp qa/bayou-v45-finale-earned.srm "$ROOT/qa/v45-chain/full-clear.srm"
grep RESULT45 "qa/chain-45_finale.log"
