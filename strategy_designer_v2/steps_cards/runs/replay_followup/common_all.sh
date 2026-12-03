#!/bin/sh
# REPLAY_FOLLOWUP part 3: the common record (orchestration/common_record, unchanged) of each confirmed and paying idea
# (confirmed.txt), one after another (each uses every core); an idea whose result exists is skipped by the helper.
# usage: common_all.sh VENV_PYTHON LOG_DIR
cd "$(dirname "$0")/../.."
for k in $(cat runs/replay_followup/confirmed.txt); do
  run="replay_${k%%__*}"; id="${k#*__}"
  [ -f "orchestration/common_record/$run/$id.json" ] && continue
  start=$(date +%s)
  "$1" orchestration/common_record/helper/common_record.py "03_test_plan/$run/plans/$id.md" --run "$run" --python "$1" > "$2/$k.log" 2>&1
  echo "$k: exit $? in $(( $(date +%s) - start )) s" >> "$2/progress.txt"
done
echo done >> "$2/progress.txt"
