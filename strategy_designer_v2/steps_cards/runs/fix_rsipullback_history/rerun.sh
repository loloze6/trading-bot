#!/bin/bash
# Fix of RSIPullbackComponent (2026-12-04): the register books that use the class, rerun by the code tree TREE
# (step 4, step 5 with the book's recorded measure.py: no model call, step 6) into DEST. Run once on the base commit's
# worktree and once on the fix; compare with compare.py. Nothing is written in the steps' folders.
# Run: rerun.sh TREE DEST VENV_PYTHON
set -u
TREE=$1; DEST=$2; PY=$3
S=$TREE/strategy_designer_v2/steps_cards
R=/home/user/trading-bot/strategy_designer_v2/steps_cards   # the recorded verdicts (their measure.py)
mkdir -p $DEST
while read run plan; do
  id=$(basename $plan .md)
  $PY $S/04_backtest/helper/run_backtest.py $S/03_test_plan/$plan --python $PY --out-root $DEST/backtests > $DEST/$id.step4.log 2>&1
  $PY $S/05_verification/helper/make_verdict.py $S/03_test_plan/$plan --python $PY --records-root $DEST/backtests \
      --verdicts-dir $DEST/verdicts --measure $R/05_verification/$run/verdicts/$id/measure.py > $DEST/$id.step5.log 2>&1
  $PY $S/06_profitability/helper/check_profitability.py $DEST/backtests/$id --checks-dir $DEST/checks > $DEST/$id.step6.log 2>&1
  echo "done $run $id"
done <<'LIST'
paying_rerun_run validation_run/plans/001-01_rsi-high-extreme-reversal.a1_rsi-high-reversal-wider-sample.c1_high-rsi-trend-continuation_1d.md
paying_rerun_run validation_run/plans/001-01_rsi-high-extreme-reversal.a1_rsi-high-reversal-wider-sample.c1_high-rsi-uptrend-continuation_1d.md
paying_rerun_run hold_paying_run/plans/010-03_rsi-above-streak-continuation.e1_rsi-side-predicts-next-week_1d.md
retest_1h_run retest_1h_run/plans/001-01_rsi-high-extreme-reversal.a1_rsi-high-reversal-wider-sample.c1_high-rsi-trend-continuation_1h.md
retest_1h_run retest_1h_run/plans/001-01_rsi-high-extreme-reversal.a1_rsi-high-reversal-wider-sample.c1_high-rsi-uptrend-continuation_1h.md
retest_1h_run retest_1h_run/plans/010-03_rsi-above-streak-continuation.e1_rsi-side-predicts-next-week_1h.md
LIST
