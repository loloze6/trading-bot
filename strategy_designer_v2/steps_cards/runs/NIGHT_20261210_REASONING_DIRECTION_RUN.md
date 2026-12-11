# Night of 2026-12-10: does the reasoning layer give the research a direction that finds strategies?

(Written before any launch, the designer, 2026-12-11 ~00:40 Paris. The operator: "work in autonomy ... launching,
improving and testing the reasoning layer"; budget 200 USD of tokens, spent in full; "dispatch as much as you need".)

## The operator's frame for the night
- **R1** the layer's question: "how can we build a stronger portfolio?"; its outcome: proposals.
- **R2** it exists because the research's direction mechanism (step 7, `select_next`) is not deep enough.
- **R3** three levels: research loop, portfolio creation, direction (the layer).
- **R4** (2026-12-10, late): **the layer gives direction to the research workflow; it does not challenge the workflow's
  rules or the portfolio creation logic.** Its one output: research directions (briefs).
- Principles kept: stable traits of a strategy are some of the principles; no dead end, step back; a conclusion is
  checked twice before it is stated as a fact.
- **Standing rules** (the operator: "Yes. You can freely test"): (a) a check needing records not on disk re-runs the
  same backtest unchanged, proven by today's results reproduced; (b) a workflow rule may be computed with one setting
  changed, as a check only.
- **Success of a direction** (the operator: "yes"): at least one new strategy confirmed real (step 5) and paying
  (step 6) that the judge says makes the live portfolio stronger (`add`, return at the accepted fall higher on all
  years and from 2022, corrected frame).

## The plan
| Phase | What | Budget |
|---|---|---|
| C1 (now) | the direction the layer already wrote twice (first campaign H013, second H014: short the weakest coins while the market falls), run through `run_brief --data-use 2` | 35 USD research |
| A | the layer rebuilt to R1-R4 (one session): research directions only | ~15 USD |
| B | a third campaign on the rebuilt layer, 30 turns | ~25 USD |
| C2 | its top 3 directions, each through `run_brief --data-use 2`, side by side | 3 × 32 USD research |
| D | each real and paying strategy judged (`add`) on the live portfolio | code, no model |
Session costs come on top of the research budgets; all within 200 USD.

**Baseline** (no new spend): the night of 2026-12-08, three themed runs without the layer, 75 USD: 48 ideas tested,
3 real, 1 real and paying (`114-01.b1.e1`), 0 admitted (`runs/NIGHT_20261208_RUN.md`).

## Expected outcomes (written before)
1. **Success:** at least one direction gives a strategy real, paying, and that the judge says strengthens the portfolio.
2. **Real and paying, not strengthening:** the directions find effects the portfolio already has (as 2026-12-08).
3. **Nothing real and paying:** the directions, as written, do not lead the idea generation to such effects; read
   which aspect (the direction, the ideas, the test) for the morning.
Also read: real-and-paying per USD against the baseline (1 per 75 USD).

## Phase A (done 01:10 Paris)
The layer rebuilt to R1-R4 (session night20261210_layer_r4, merged at 13887d7554f): one output, research directions
(`common/direction.md`, "A research direction"), ranked by the size of the gap they target (`reasoning_cycle.md`);
test kinds comparison and pipeline; hypotheses only whose remedy is a direction (out-of-frame recorded, never tested);
the diagnosis set standard (all years, no date split). 3-turn check: 13 hypotheses, all in the frame, 0 rule or sizing
proposals; no direction yet (none supported in 3 turns). 194 tests pass.

## Phase B: the third campaign (expected outcomes written before launch, 01:12 Paris)
`cycle.py --campaign third_20261211 --turns 40 --budget 30`.
1. At least 3 research directions, each resting on measured evidence (a gap in points), ranked: phase C2 takes the top 3.
2. Fewer than 3: the campaign is continued (more turns) until 02:30 UTC, then C2 takes what exists, with the research
   budget shared among them.
3. None: step back on why (the layer's reading too strict, or no gap the evidence supports) before spending C2.
Also read: whether it finds on its own the portfolio's measured weak spots (falls, exposure moving with the market).

## Phase C launches (as the campaign wrote its directions, so each run has the night)
| Run | Direction (campaign third_20261211) | Evidence | Box | Budget | Launched (UTC) |
|---|---|---|---|---|---|
| c1 | the first two campaigns' H013/H014: short the weakest coins while the market falls | earlier campaigns | none | 35 | 23:41 |
| c2a | H007 (information): rises confirmed by heavy volume carry on | diagnosis (no tested parent); gap: rising calm long −20 against holding | none | 32 | 00:22 |
| c2b | H015 (regime): early in a sharp, short fall, a long position catches the rebound | its parent H003 rejected (corrected 2026-12-11: H015 refines it; the comparison tool cannot split by a fall's age) | falling agitated, long | 32 | 00:34 |
| c2c | H016 (market): in agitated falls the short drift grows with the holding (3 days and more) | its parent H004 open (corrected 2026-12-11) | falling agitated, short | 32 | 00:34 |
Not launched: H010 (choppy agitated long, no tested parent; a box the research already tried many times). **Finding
for the layer:** it does not read what the research already tried per box (the analysis's `direction.json`: tried,
confirmed, paying per kind), so it can point to boxes long tried without success.

## Phase B: result (campaign ended 01:5x Paris)
31 turns, 100 step calls, 32.00 USD (stopped on its 30 USD budget). **5 research directions**: H007 (volume confirms
rises, from the diagnosis), H010 (choppy agitated long, from the diagnosis), H015 (from H003, rejected), H016 (from
H004, open; parents' states corrected 2026-12-11), H033 (falling calm short: slow market drifts down continue, from H005, supported). Outcome 1 (at least
3) met. **Defect found:** every direction says "size not measured": read_test writes no gap in points, so the ranking
falls back to the hypothesis id; the launches above were chosen by evidence (a supported parent) and the box history,
not by the ranking. H033 not launched (the night's budget). Report: `reasoning/cycle/third_20261211_run/report.md`.

## Mid-night check (04:30 Paris) and one decision
| Run | Ideas finished | Real (step 5) | Paying (step 6) | Spent |
|---|---|---|---|---|
| c1 (short weakest in falls) | 7 | 0 | 0 of 7 | ~9 USD |
| c2a (volume confirms rises) | 4 | 1 (+2.86) | 4 of 4 | ~6 USD |
| c2b (early sharp falls, long rebound) | 6 | 0 (2 inconclusive) | 0 of 6 | ~8 USD |
| c2c (multi-day shorts in agitated falls) | 4 | 1 (the wrong way, −3.10) | 0 of 4 | ~3 USD |
**Decision (the operator: "if mid-night you see that results are not usable, feel free to step back"):** c1 stopped
after its idea in progress (its results kept); its remaining ~25 USD moved to c2a (budget 32 → 57), the one direction
with a real and paying strategy, so its follow-ups can be explored. c2b and c2c go on (their directions rest on a
supported parent; still early). The short side, on 2026-12-08 and tonight, has not paid so far.

**c1, final** (stopped 03:42 Paris, branch `night20261210_c1_run` ccb4c2725f5): 11 ideas, 10 backtested; step 5:
0 confirmed, 1 inconclusive, 5 no effect, 3 not observable, 1 mismatch; step 6: 0 of 10 paying; 19.98 USD (components
step 6.60: 4 components built on its branch). Defects for the morning: (1) on a resume after a container restart,
`run_brief --theme` wrote a second brief (123) on the same theme (the card says a resumed call makes no model call for
steps 1 and 2); (2) a step 5 "mismatch"; (3) one idea still lacks a component after the components step.

## Phase D (first answer, 06:30 Paris; session night20261210_phase_d)
c2a's two real and paying strategies, added to the live portfolio (judge `add`, corrected frame):
| | v8 | + 122-01 | + 122-03.e3 |
|---|---|---|---|
| return at the accepted fall, all years / from 2022 | 46.72 / 26.24 % | 45.74 / 24.03 % | 45.60 / 25.33 % |
| Calmar all / from 2022 | 2.712 / 1.523 | 2.693 / 1.415 | 2.627 / 1.460 |
Both: does not help. **Outcome 2** (real and paying, not strengthening) so far.

**Step back.** The direction aimed at "the portfolio earns less than holding in rising markets"; the research found
long strategies that earn in rises; the portfolio is already long-heavy and they fall with what it holds
(`STRATEGY_TRAITS_RUN.md`). Beating holding in a box is the wrong gap for a portfolio judged on return per unit of
fall. **Change launched (session night20261210_layer_gap):** the layer's gap = where the portfolio's falls come from
and what it lacks there; directions target strategies that earn when the portfolio loses or move apart from it; the
ranking defect and the run_brief resume defect fixed. Then a short campaign on it before the report.

**Phase D, final** (branch `night20261210_phase_d`, 4d434c1bb7f; `runs/night20261210_phase_d.md`): merged c2a's
state (0 conflicts), register rebuilt (456 books), a version built (v22, the same 17 strategies as v21): **neither
strategy admitted: both left out by rule 4, related to the held 001-01 high-RSI trend continuation** (correlation 0.78
over 2,905 days and 0.72 over 1,748, bar 0.6). The portfolio's own rules and the judge agree: they repeat a bet the
portfolio holds. The direction did not know what the portfolio already holds in that box: the gap fix (session
night20261210_layer_gap) adds "move apart from what it holds".

## Phase E: the gap fixed, and a fourth campaign (expected outcomes written before launch, 06:50 Paris)
Merged `night20261210_layer_gap` (1b4cf8ec249): the gap = where the portfolio's falls come from (`common/portfolio_gap.md`,
proposed); on live v8 the largest loss state is **rising calm**, lost in 5 of the 5 deepest falls, **on the long side**
(−22.63 points; short +0.26): the night's first direction named the right state and the wrong side. Directions now
target the side that earns while the held side loses, or moves apart from what is held; the gap size is written by
code; run_brief resumes a theme with its brief (fix, tested).
**Fourth campaign** `fourth_20261211`, 15 turns, 15 USD. Expected: (1) its top directions target the portfolio's loss
states on the other side (e.g. rising calm short) or apart from what it holds, each with a gap size in points; (2)
otherwise, read why (diagnosis, prompts) for the report. Its top direction, if any, goes to one research run
(30 USD) that continues during the day.

**Fourth campaign** stopped after 2 turns on a defect: `challenge` kept its own copy of the comparison vocabulary,
without the new measure `points` and split `box` (fixed: it reads the comparison tool's own lists; 27 tests pass); resumed.
Its two first directions, gap measured by code: H001 **rising calm, short** (24.38 points), H002 choppy calm, short
(17.82). **c3** launched on H001 (30 USD, 06:53 Paris), continuing during the day. **c2a stopped** (its strategies
repeat a held bet; the money goes to the corrected direction).

**c2a final** (stopped 07:00 Paris, 20.38 USD): 16 ideas tested, 4 real and paying, all "heavy volume in rises".
**Phase D on all four** (branch `night20261210_phase_d`, 3ae4784f538; version v23 built, same 17 strategies): none
admitted, all by rule 4, related to the held 001-01 (correlation 0.72 to 0.89); the judge: none helps (127-03.e1 the
near miss: 47.74 % against 46.72 % on all years, but 25.55 % against 26.24 % from 2022).

## Results (the morning report, 09:00 Paris)
**Expected outcome 1 met: a direction of the layer gave a strategy real, paying, and that the judge says makes the
live portfolio stronger:** `122-02.d1_concentrated-fall-of-real-size` (run c2b, direction H015 "early in a sharp fall,
a long position catches the rebound", box falling agitated long). Judge `add` on live v8 (corrected frame):
| | v8 | + 122-02.d1 (weight 0.125) |
|---|---|---|
| return at the accepted fall, all years / from 2022 | 46.72 / 26.24 % | **48.86 / 27.49 %** |
| Calmar all / from 2022 | 2.712 / 1.523 | **2.865 / 1.612** |
| worst fall | 17.23 % | 17.05 % |
| Sharpe all / from 2022 | 2.204 / 1.475 | 2.217 / 1.485 |
It trades 2.5 % of the held coin-days. **Admitted by the portfolio's own rules** (phase D, branch
`night20261210_phase_d` 9fbec04ef8c, register rebuilt over 461 books): v24 (148 candidates) holds v23's 17 strategies,
weights unchanged, plus `122-02.d1` at weight 0.111 in the box falling agitated long; Sharpe 2.006 (v23 1.986), +58.5 %
a year (v23 +57.3 %). `036-01.g1.b1` is left out by rule 4, related to `122-02.d1` itself (correlation 0.74 over 1,191
days, bar 0.6): the same bet, found second. The judge's `add` gave the same figures before and after the rebuild.
Not yet: its unseen test (the dates no fold covers), its final test on the final coins, the full test suites on the
merged branch (the merge ran with `--no-tests`; the built components' 154 tests passed). Nothing changes for the live bot.

| Run (direction) | Research USD | Ideas to a verdict | Real | Paying | Real and paying | Strengthens (judge) |
|---|---|---|---|---|---|---|
| c1 (short weakest in falls; earlier campaigns) | 19.98 | 10 | 0 | 0 | 0 | |
| c2a (volume confirms rises, H007) | 20.38 | 16 | 4 | 15 | 4 | 0 of 4 (rule 4: all repeat the held 001-01) |
| **c2b (early sharp falls, long rebound, H015)** | 32.80 | 24 | 3 | 4 | **2** | **1 of 2** |
| c2c (multi-day shorts in agitated falls, H016) | 32.11 | 33 | 2 (both from other runs) | 0 | 0 | none to judge; H016's own 5 ideas: 3 inconclusive, 2 no effect |
| c3 (rising calm short, fixed layer H001) | 31.54 | 21 | 5 (all one line, 098-02 thin-volume high-close fade) | 0 | 0 | none to judge; ended 13:12 Paris |
**Real and paying per USD:** 6 in about 113 USD of research (1 per 19 USD) against the 2026-12-08 baseline (1 per 75
USD, 0 strengthening). **Strengthening:** 1.
**Reasoning cost:** campaigns 39.5 USD (r4check 2.10, third 32.00, fourth 5.43). The sessions' own model use is not
in these figures.

**What the night showed about the layer.**
1. (Corrected 2026-12-11: H015's parent H003 was rejected, not supported.) The strengthening strategy came from a
   direction the layer could not test itself (H015, a refinement of a rejected claim); the diagnosis-only direction
   (c2a's H007) gave real and paying strategies that repeat a held bet.
2. The gap must be where the portfolio's falls come from, not "beating holding in a box" (fixed, phase E): on v8 the
   largest loss state is rising calm, on the long side; the night's first direction named that state on the wrong side.
3. The short side paid nothing in three runs (c1, c2c, and 2026-12-08's r01).

**Defects found and their state.**
| Defect | State |
|---|---|
| directions ranked "size not measured" (read_test wrote no gap) | fixed (gap written by code, phase E) |
| `run_brief --theme` on a resume wrote a new brief each time | fixed (phase E, tested) |
| `challenge` kept its own copy of the comparison vocabulary | fixed (reads the tool's lists) |
| containers restart when a session is idle, killing detached processes | worked around (runs as session tasks, restarted at checks); a note for `research_loop` |
| the layer does not read what the research already tried per box | open |
| a direction does not know which bets the portfolio already holds | partly fixed (the gap reads how held strategies move with the portfolio) |

**c3, final** (branch `night20261210_c3_run` dc034a5a41d, 05:58 to 12:12 UTC): 21 ideas in its box; step 5: 5 confirmed (t +2.22 to +2.83, all one line of follow-ups, a short fade of thin-volume, high-close days in calm rises), 5 inconclusive, 11 no effect; step 6: 0 of 21 paying (each confirmed one fails Sharpe, Sharpe minus holding's, lowest Sharpe one window out, and Calmar). Components: 3 built on its branch (2.54 USD). The fixed gap's top direction found a real short effect that does not pay.

## Step back (2026-12-11, after the night; measured from the five runs' journals and files)
**A correction.** The night's directions were not resting on supported tests: H015's parent H003 was rejected (holding
beat its usual day in 5 of 10 windows), H016's parent H004 open. No direction run tonight had been tested by the layer;
the research run was its test.

**Where the research money went** (five runs, 118.5 USD; turns, distinct real-and-paying strategies):
| Source of the tested idea | Turns | USD (steps 3-7) | Real and paying |
|---|---|---|---|
| the direction's own brief and the follow-ups of its ideas | 71 | ~79 (with steps 1-2 and components) | 5 (c2a 4, c2b `122-02.d1`) |
| ideas waiting in the box from earlier runs (`loop` takes them when the brief's are used up) | 40 | 39.8 | 0 directly; 1 follow-up (`036-01.g1.b1`, repeats `122-02.d1`, rule 4) |
c2c: 23 of its 36 turns were earlier runs' ideas; c2b 12 of 30; c3 5 of 12.

**Step 7, by line** (all five runs): 57.2 USD, about half the research money.
| Line | USD | Ideas written | Tested | Real and paying |
|---|---|---|---|---|
| 7.c (after "no effect") | 23.98 | ~105 | 1 | 0 |
| 7.g (patterns; already called only when its idea would come next) | 17.73 | ~93 | 12 | 0 |
| 7.b (after "inconclusive") | 6.93 | ~63 | 23 | 1 |
| 7.e (paying, not confirmed) | 6.61 | 18 | 15 | 3 |
| 7.d (confirmed, not paying) | 0.77 | 15 | 3 | 1 (`122-02.d1`) |
| step 2 (a brief's ideas) | - | 92 | 42 | 1 |
("Written" counts the idea files in the runs' folders, copies of taken ideas included.)

**The layer.**
1. The gap as fixed mid-night (where the portfolio's falls come from) ranks the box of the night's one success,
   falling agitated, **last** (0.09 points; rising calm 24.11). `122-02.d1` helps by adding return (+2.1 points a year)
   in a box the portfolio barely trades (2.5 % of coin-days), its worst fall nearly unchanged (17.23 to 17.05 %). The
   judge rewards both ways (less fall, or more return at the same fall); the gap counts only the first. One case.
2. The ranking is by box: two directions in one box tie (fourth campaign: H001 and H013, both 24.38).
3. Cost: the third campaign spent 28.9 of its 32 USD reading and challenging tests (1.03 USD a turn; one turn 5.8 USD);
   the fourth 0.30 USD a turn. Not investigated.
4. Still open: the layer does not read what the research already tried per box.

**Also seen.** `122-02.d1` on the common record (25 coins) misses step 6's Calmar bar (0.63, bar 0.75; 0.88 on the
run's 12 coins); the portfolio's rules admitted it. Its unseen test is not run.
