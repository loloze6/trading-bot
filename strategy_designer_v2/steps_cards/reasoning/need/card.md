# Step card: the need (folder `need/`)

Status: designed with the operator, approved 2026-12-15; built 2026-12-16 night; **its metric replaced 2026-12-16 by
the rule below (the operator's review of the night, points 6 and 10: "find a !standard! way so that the reasoning
steps are generating the best metrics")**, unit-tested on the night's data (section 7). It replaces the need of
`../room/` (kept until the clean-up list). The step before is the why (`../why/card.md`); the step after is the how.

## 1. Objective
**What does the portfolio lack so that the cause the why found weighs less?** One metric that shows the cause is
reduced, its target (smaller), and its split by the parts the why stopped on. It says nothing of how.

## 2. Input
`why/<campaign>_run/chain.json` only. Since 2026-12-16 (the operator: "harmonize") the why computes the loss in the
worst falls once (`why/helper/chain.py`, `worst_falls_loss`: total, by kind of part, by fall, by strategy, by the coins
it named, by half) and the need reads it; the need no longer recomputes anything. Proof: on v8 (`v8coins_run`) the
need's and the direction's outputs are identical before and after the move.

## 3. Output
`need/<campaign>_run/need.json`, `need.md`: the sentence, the metric (total, by kind of part, by fall, by strategy),
the checks, the why's explanation kept beside (`explained by`); `validation.json` when the check of rule 5 is run.

## 4. The rule (standard: how the metric is chosen, for every chain)
1. **The unit and the cases of the why's level 1.** The metric is the loss carried by the term level 1 named (the
   side held, or the coins chosen), in points, on the days that bear on the objective: **the portfolio's worst falls**
   (the falls that set the size: the five deepest of the explore half, the why's rule 8). Its target: that loss
   smaller, an absolute reduction.
2. **Levels 2 and 3 explain, they are not the metric.** The exposure, the share kept and the gap say why the loss
   happens; they are kept beside, for the how. Why: a proxy can move while the loss does not (the night of 2026-12-16:
   the finds held a little less before market falls, the gap said "reduces", and they lost up to 14.6 % in a fall).
3. **Every split adds up** to the metric (by kind of part, by fall, by strategy); nothing filtered.
4. **Checked as the why:** each half, on its own five deepest falls.
5. **Validated before use** (`helper/validate.py`): on known cases (strategies whose effect on the portfolio is
   known), the strategies the metric says reduce the cause must help more often than the others, |t| >= 2 (two
   proportions: the workflow's "tells apart"); the metric it replaces is read on the same cases.
6. A why that stopped without a position term (costs, a hypothesis stop) gives no need, with its reason.

## 5. Why this rule and not a metric searched for
The why measured the cause in points (level 1); only that quantity, on the cases that set the objective, can show the
cause is reduced. The rule fixes where the metric comes from; the data only check it (rule 5), they do not choose it.

## 6. Logic
`helper/need.py`: `term_points`, `falls`, `measure`, `build`, `markdown`, `run`. `helper/validate.py`: `own_days`,
`metric_new`, `metric_old`, `two_proportions`, `table`. Tests: `../how/helper/test_need_how_box_theme.py`.

## 7. First run and unit test (2026-12-16, v8, the night's records)
**The need:** the side loses **73.0 points** over the 194 days of v8's five deepest falls of 2016-2021 (signals -45.5,
holding periods -27.7, trade gate +0.1); by fall -12.4 to -17.4; by strategy, 018-05.b1 -17.0 and 001-01 -13.8 first.
**Validation** (`v8_run/validation.json`; the known cases: the 137 paying register books not held in v8, each judged
added to v8 on 2016-2021, `runs/reasoning_e2e/d1_*.jsonl`):
| Metric | Says "reduces" | Of which help | Otherwise help | t | Passes |
|---|---|---|---|---|---|
| **new:** its side's points in v8's worst falls above 0 | 7 | 5 (71 %) | 14 of 130 (11 %) | 4.5 | yes |
| new, at least 0 (holding nothing counts) | 10 | 8 (80 %) | 11 of 127 (9 %) | 6.3 | yes |
| **old (the night's gap):** above 0 | 133 | 19 (14 %) | 0 of 4 | 0.8 | **no** |
**The night's finds:** 133-01.e1 -22.1, 133-02.e1 -10.4, 133-02.e2.e1 -22.1, 133-02.e2.e2 -31.2 points in the worst
falls: the new metric says none reduces the cause (the judge: none helps); the old gap said all four did (+0.008 to
+0.019).
**Limits:** the known cases' effect is the judge with the portfolio's weights (the marginal addition, the review's
point 7, is a later step); the window's judge is partly set by the same falls (its size); only 7 strategies on the
"reduces" side.
