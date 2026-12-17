# The reasoning layer end to end: why, need, how, box, theme, a research run, the check (night of 2026-12-16)

(Written before the build, the designer, 2026-12-16 ~01:30 Paris. The operator, 2026-12-15 evening: "propose a design
for remaining steps that we will review together tomorrow. Consider the same remarks i gave you on the previous steps.
Then perform the steps you proposed 1 to 6. Do not change the approved steps but you can identify and list potential
improvements on what you have observed. Your objective: make the reasoning workflow successfully finding a direction
that have led to a major portfolio improvement after his run in the research workflow"; "You have the budget you want
for that".)

## Morning summary (the designer, 2026-12-16 ~07:45 Paris; the two runs still running, their final counts follow)
**Objective not reached: no direction has yet led to a portfolio improvement.** What happened, in order:
| Step | Result |
|---|---|
| The chain on v8 (and v14, v21, v24) | why → need → how → box → theme ran end to end, the same logic on every version; box **rising calm** everywhere |
| Two research runs (rising calm long / short, 40 USD each) | long: by 06:10 UTC 13 ideas, **4 real and paying**, all on the theme (volume by day direction); short: 18 ideas, 0 profitable enough |
| The check on the live v8 | **none of the 4 helps** (the judge: -0.56 to -2.43 points a year); combine admits none (3 related to the held 001-01, 1 not confirmed on its common record) |
| The step back | (1) the judge's verdict follows the worst fall at the factors; (2) v8's size is set by the 2025-07 → 2026-05 fall, outside the layer's window; (3) in the layer's own window the finds hurt badly (-4.8 to -19.3 points a year): not an out-of-sample failure; (4) **the need's number (the exposure gap, all days or in the falls) did not tell helping additions from the others; the find's own result in the portfolio's deepest falls did, on all five cases** |
**What it means for the layer's design (for the review):** the why is right about the cause (long when the market falls),
but the need turned it into a measure (the exposure gap) that does not decide what the portfolio gains. What decides
is the size, set by the portfolio's deepest falls: a new strategy helps when it does not lose in them. The how and the
theme followed the need faithfully, the research found strategies of the asked shape, and those lost in the very
falls that set the size.
**Decisions for the operator** (the improvements, section "Improvements" below): the need's target (D1), the layer's
window against the fall that sets the size (D2), a research that tests the portfolio's need (D3).

## The vision (kept in view all night)
The reasoning layer answers one question: **what's next: the next brief and its box, so that the research runs find a
stronger portfolio** (stronger = a higher yearly return at the accepted fall). It gives direction only; it never
changes the held strategies or the portfolio's rules. Its chain, each step a separate design from logic:
**fact → why → need → how → box → theme**, then the research workflow, then **the check**.

| Step | Question | State tonight |
|---|---|---|
| fact | the portfolio's days, in the frame that sets its size | built (`why/helper/decisions.py`, the frame) |
| why | why does the portfolio lose money? (a chain of measured because, down to an element of the design) | approved and built 2026-12-15 |
| need | what does the portfolio lack so that the cause weighs less? (one number, split by the parts the why stopped on) | approved 2026-12-15; built tonight |
| how | what shape must a new strategy have to widen the need's number? (each because turned the other way) | approved 2026-12-15; built tonight |
| box | where should the research search? | **designed tonight (below), for the operator's review** |
| theme | the words run_brief is given | **designed tonight (below), for the operator's review** |
| check | did the find make the portfolio stronger, and for the reason the chain gave? | **designed tonight (below), for the operator's review** |
| ranking | which direction first, when there are several | postponed (the operator, 2026-12-15) |

## The plan (the operator's steps 1 to 6)
1. **Build** need and how (cards, code, tests) in `reasoning/need/` and `reasoning/how/`, as approved, nothing changed.
   The old `room/` stays until the clean-up list.
2. **Run** them on v8 (the live portfolio), then v14, v21, v24; look at each step by hand against its question and
   the vision; write what is seen.
3. **Box and theme:** build as designed below (provisional, for the review), run them on the four versions.
4. **Research runs** on v8's direction(s) through `run_brief --theme ... --target-box ... --data-use 2`, each in its own
   cloud session (container restarts), its own branch; read the results through steps 5 to 7.
5. **The check** of every real and paying find: the judge's `add` on the live v8 (return at the accepted fall), the
   why chain rerun with the find added (did the need's number widen?), combine's admission (rules 2 and 4).
6. **Report** here: results, what each step showed, the improvements seen (listed, none applied to approved steps).

## Design proposed for the remaining steps (for the operator's review; applied tonight as provisional)

### The box
**Business definition.** We have, from the why, the cause (the portfolio is long when the market falls), from the
need its number (the gap: exposure before rises minus before falls) and from the how the shape (lower exposure before
falls; a long that steps aside or a short that leans in). The research run searches one box (a regime and a side,
`common/target_box.md`). **The box is where the cause sits: the market regime in which the portfolio's side loses most
in the market's falls, with each side the how leaves open.**
- **One quantity, split that adds up** (approved rule 10's spirit): level 1's loss from the side held in the costly
  moves, split by each coin-day's regime at the previous close (the regime contract's daily calculation,
  `combine/helper/boxes.daily_regimes`, the same as the portfolio's boxes); every regime listed with its loss, its
  exposure before falls and before rises and its gap; "unknown" (no regime that day) listed, never chosen (no run can
  aim at it).
- **The regime:** the one with the largest loss. Checked as the why checks (rules 8 and 9): in the falls that set the
  size and on each half; the reading says whether it stays first.
- **The side:** the how leaves the side open (both shapes widen the gap), so the box step gives **both boxes of that
  regime** (long, short). Choosing between them is the ranking's job (postponed); tonight both are run.
- **Why not the regime with the smallest gap, or the largest exposure:** the loss is the cause in its own unit
  (points), and it is where a find most reduces the falls that set the size; the exposure and the gap are shown beside.
- **What it does not do:** choose by a past find's result, or by how often research succeeded in a box (ranking).

### The theme
**Business definition.** The theme is the run's question, in plain words, written by code from the how's lines and the
box (no model call): the situation (the box's regime and side), what the new strategy must do (each how line, its
measure), what it must not read (the held components, approved rule 5), what stays open (the signal, its information).
It names no indicator, rule or threshold (approved rule 3). The run's step 1 writes the brief from it, as today.

### The check
**Business definition.** A direction succeeded when its run found a strategy that makes the portfolio stronger, for the
reason the chain gave. Three readings, in this order:
1. **Stronger:** the judge's `add` of the find on the live v8 (`reasoning/judge`): the return at the accepted fall
   higher on all years and on the judge part (`common/change.md`, the rule in force). This is the objective.
2. **For the reason given:** the why chain rerun on v8 with the find added: the need's number (the gap and its t)
   wider. A find that is stronger without widening the gap is a success of the run, not of the chain.
3. **Admitted:** combine's rules 2 and 4 on its common record (not related to a held strategy above 0.6).
**"Major"** (fixed now, before any result): the judge says it helps, and the return at the accepted fall on all years
rises by at least 5 points a year (v8 today: about 77 % a year at a 20 % fall; the night of 2026-12-10's finds moved it
by less than 3). Below 5: a gain, not major.
*Corrected ~01:50 Paris, before any research result: the base figure above was combine's frame; in the judge's frame
v8 makes 44.5 % a year at the accepted fall on all years (26.5 % on the judge part). For scale, measured then: adding
103-02 (v14's addition) helps, +0.38 points a year (+0.63 on the judge part); adding 047-01 does not (-0.39). The
threshold of 5 points is kept as written: it is about 13 times the last addition that helped.*

## Expected outcomes (before)
1. need, how, box and theme run on the four versions with the same logic; the how's lines on v14, v21 and v24 follow
   their own chains (holding periods weigh more there: 54 % on v21).
2. v8's box: **rising calm** (measured before the build, to design the box step: the side lost -93.6 points there in
   the market's falls, first in all days and in the falls that set the size (-34.6); rising agitated -82.7, "unknown"
   -82.4; totals -334.2 as the why). Both sides run.
3. Research runs: **the short side most likely finds nothing real and paying** (over all past records short ideas
   paid 24 of 503 times, 0 of 116 outside a falling regime); the long side has a better chance, but a find that
   passes steps 5 and 6 is itself rare (the night of 2026-12-14: 0 of 26).
4. A major improvement (as fixed above): possible, not likely in one night. If it does not happen, the reading says
   which step of the chain or of the research is the cause, word by word of the objective (a dead end means step
   back, never a conclusion).

## Results
(Filled during the night.)

### Launch (2026-12-16 00:31 UTC, 01:31 Paris)
The chain on v8 (`reasoning/{why,need,how,box,theme}/v8_run/`) gave the boxes **rising calm, long** and **rising calm,
short** (both sides: the how leaves the side open). Two research runs, each in its own cloud session from commit
`99d7a724ba8`, 40 USD each (the operator: "You have the budget you want"; 40 rather than 30 so that each run has
room for more of its own ideas after the ones taken from other runs):
| Run | Session | Branch | Theme |
|---|---|---|---|
| v8_risingcalmlong_run | session_012maTgVvTWvWBgsmmfDWz7N | `v8_risingcalmlong_run` | `reasoning/theme/v8_run/rising-calm-long.theme.txt` |
| v8_risingcalmshort_run | session_012maTgYCuJ1Xq6uZbqmAFtL | `v8_risingcalmshort_run` | `reasoning/theme/v8_run/rising-calm-short.theme.txt` |

### Each step, looked at by hand on the four versions (2026-12-16 ~02:30 Paris)
Built: `reasoning/need/`, `how/`, `box/`, `theme/` (cards, helpers; 10 tests pass with the why's 12). Run on v8, v14,
v21, v24 (`<step>/<v>_run/`).

| Step | Its question | What it gave | Against the question and the vision |
|---|---|---|---|
| need | what does the portfolio lack? | the gap: v8 0.0401 (t -4.2), v14 0.0398, v21 0.0388, v24 0.0387; signals make 68-71 % of it, holding periods 32-33 % while holding 48-54 % of the exposure before falls | answers in one number, split; the same logic on every version. **Each version after v8 has a narrower gap**: the strategies added since (long signals with holding periods, the why's finding of 2026-12-15) made the cause worse, as the chain says they would |
| need, its checks | the same in each half and in the falls that set the size? | each half: v8 +0.051 and +0.030 (same way); **the falls that set the size: -0.086 (t +2.4) on v8, -0.078 on v14, -0.079 on v21**: inside its worst falls the portfolio held *more* exposure before the market's falls than before its rises | the check shows the target, read on all days, understates the need where the size is set: see improvement I1 |
| how | what shape must a new strategy have? | five lines per version (level 1, level 2, the three kinds by share); v21 and v24 put holding periods first (54 %) | follows the chain line by line; names no signal; lists 18 components (9 classes) on v8 |
| box | where should the research search? | **rising calm on all four versions** (side lost -91.8 to -95.2 points there in the market's falls), first in the falls that set the size and in each half; then rising agitated (-80.8 to -83.5) and unknown (-80.4 to -85.6) | stable and checked; but "unknown" (no regime) holds a quarter of the loss and no run can aim at it (I3); the side stays open, so two runs |
| theme | what words does the run get? | two themes (long steps aside, short leans in) | plain, no signal named; lists the held classes (some, like PriceEvolutionComponent, are generic: I4) |

**The loss in the market's falls grows with each version:** -334.2 (v8), -340.7 (v14), -355.6 (v21), -360.2 (v24),
while the gap narrows. The research added strategies of the same shape as the held ones; the chain names that shape.

### Improvements seen (listed for the operator; none applied to the approved steps)
| # | Step | What was seen | Proposed change (general) | Why |
|---|---|---|---|---|
| I1 | need | the gap is positive on all days (+0.040) but negative in the falls that set the size (-0.086, t +2.4) on every version | the need's target read in the falls that set the size as well as on all days (two numbers; the falls' one first) | the size, so the yearly return at the accepted fall, is set by those falls (the why's rule 8 reads them; the need only shows them) |
| I2 | how | the "checked by" of the holding period needs the find's full record (signal and holding parts apart), which no research run makes | the check reruns the find's common record with the full output (`runs/why_records/why_records.py`), as for the held ones | the measure exists; only its input is missing |
| I3 | box | "unknown" (no regime at the previous close) holds -82.4 of the -334.2 points on v8, a quarter, and cannot be a run's box | count it, and say in the box's output what share of the cause no box can reach | visibility, not a change of the choice |
| I4 | theme | the components to avoid are given by class; a class such as PriceEvolutionComponent is used by many unrelated signals | give each held component's class with its parameters (what it reads, over which days) | the brief writer should avoid the held readings, not a whole class |

### The check, built and tried on two past additions (2026-12-16 ~02:00 Paris)
`reasoning/check/helper/check.py` (provisional, as designed above): the judge's `add` read from its result; the why chain
rerun with the find joined to the book and rule 5's weights (the judge's way), then the need. One change to the why's
code to allow it: `decisions.frame` takes an optional `book` and `weights` (default unchanged). **Proof:** the why on v8
rerun after the change gives a `chain.json` identical to the committed one (every field but the portfolio path).
Tried on v14's two additions to v8 (their full records exist):
| Added to v8 | The judge | Gain, all years / judge part (points a year) | Gap, all days (0.0401 without) | Gap in the falls that set the size (-0.0862 without) |
|---|---|---|---|---|
| 103-02.g1.d1.b1 | helps | +0.38 / +0.63 | 0.0399 (not wider) | **-0.0785 (+0.0077)** |
| 047-01.b1 | does not help | -0.39 / -0.09 | 0.0400 (not wider) | -0.0855 (+0.0007) |
Two cases only: the all-days gap does not move with the judge; the gap in the falls that set the size moves with it
(more for the one that helps). This supports improvement I1 (the need read in the falls that set the size), not yet
a proof.

### Check-in, 2026-12-16 03:10 UTC (04:10 Paris)
Both research sessions alive, each restarting its run at the 2-hour background limit as told.
- **rising calm, long:** by 02:00 UTC, 4 ideas tested, all from its own brief and follow-ups (133-*). **A first find:
  133-01.e1**, step 5 confirmed (+2.34) and step 6 profitable enough; 133-01 and 133-02 profitable enough but step 5
  inconclusive (+1.33, +1.90); 133-03 stopped at step 3 for a missing component. The judge's add waits for the run's end.
- **rising calm, short:** 12 ideas, 12.52 USD, 127 minutes by its last push (step 4's backtests 100 minutes).

### The long run's finds, checked (2026-12-16 ~06:00 to 07:00 Paris; the run still running)
By 05:15 UTC the long run had tested 13 ideas (12.54 USD), all from its own brief (133, "rising-calm down-volume
distribution": "while most of the volume trades on up days, the next days lean upward; when the volume shifts toward
down days, falls follow") and its follow-ups. **Four real and paying** (step 5 confirmed, step 6 profitable enough):
133-01.e1 (+2.34), 133-02.e1 (+2.05), 133-02.e2.e1 (+2.34), 133-02.e2.e2 (+2.39). The run's portfolio updates (v26 to
v28) admitted none: 133-02.e1 not confirmed on its common record (rule 2); **the three others related to the held
001-01 in a shared box (rule 4, correlation above 0.6)**.
The check, run here on the live v8 (the finds' register rows and records read from the run's branch, not merged):
| Find | Components, holding period | The judge (add on v8) | Gain, all years / judge part | Its own exposure before the market's falls / rises | Gap per unit of exposure (t) |
|---|---|---|---|---|---|
| 133-01.e1 | UpDownMeanVolumeRatio (20 days), 10 bars | does not help | -0.56 / -1.16 | 0.057 / 0.075 | 0.25 (t -2.3) |
| 133-02.e1 | | does not help | -2.43 / -2.02 | 0.034 / 0.042 | 0.17 (t -1.2) |
| 133-02.e2.e1 | (the same results as 133-01.e1: the same trades under another name) | does not help | -0.56 / -1.16 | 0.057 / 0.075 | 0.25 (t -2.3) |
| 133-02.e2.e2 | PriceEvolution (20) + UpDownMeanVolumeRatio (20), 5 bars | does not help | -2.26 / -2.07 | 0.060 / 0.071 | 0.14 (t -1.4) |
| *for scale:* 001-01 (held) | RSIPullback, none | | | 0.230 / 0.265 | 0.14 (t -2.3) |
| *103-02 (v14's addition)* | | helps | +0.38 / +0.63 | 0.021 / 0.024 | 0.14 (t -0.8) |
| *047-01 (v14's addition)* | | does not help | -0.39 / -0.09 | 0.013 / 0.016 | 0.21 (t -1.1) |
| *the portfolio v8* | | | | 0.121 / 0.161 | 0.23 (t -4.2) |
(Own exposure: the find's position at the previous close, the mean over its coins each day, on the need's days, explore
half; gap per unit: the gap divided by its mean absolute exposure.)

**What it shows (step back, word by word of the objective):**
1. **The direction reached the research:** the brief is the theme's shape in the box (a long in rising calm that
   steps aside when its reading turns), with information the held strategies do not read (volume by day direction).
2. **But the finds are the held shape again:** long most of the time, keeping 75-85 % of their exposure before the
   market's falls, with fixed holding periods (5 and 10 bars), the how's third line not followed; related to 001-01.
   Nothing in steps 3 to 6 tests the how's shape: step 5 tests the idea's own effect (the coin's next days), step 6
   whether it pays alone.
3. **The need's number does not predict the judge on these cases:** 103-02 helps with a gap per unit of 0.14, below
   the portfolio's 0.23 and below 047-01's 0.21, which does not help. The all-days gap is not what makes a find
   strengthen the portfolio. Improvement I1 (the gap in the falls that set the size) moved with the judge on the two v14
   cases; its check on the finds is running (their full records are being rerun).
4. **What the need points at may not be readable:** the costly moves are the *market's* falls (all coins together);
   a strategy reads only its own coin's bars (`common/information.md`: other assets at the same time, "today: no",
   the operator's decision). Every held strategy and every find predicts its own coin.

### The check's second reading on a find (2026-12-16 ~07:00 Paris)
133-01.e1's full record rerun (`runs/why_records/why_records.py`: 391 coin-windows, its chart file identical to the
committed one, 0 lines differing), then `reasoning/check` on v8:
| Added to v8 | The judge | Gap, all days (0.0401 without) | Gap in the falls that set the size (-0.0862 without) |
|---|---|---|---|
| 103-02.g1.d1.b1 | helps (+0.38) | 0.0399 | -0.0785 (+0.0077) |
| 047-01.b1 | does not help (-0.39) | 0.0400 | -0.0855 (+0.0007) |
| **133-01.e1** (tonight's find) | **does not help (-0.56)** | 0.0399 | **-0.0741 (+0.0121)** |
**I1 is not supported:** the find that does not help moves the gap in the falls that set the size more than the one
that helps. On three cases, neither form of the need's number tells a find that strengthens the portfolio from one
that does not. Fourth case, 133-02.e2.e2 (its record rerun, identical to the committed one): does not help (-2.26);
gap all days 0.0385 (narrower), in the falls that set the size -0.0809 (+0.0053). The same conclusion.

### Step back: what decides whether an addition helps (2026-12-16 ~07:30 Paris)
**1. The judge's verdict follows the worst fall at the factors** (the fall that sets the size), not the Sharpe:
| Added to v8 (judge, all years) | Worst fall at the factors | Sharpe | Verdict |
|---|---|---|---|
| 103-02.g1.d1.b1 | 0.2169 → **0.2136** | 2.149 → 2.141 | helps (+0.38) |
| 047-01.b1 | 0.2169 → 0.2196 | 2.149 → 2.157 | does not help (-0.39) |
| 133-01.e1 | 0.2169 → 0.2176 | 2.149 → 2.143 | does not help (-0.56) |
| 133-02.e1 | 0.2169 → 0.2260 | 2.149 → 2.141 | does not help (-2.43) |
| 133-02.e2.e2 | 0.2169 → 0.2239 | 2.149 → 2.130 | does not help (-2.26) |
**2. v8's size is set by one fall the layer never reads:** the worst fall at the factors, 21.69 %, runs from
2025-07-22 to 2026-05-17 (measured with `sizing.factors` on the common records), after the layer's window (the explore
half, 2016-2021; the operator, 2026-12-14). The why's "falls that set the size" are the explore half's deepest falls,
not this one.
**3. In the layer's own window, the finds hurt badly.** The judge's measure on 2016-2021 and the non-final coins only
(a diagnostic: `runs/reasoning_e2e/judge_explore.py`, the judge's `evaluate` on a book cut to that window):
| Added to v8 (2016-2021) | Worst fall at the factors | Return at the accepted fall (points a year) | 2019-2021 | Verdict |
|---|---|---|---|---|
| 103-02.g1.d1.b1 | 0.1233 → 0.1296 | -7.56 | -5.38 | does not help |
| 047-01.b1 | 0.1233 → **0.1225** | **+2.33** | +4.29 | helps |
| 133-01.e1 | 0.1233 → 0.1432 | **-18.73** | -24.38 | does not help |
| 133-02.e1 | 0.1233 → 0.1274 | -4.78 | -7.79 | does not help |
| 133-02.e2.e2 | 0.1233 → 0.1410 | **-19.31** | -23.46 | does not help |
The failure is not out of sample: the finds are bad for this portfolio on the very data the layer reasoned on. (103-02
and 047-01 swap verdicts between the window and all years: a strategy's gain on one period says little of another,
as combine's 2026-12-04 measures found.)
**4. One reading matches all five in the window: the find's own result in the portfolio's deepest falls.** Its mean
return over its coins, summed over each of the three deepest falls of the explore half (the judge's list; the
2016-06, 2017-01 and 2017-03 falls):
| Find | 2016-06-16 → 22 | 2017-01-04 → 11 | 2017-03-16 → 18 | Window verdict |
|---|---|---|---|---|
| 047-01.b1 | 0.00 % | 0.00 % | 0.00 % | helps |
| 103-02.g1.d1.b1 | 0.00 % | -4.96 % | 0.00 % | does not help |
| 133-01.e1 | 0.00 % | **-14.62 %** | -2.60 % | does not help |
| 133-02.e1 | 0.00 % | -4.72 % | -2.07 % | does not help |
| 133-02.e2.e2 | -7.59 % | **-13.65 %** | -3.74 % | does not help |
Five cases, one period: a pointer, not a proof. It says the target the layer should hand the research is not "less
exposure before the market's falls" (the need's gap: it did not predict, I1 included) but **"no loss in the
portfolio's own deepest falls"**: the falls that set the size, in points. That was the rule of the hypothesis
redesigned on 2026-12-13 ("it earns more than it costs during the portfolio's falls").
**Why no second run tonight:** the theme only carries the need; a run on the same need would bring finds of the same
shape. The change is in the need (approved), so it is the operator's.

### Improvements and decisions (updated 2026-12-16 ~07:45 Paris; I1 to I4 above; none applied to an approved step)
| # | Step | What was seen | Proposed (general) | For |
|---|---|---|---|---|
| D1 | need | the exposure gap (all days: I1's form too) did not tell the additions that help from the others (6 checks); the addition's own result in the portfolio's deepest falls did (5 of 5, one window) | the need's target becomes the portfolio's result in the falls that set the size (points), split by the why's parts; the how's check: a new strategy's own result in those falls at least 0 | operator's decision (the need is approved); measure first on more additions (the register's 259 books with a common record: their judge in the window against their result in the falls) |
| D2 | the layer's frame | v8's size is set by the 2025-07 → 2026-05 fall (21.69 %), outside the window the layer may read (2016-2021) | either the layer's success is judged in its own window first (the diagnostic above), then out of it; or the window moves | operator's decision (2026-12-14: the layer never reads the check half) |
| D3 | research | steps 3 to 6 test an idea's own effect and whether it pays alone; nothing tests what the layer asked (its shape, its result in the portfolio's falls); finds related to a held strategy are learned only at admission (A31) | the loop (or step 6) reads the direction's check on each real and paying find before writing follow-ups | operator's decision (research workflow) |
| I5 | theme | the brief followed the theme, but the finds used fixed holding periods (5, 10 bars) against the how's third line | the theme states each how line as a testable claim of the brief (its effect), not as advice | designer, provisional step |
| I6 | information | the costly moves are the market's (all coins); a strategy reads only its own coin (`information.md`) | an information request: the market's state (other coins) at the same time | operator's decision |
| I7 | research | 133-01.e1 and 133-02.e2.e1 are the same trades under two names (as 132-01/02 on 2026-12-14) | a check that two ideas' trades are identical before step 5 is paid for | topic to open |

### D1 measured on 137 books (2026-12-16 ~08:00 Paris)
Every paying register book not held in v8 (137, the four finds included), added to v8 one at a time, judged on the
layer's window (2016-2021, non-final coins: `runs/reasoning_e2e/d1_measure.py`, results `d1_*.jsonl`), against its own
result in the explore half's three deepest falls of v8:
| Its own result in the three falls | Books | Help v8 in the window | Share |
|---|---|---|---|
| no loss in any of them | 16 | 11 | **69 %** |
| a loss in at least one | 121 | 8 | **7 %** |
19 of 137 help. The rule separates them well **in the window it was read on**; the three falls are the ones that set
the window's size, so part of this is the judge's own arithmetic (a strategy that loses there raises the size-setting
fall). What it does not show: that a strategy with no loss in 2016-2021's falls also helps on later years (the fall
that sets v8's size today is 2025-26). Checking that means reading the check half for the layer's design: the
operator's decision (D2).
For the record: the three books helping most in the window are 001-01's other variant (+9.81, but -6.45 on 2019-2021),
031-02.b1.b1.b1.d2 (+6.16, +4.61) and 048-01 (+4.37, -4.87); a gain above 5 points a year ("major") in the window: 2
books of 137.

### The short run, final (its session's report, 2026-12-16 07:10 UTC)
`v8_risingcalmshort_run` stopped on its budget, 40.05 USD, after 6 h 30 (01:35 to 08:05 Paris), branch
`v8_risingcalmshort_run` (`d13f8d264f2`), results in `runs/reasoning_e2e/v8_risingcalmshort_run.md` on that branch.
Brief 133 (rising calm, short: heavier volume moving onto down days while the price drifts up, then the coin falls),
written once, kept across three restarts. 30 ideas: 20 from its own briefs and follow-ups (9 from brief 133), 10 taken
from other runs. Step 5: 1 confirmed (101-02.g1.b1, -2.06), 13 inconclusive, 12 no effect; step 6: 0 of 26 profitable
enough (each failed Sharpe, Sharpe minus holding's, lowest Sharpe, one window left out, Calmar). **Real and paying: 0.**
USD: step 3 8.34, step 5 5.23, step 7 19.54, components 3.57, other 3.37. Expected outcome 3 (the short side finds
nothing) happened. Note: both runs numbered their brief 133 (line E3: parallel sessions share brief numbers).
The components step built 4 components on that branch (DownDayVolumeShareComponent: a new `prior_period` option;
ThinVolumeUpDayCountComponent, DepthBelowHighTimesVolatilityComponent: new; BelowAverageAgitatedAgeComponent: rebuilt
after a first build cut at a restart), committed as `67ca91eb2fa` under the standing go of 2026-11-17; into master: the
operator's go. The long run's branch also holds one (UpDayVolumeShareComponent).

## The operator's review (2026-12-16 morning, recorded as decided)
Each improvement is built, then unit-tested alone on the night's data (v8, the same records), compared with the night's
output and read against its goal, then shown before the next one. Order agreed:
1. **The need's metric (points 6 and 10):** a standard rule, not a metric searched for. The need is stated in the
   unit and on the cases of the why's level 1 (the loss, in points, in the falls that bear on the objective: the
   worst falls, several); levels 2 and 3 explain and become the how's lines, never the metric. A metric is used only
   after a standard validation on known cases (does it move the same way as what it stands for?). The analysis of what
   decides the judge's verdicts (point 8) only as an input to that validation.
2. **The how (point 1):** only lines turning a measured "because" the other way; an unmeasured cause is "open".
3. **The box and the theme (points 2, 3):** no box by default, a box only from the need's split by market type; the
   theme a plain aggregation of the need's metric, the how's lines and the box.
4. **The marginal addition and the two windows (points 7, 9).**
5. **The judge (point 12), its business definition:** question "does this idea reduce the cause the reasoning found?"
   (making the portfolio stronger is portfolio creation's question); input: a backtested idea whose effect step 5
   confirmed (paying alone not required; watch whether step 5 filters too much); outcome: yes or no and by how much, in
   the need's metric, in the window, then its robustness outside it; users: portfolio candidates first, step 7 of the
   research run second (the cooperation of point 12), the reasoning layer not now (ranking); decision criteria: follow-ups
   to the ideas that reduce the cause; a candidate when it reduces it in the window, confirmed outside.
Also: the 137-strategy test is kept for a future portfolio-creation decision (point 11); portfolio creation's rules 2 and
4 against a strategy that reduces the cause (a hedge losing outside the falls) opened as topic 74.

### The long run, final (its session's report, 2026-12-16 13:36 UTC)
`v8_risingcalmlong_run` stopped on its budget, 41.38 USD, after 12 h 54 (00:37 to 13:31 UTC; six restarts at the
2-hour limit, each resumed with brief 133), branch `v8_risingcalmlong_run` (`12a5009df97`), results in
`runs/reasoning_e2e/v8_risingcalmlong_run.md` on that branch. 34 ideas (21 from brief 133 and follow-ups, 7 taken from
other runs, 6 follow-ups of taken ideas); step 5 confirmed 8; step 6 profitable enough 30. **8 real and paying; the
judge's add on v8: 0 of 8 help** (return at the accepted fall 41.3 to 43.9 % against 44.5 %). 133-01.e1 and
133-02.e2.e1 are one strategy found twice. Four components built on that branch (not merged). USD: step 3 8.62, step 5
6.44, step 7 20.47, components 5.29 (1.26 lost to a build cut short).
**The new need's metric (step 1 of the review) on the 8 finds:** each adds loss in v8's worst falls, -10.4 to -43.0
points (the old gap said each "reduces": +0.007 to +0.019). The metric agrees with the judge on all 8.

### The review's item 4: the judge's marginal reading, in two windows (2026-12-16 afternoon)
`reasoning/check/helper/check.py` rewritten as the judge of the loss-remediation workflow (point 12: "this idea is
reducing the cause"). **The marginal reading (point 7):** the need's metric adds up (the portfolio's loss in its worst
falls + w x the idea's own result there, the held strategies unchanged), so the sign of the idea's own side points on
those days is the sign of its marginal effect, whatever the weight (proven in `check/helper/test_check.py`); the weight
stays portfolio creation's (topic 74). **Two windows (point 9):** in the window (2016-2021, the need's five deepest
falls; total and on the coins the why named) and outside it (2022 on, the portfolio's five deepest falls there, on its
common records; never the final coins). The why now records the cuts of its coin characteristics so the judge groups
other coin-days the same way.
On v8 (`check/v8coins_run/check.md`), per unit of weight:
| Idea | In the window | On coins moving on their own | Outside (2022 on) | Reduces the cause |
|---|---|---|---|---|
| 133-01.e1 (= 133-02.e2.e1) | -23.9 | -15.9 | -14.5 | no |
| 133-02.e1 | -9.6 | -5.6 | -10.8 | no |
| 133-02.e2.e2 | -30.9 | -24.6 | -15.1 | no |
| 133-03.e2.e1.e1 | -15.5 | -11.0 | -10.5 | no |
| 133-03.e2.e2.e1.e2 | -16.3 | -10.4 | -8.9 | no |
| 107-02.e2.e1.e1.e1 | -40.8 | -31.2 | -20.0 | no |
| 126-02.e3.e1.e2.e1 | -13.9 | -11.1 | -2.4 | no |
| 103-02.g1.d1.b1 (v14's addition) | -13.3 | -6.9 | -6.5 | no |
| 047-01.b1 (v14's addition) | -0.1 (held 10 days) | 0.0 | **+21.9** | no (in the window it was almost absent) |
None of the long run's eight finds reduces the cause, in the window or outside it. (The finds hold nothing on coins in
rising agitated markets: they act only in rising calm markets.)

### The judge inside every research run (2026-12-16 evening; the operator: "launch the judge on every run of the research workflow independently from step 5 or 6 results")
Built: a run started with `run_brief --need CAMPAIGN` serves that need (`orchestration/loop/<run>/need.json`); `run_idea`
judges every backtested idea right after its chart files, whatever steps 5 and 6 say (`orchestration/run_idea/<run>/
judge/<rid>.json`, column "Judge" of the run's table); line 7.d is told when the idea reduces the cause (a repair keeps
the reduction) and the other lines are not (the operator: "some of the step 7 do not care about judge verdict");
select_next puts the follow-ups of an idea that reduces the cause right after the brief's own ideas. A run without a
need: nothing judged (no need's metric), nothing else changes. Tests: `reasoning/check/helper/test_in_run.py`; the
suites of the steps touched pass.
**Unit test on the night's long run** (its 30 backtested ideas with a daily file on its branch, judged on their own
research records: `check/v8coins_run/longrun_research_records.md`): **none reduces the cause**, -8.3 to -111.2 per unit
of weight in the window, -4.2 to -31.2 outside. The run would have followed the same ideas: no follow-up would have
moved up. (On the research coins the values differ from the common records', e.g. 133-01.e1 -33.1 against -23.9.)

### The judge on the register's past books (2026-12-16 evening)
Every register book (step 5 confirmed: kinds confirmed and paying) with a common record, not held by v8: 244 judged
(`reasoning/check/v8coins_run/register.md`). **32 reduce the cause in the window, 20 of them confirmed outside** (some
are the same trades under two names: 18 distinct). The strongest: **022-04.b1 "nearness power turns around"** (both
sides), +34.1 per unit of weight in the window and +40.5 outside, **confirmed real by step 5 but not profitable enough
alone, so never a portfolio candidate**: the case the operator's design was made for. Others: 011-01.b2 weekend
reversals (+17.2 / +2.9; +1.4 to +3.3 / +22.5 to +24.7), 005-02.g1 volatile-day reversal (paying, +7.0 / +8.0), the
031-01.g1 wide-day low-close rebounds (+1.7 to +3.8 / +16.7 to +20.7, three of them paying), 017-01.g2 (+4.4 / +7.3),
070-01 (short, paying, +1.2 / +1.9). Of the 20, 12 are confirmed but not paying alone: step 6 kept them out.

### The premise test: do the strategies that reduce the cause make v8 stronger? (2026-12-16 evening)
`runs/reasoning_e2e/premise_measure.py` (results `premise_test.jsonl`): each of the 18 distinct register books the judge
says reduce the cause (in and outside the window), and 4 controls that do not, added to the live v8 alone, in the
existing judge's frame (the return at the accepted fall, each portfolio sized again); two ways of adding: today's rule 5
weights, and the marginal addition (weight 0.02 and 0.05 on top, the held strategies unchanged: the review's point 7);
on all years and on 2016-2021 (non-final coins). Points a year against v8's 44.5 % (all years):
| | Marginal 0.02, all years: helps | Marginal 0.02, 2016-2021: helps |
|---|---|---|
| **reduce the cause (18)** | **15** (2 at 0.00, 1 at -0.01) | **14** (4 hurt: 005-02.g1 -5.0, the three 011-01.b2.b1 Sunday reversals -1.4 to -2.3) |
| **controls (4)** | 1 (024-04, +0.24) | 1 (036-01, absent in the falls, +0.30) |
The best (all years / 2016-2021, rule 5 then marginal 0.05): 031-01.g1 family (+4.2 to +5.1 / +0.8 to +4.1; marginal +2.2
to +2.7), 022-04.b1 (+4.1 / +3.1; marginal +2.2 / +3.2), 011-01.b2.b2 (+3.8 / +7.4; +2.2 / +4.4), 031-02.g1.b2 (+2.9 /
-1.6; +1.6 / +0.2). None reaches +5 points a year alone in both spans; 031-01.g1.d2 +5.10 on all years with rule 5.
**Reading:** reducing the cause mostly makes the portfolio stronger at the margin, as the premise says; it is not
enough alone: 005-02.g1 reduces the cause (+7.0) but costs more the rest of the time (-24.8 with rule 5 on 2016-2021),
the trade-off portfolio creation weighs (topic 74). **The weight flips the sign** between rule 5 and the marginal addition in 5 of 22 cases on all years (2 more go to
zero) and 2 of 22 on 2016-2021 (017-01.g2: -1.18 against +0.10 on all years, -6.89 against +0.66 on 2016-2021): the
review's point 7 confirmed.
