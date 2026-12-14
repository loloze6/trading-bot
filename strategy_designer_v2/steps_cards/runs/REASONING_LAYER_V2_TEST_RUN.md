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

## The plan in autonomy (the operator, 2026-12-14 ~00:50 Paris: "when you are reaching a state that you consider good
enough please launch a run following the direction output. Then analyze it and identify improvements ... I will go off")
1. Read the build session's results against the objectives above; decide the adjustments that are standard (the rule
   above); have them applied and every case rerun; compare before and after.
2. "Good enough" (the designer's bar, fixed now): steps 1 and 4 reproducible on every case; step 2 inside its frame on
   every case and not generic; step 3 discriminating on most cases; no open defect that changes a direction's box or
   theme. Not required: the out-of-time rank beating chance (too few finds to show it).
3. Then merge the branch into the working branch (no loop runs on it), and launch one research run on the top direction
   of the live portfolio (`run_brief --theme ... --target-box ... --data-use 2`, a 30 USD budget, as the night's runs),
   in a session so a container restart does not kill it; its purpose and expected outcomes written before it starts.
4. Read the run (ideas, real, paying, the judge on any find) and step back: improvements to the layer or elsewhere in
   the workflow, each with its evidence; written here, nothing built without the operator's go except fixes of defects
   the run reveals.

## Adjustments decided (the designer, 2026-12-14 ~02:50 Paris, before any rerun; the session's results: its branch)
| # | The objective it fails | Change (general definition) | Why it is standard | Expected effect |
|---|---|---|---|---|
| A1 | step 2 not reproducible (5 of 14 pairs shared on the same facts); step 3 decides nothing (38 of 38 kept) | `hypothesis.md`: code checks room on all 48 (box, position) pairs first; the AI writes behaviour and information for the pairs with room | a small finite grid is enumerated, not sampled | the same facts give the same pairs every time; room keeps some pairs and refuses others on every case |
| A2 | room reads the falls as one block (fall 1 holds 7,104 of 7,241 coin-days) | `hypothesis.md`: each fall is one case; room in at least 3 of the 5 falls, for **both** room rules (hedge too, one rule) | P6, already a principle: one episode is one case | falling agitated long, rise without cost: room on v8 (4 of 5 falls); fewer hedge pairs where only fall 1 lost |
| A3 | the chance undefined with no find (out of time cannot run) | `reasoning_cycle.md`: overall rate (finds + 1) / (tried + 2) | Laplace's rule of succession | out of time ranks |
| A4 | 8 of 47 hypotheses kept out by an optional kind of information | `hypothesis.md`: `information` lists only the kinds needed | a field means one thing | "needs information" only when a needed kind is missing |
| A5 | 92 of 113 finds placed nowhere (rank almost flat: every box about 4 %) | `reasoning_cycle.md`: tries and finds placed by rule 1 (`combine.boxes_of`, where the book's record holds positions) | the portfolio creation's own placement: one place for each thing | most finds placed; chances and gains differ between boxes |
Not decided by the result of one case: A2 applies P6 to both rules, whatever it does to the night's success box.

## Results
(to come)
