#!/bin/bash
# commits part B's summaries after each record, only if nothing else changed in the repository (the shared records folder is never written)
cd "$(git -C "$(dirname "$0")" rev-parse --show-toplevel)" || exit 1
W=strategy_designer_v2/steps_cards/runs/study_1m/fast/whole
git add $W/B.csv $W/days/B
if git diff --cached --name-only | grep -v "^$W/"; then echo "something else is staged: no commit"; exit 1; fi
git diff --cached --quiet || git commit -qm "Work 19, part B: $(($(wc -l < $W/B.csv) - 1)) records made again

Co-Authored-By: Claude Opus 5.6 <noreply@anthropic.com>
Claude-Session: https://claude.ai/code/session_012maTgUgDVNa7xV32q9FwNG"
for i in 1 2 3; do git push -q -u origin study-1m-learning-20261223 2>/dev/null && break; sleep 10; done
