# Reasoning layer v2: each step tested against its objective, on several portfolio versions

(Written before any result, the designer, 2026-12-14 ~00:45 Paris. The operator: "test it on possibly several test
case - portfolio versions? Look at each step and see if it reaches its own objective or note adjustment. Then apply
adjustments and see if results improved. Remember that adjustment MUST be standard, not patching results.")
Build and first tests: session on branch `reasoning_layer_v2` (steps 2 to 4 of `common/hypothesis.md` and
`common/reasoning_cycle.md`, decided 2026-12-13).

## Purpose
Know, step by step, whether the layer's four steps reach their own objective on more than one portfolio, before any
research money follows its directions.

## Test cases (portfolio versions)
| Case | Why |
|---|---|
| live v8 (24 coins) | the portfolio the layer is for today |
| v24 (v23's 17 + 122-02.d1) | the same portfolio with the night's find: the room and the rank should move where the find sits |
| v14 and v21 (17 strategies each) | other compositions of the same generation |
| v6 (11 strategies, the older generation) | a different portfolio, to show the steps are not fitted to v8 |
| **out of time**: v8 with the research history cut at v8's date | the ranking uses only what was known then; read where later research found strategies that strengthen the portfolio |
A version the steps cannot run on (no sized portfolio file, no records) is reported with the reason, not forced.
**Why this can't leak:** the out-of-time case reads only tries and finds dated before the version; every room rule
reads the version's own records.

## Each step's objective, and what shows it is reached (fixed before)
| Step | Objective | Reached when |
|---|---|---|
| 1 Diagnosis | the version's facts, the same each time | a rerun gives identical facts, on every case |
| 2 Write hypotheses | strategies the portfolio lacks, each with one position and a full address, drawn from this portfolio's facts | every hypothesis in the frame; no two share (box, position); every fact it cites exists in the facts; the hypotheses differ between versions whose facts differ (not generic) |
| 3 Room | keep only positions the portfolio leaves room for | verdicts recomputed by hand agree; it keeps some and rejects some (a filter that keeps all or none on every case decides nothing); the night's success box (falling agitated, long, rise without cost) has room on v8 |
| 4 Rank | order the directions by expected gain | the same seed gives the same order; out of time: the boxes where later research found a strengthening strategy rank in the upper half more often than not (a weak test: report the counts) |

## Expected outcomes (before)
1. Steps 1 and 4's reproducibility hold on every case.
2. Step 2 meets its frame checks; the risk: hypotheses look the same across versions (generic), or cite facts loosely.
3. Step 3 discriminates (some kept, some rejected) on most cases.
4. Out of time, the rank is not better than chance (too few finds): reported as such, not as a failure of the rule.

## Adjustments: the rule
An adjustment is a change to a general definition (`common/`), justified by the step's objective it fails, the same
for every case, written with its expected effect before the rerun; never a number or a case-specific rule made to
pass one case. Proof: all cases rerun, before and after, compared.

## Results
(to come)
