#!/bin/bash
# PINNED_PYTHON_BUILD, proof (b): step 6 on a fixed run (make_fixed_run.py: 035-01's stored idea, plan and verdict, a
# hand-made record of the shape that showed the fault), started deliberately with the system python3, in three scratch
# worktrees:
#   old = the commit before step 6's pandas fix (e5770f99362^), as it was: no check; its step 6 differs under pandas 3.0.5
#   new = the same commit + this build (the check in every helper)
#   cur = this branch (step 6 fixed + the check)
# In each, every step 7 line is set inactive (no model call); steps 3, 4, 5 of the fixed run are stored, so run_idea skips
# them and runs step 6. The reference: step 6 of the old commit under the pinned venv, by hand.
#   bash proof_b.sh SCRATCH VENV_PYTHON      (SCRATCH holds the worktrees w_old, w_new, w_cur)
S=$1; VENV=$2; SYS=$(command -v python3); HERE=$(cd "$(dirname "$0")" && pwd)
RUN=pinned_proof_run; RID=035-01_falling-agitated-scaled-fall-rebound_1d; SC=strategy_designer_v2/steps_cards
REC=04_backtest/$RUN/backtests/$RID
echo "system python3: $SYS, pandas $($SYS -c 'import pandas; print(pandas.__version__)'); venv: $VENV, pandas $($VENV -c 'import pandas; print(pandas.__version__)')"
show() { python3 -c "import json,sys; d=json.load(open(sys.argv[1])); m={x['label']:x['value'] for x in d['measures']}; print(f\"{d['status']}; Sharpe {m['Sharpe']:.3f}, Calmar {m['Calmar']:.3f}, lowest Sharpe one window out {m['Lowest Sharpe, one window left out']:.3f}\")" "$1"; }
same() { for f in result.json check.md; do cmp -s "$S/ref/$RID/$f" "$1/$f" && echo "    $f: identical to the reference" || echo "    $f: DIFFERS from the reference"; done; }
prep() { cd $S/w_$1/$SC || exit 1
  for y in 07?_*/helper/line.yaml; do grep -q "^active:" $y && sed -i 's/^active:.*/active: false/' $y || echo "active: false" >> $y; done
  rm -rf 02_ideation/$RUN 01_brief/$RUN orchestration/run_idea/$RUN; $VENV $HERE/make_fixed_run.py . > /dev/null; }
prep old; rm -rf $S/ref; $VENV 06_profitability/helper/check_profitability.py $REC --checks-dir $S/ref > /dev/null
echo "reference (old step 6, pinned venv, by hand): $(show $S/ref/$RID/result.json)"
for W in old new cur; do
  prep $W
  echo; echo "== $W: step 6 by hand, system python3"
  rm -rf $S/b_$W; $SYS 06_profitability/helper/check_profitability.py $REC --checks-dir $S/b_$W > $S/b_$W.log 2>&1
  echo "  exit $?; $(tail -1 $S/b_$W.log | cut -c1-160)"
  if [ -f $S/b_$W/$RID/result.json ]; then echo "  result: $(show $S/b_$W/$RID/result.json)"; same $S/b_$W/$RID; else echo "  no check written (folder $( [ -e $S/b_$W ] && echo exists || echo absent))"; fi
  echo "== $W: run_idea, started as CLAUDE.md writes it: python3 ... --python VENV"
  $SYS orchestration/run_idea/helper/run_idea.py 02_ideation/night7_chopreversal_run/ideas/${RID%_1d}.md --run $RUN --python $VENV \
      --brief 01_brief/night7_chopreversal_run/briefs/035_falling-agitated-fall-rebound.md > $S/run_idea_$W.log 2>&1
  echo "  exit $?; $(tail -1 $S/run_idea_$W.log | cut -c1-200)"
  C=06_profitability/$RUN/checks/$RID
  if [ -f $C/result.json ]; then echo "  result: $(show $C/result.json)"; same $C; else echo "  no check written"; fi
done
