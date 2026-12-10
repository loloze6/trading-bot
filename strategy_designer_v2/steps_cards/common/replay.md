# Replay: one part of the workflow run again with one setting changed

(Shared definition. **Status: in force 2026-12-10** (the operator: "Yes, go, split in sessions"); built as
`reasoning/replay/`. Notion F of topic 72. Uses `change.md` (the judge, the band, the frame) and `hypothesis.md`.)

## Business objective, one question
**Would the portfolio be better if one rule of the workflow decided differently, measured on the decisions it already
made, before anyone changes the rule?**
Why: on 2026-12-10 the two campaigns wrote 9 hypotheses blaming a rule of the workflow (step 5 reads 2016-2026 as one
block; admission compares Sharpe, not return; the coin factors are stale; 16,172 coin-days have no regime label).
None could be checked: comparisons read results and the judge changes strategies, but nothing re-ran a rule. Checking
a rule changes nothing; adopting it is the operator's.

## What a replay is
**A replay is one part of the workflow run again, its code unchanged except one setting, on the inputs the live
version was built from, side by side with today's run; the portfolio the replayed part gives is then judged by the
judge's rule (`change.md`).**
- **Checking is not adopting.** A replay writes a result file; it changes no rule, no record, no portfolio, no
  shared code. Adopting a rule that helps stays the operator's (CLAUDE.md, shared code).
- **The part's own code runs**, called as it is (a function of the step), never a copy rewritten for the replay: a
  replay that differs from today's run must differ only by the setting. Proof: the replay at today's setting gives
  today's decisions exactly.

## The parts (a fixed list: the aspects of `hypothesis.md` that are rules of the workflow)
| Part | Aspect | What runs again | Its setting (examples) |
|---|---|---|---|
| **step5** | test | step 5's verdict of each idea (its saved measure, `05_verification/helper/make_verdict.py --measure`, no model call) | the windows it reads (from a date, to a date) |
| **admission** | judge | the portfolio's rules (`orchestration/combine/helper/combine.py`, `choose`: rules 1 to 5) | a rule's threshold; an added bar (e.g. return against holding in rising windows) |
| **sizing** | sizing | the coin factors and the correlation factor (`orchestration/combine/helper/sizing.py`) | the window they are measured on |
| **regime** | regime | the regime label (`common/regime.py`), then the admission it feeds | the history the label needs |

## The inputs
**The inputs the live version was built from, when they are on disk** (for step5 and admission: every book combine
read, so a replay sees what would enter as well as what would leave); otherwise the held strategies only, and the
result says so (`"inputs": "held only"`: it can show what leaves or is reweighted, never what enters).

## The result (one file, the same shape for every part)
```
{"replay": the spec, "inputs": "built from" | "held only",
 "decisions": [{"strategy", "today", "replayed"}],          # each input's decision by the part, today and replayed
 "check": {"today_reproduced": true|false},                 # the part at today's setting gives today's decisions
 "portfolio": {"weights": {...}} and/or {"coin_factors": {...}, "correlation_factor": x},   # per setting of the band
 "judge": the judge's rows (none, then one per setting), "verdict": "helps" | "does not help" | "no change",
 "decided_by", "seconds"}
```
**`no change`:** the portfolio the replayed rule gives is today's at every setting (no decision differs, or only decisions on inputs that are not held and cannot enter by this part alone): nothing to judge.

## The verdict (the judge's rule, `change.md`)
The portfolio the replayed part gives, at every setting of its band, against **the same part at today's setting, on
the same inputs and the same `chosen_on`** (its `today`; the live file when the part reproduces it), in the judge's
frame: **helps** when its return at the accepted fall is higher on all years and on the judge part. Why: a setting is
compared with its own rule at today's setting, never with a portfolio made under other rules or on other days (the
regime part, 2026-12-10: the live file was built under an older rule 2, so "today's setting" was already 11.8 points
below it). A strategy a replayed portfolio weights and the live book does not hold is joined from its records (as the
judge's `add`); when it has none, the result says `not judged` and names it.
- **The judge part starts after what the setting chose on.** A replay spec names `chosen_on` (the days the replayed
  rule reads to decide); the judge part is the days after it (`judge_from`). A rule that decides on 2022-2023 is judged
  from 2024. A rule that decides on the judge's own days cannot be judged: the result says `"verdict": "chosen on the
  judge part"`, and it needs a final test on unseen dates.
- **Today's own setting is the base, never a candidate:** when the band holds today's value, that row is shown and
  left out of the verdict (it equals the base by construction).
- **The band** (`change.md`): a length (a window, a history): ⅔, 1 and 3⁄2 of it; a share: one step either side on ⅓,
  ½, ⅔; a threshold on a standardized measure: ± a quarter of a standard deviation; a setting of none of these kinds
  (an added bar with no number): a band of one, said in `decided_by`.

## The spec (what plan_test writes, what the cycle runs)
`{"part": "step5|admission|sizing|regime", "portfolio": path or null, "setting": {...}, "setting_kind":
"length|share|threshold|none", "chosen_on": [start, end]}`, run by
`VENV reasoning/replay/helper/replay.py SPEC.json --out RESULT.json`.

## What a replay does not do
It does not change a rule, a record, a portfolio or shared code, run a new backtest, or call a model.

**Why this cannot leak:** a replay reads finished records and the part's own inputs; the replayed rule decides on
`chosen_on` and is judged on the days after it.
