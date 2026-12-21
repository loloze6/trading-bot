# Topic 72: the research reasons like the step back of 2026-12-09

Status: **decided to build (the operator, 2026-12-09: "Yes, write card 72 ... work in autonomy creating this new
workflow"); built 2026-12-09; reframed to research directions only (R4, 2026-12-10); rebuilt 2026-12-13 (v2: diagnosis, hypotheses, room, rank; `runs/REASONING_LAYER_V2_TEST_RUN.md`) and 2026-12-16 as a loss-remediation workflow: facts → why → need → direction → (a research run, `run_brief --need`) → check (`../reasoning/README.md`, `../reasoning/direction/card.md`); open: the section "Open" below (brought up to date 2026-12-11).** Where: `../reasoning/` (the layer), `../common/` (its definitions).

## Question
The step back of 2026-12-09 (topic 68) reached in one day what several research nights had not: the portfolio is weak
in falling markets, at the entry, not the exit; no regime holds its losses; one strategy expired; one protection helps
modestly; the next aspect is other information. It did so by diagnosing the portfolio, writing hypotheses with what
they predict, testing the cheapest one that separates them, letting each verdict choose the next question, and being
challenged. **What does the research workflow need to reason the same way and reach the same outcome?**

## The root difference
The workflow asks "is this idea real, and does it pay alone?"; the step back asked "why is the portfolio weak, and what
fixes it?". The first question cannot lead to the second, however many ideas it tests.

## The five notions (business definitions in `../common/`)
| Notion | Definition | What it standardizes |
|---|---|---|
| A. **Hypothesis** (`hypothesis.md`) | one sentence saying why the portfolio is weak or could be better, the aspect it blames (a fixed list of ten), and what we would see if true and if false | the run cards, the reasons table, the step back |
| B. **Comparison** (`comparison.md`) | one measure of a subject, split by fixed dimensions, against a baseline, on stated parts of the history, expected outcomes written first | the twelve hand-made measures of 2026-12-09; step 5's and step 6's own comparisons are instances |
| C. **Change and its judge** (`change.md`) | add, modify (a component lowering held strategies' forecasts) or remove; it helps when, at every setting of its band, the portfolio's return at the accepted fall is higher on all years and from 2022 (the operator, 2026-12-10; before: Calmar higher and the worst fall at the factors not higher) | step 6 alone, admission rules 2 and 4, the missing exit door, the band check |
| D. **The cycle** (`reasoning_cycle.md`) | diagnose, choose the next hypothesis (the aspect tested least, the cheapest test, the oldest), plan the test, run it, read the verdict, challenge it | the loop's single score, the box ranking, the step back by hand, the challenger |
| E. **Information** (`information.md`) | what a strategy can read, by kind, coin and history; the one standard way to add a source | the data aspect that could not be acted on |
And **trading principles** (`trading_principles.md`), the operator's and the measured ones, which every conclusion is
checked against.

## How it fits the existing workflow (three levels, R3; the layer's frame, R4)
```
 3. direction (the layer):  diagnosis ─► hypotheses ─► choose ─► plan_test ─► comparison ─► read_test ─► challenge
                                                                        │ (a claim only research can test)
                                                                        ▼
                            ranked research directions (a theme, a box) ── launched by hand ──┐
 1. research workflow:     run_brief: 1 brief ─► 2 ideas ─► 3 plan ─► 4 backtest ─► 5 ─► 6 ─► 7 ─► loop (select_next)
 2. portfolio creation:    combine: rules 1 to 5 ─► a version ─► unseen test, final test ─► live (the operator)
 the operator's tools:     the judge (add / remove / modify on a portfolio), the replay (a rule with one setting changed)
```
- The layer changes nothing in levels 1 and 2: their rules, the admission and the sizing stay as they are (R4).
- Its directions reach the research by hand today; whether the research loop takes them by itself is the operator's
  decision.

## The build (the night of 2026-12-09 to 10): eight parallel sessions, each reviewed and merged into the working branch
| Step | Proof (expected outcomes committed before each proof ran) | Result |
|---|---|---|
| Definitions A to E, principles, README | the operator's review | written; amended by 11 proposals of the builds (vocabulary, test kind `rule`, `rests_on`, the subject rule, bands of a threshold, the frame's lower bound) |
| `common/portfolio_book.py` | the reference daily return (3,864 days) and the 21.38 % worst fall | reproduced exactly |
| `comparison/` | the market regime check (12 of 12 conditions), the worst falls (same episode, shares within 1.5 to 2 points, cause named), expiry and move kept on the live 15 | met; 50 tests; 10 to 18 s a comparison |
| `judge/` | keep the gain, own results, stretch, fast volatility, removing 018-05 | every reference exact; band verdicts: keep the gain helps (⅓ ½ ⅔), own results does not (40 fails), removing 018-05 helps; 11 tests |
| `information/` | the catalogue against the folders | 136 files, 48 coins; funding on disk for 2 coins from 2023-11, read by none; no order book, on-chain or sentiment; other assets: no |
| `diagnosis/` | 7 findings of 2026-12-09 expected | 5, 4 and 4 of 7 over three calls (every finding at least partly); 0 of 14 hypotheses untestable after the vocabulary |
| `plan_test/` | the six hand-made tests of 2026-12-09 | 28 to 29 of 30 elements |
| `read_test/` | six verdicts of 2026-12-09 | 6 of 6; 2 of 3 expected children |
| `challenge/` | six decisions (three reopens, three keeps) | 6 of 6; the expected principle named 4 of 4 (3 of 4 after narrowing) |
| `cycle/` | order, choice rule, budget, resume, pipeline and rule plans, on stubs | met; 11 tests |
| the layer together | all tests in one process | 136 passed |
| the first campaign (30 turns, 19.0 USD) | `../runs/REASONING_FIRST_CAMPAIGN_RUN.md` | outcome 2, partly: F1, F2 reached, F3 partly; four stops on defects of the layer, fixed; three defects of the reasoning found |
| the second campaign (15 turns, 6.0 USD), after the three fixes | `../runs/SECOND_REASONING_CAMPAIGN_RUN.md` | outcome 1: no retest crowding, the judge used twice, an information request, no stop; F1 and F5 reached |
Model cost of the build's exercises: about 9 USD (diagnosis 0.76, plan_test 3.53, read_test 2.65, challenge 1.80).

## Open (for the operator; brought up to date 2026-12-11, after the night run)
Under R4 the layer gives research directions only; the earlier items on switches, rule proposals and the judge as the
door left the layer's frame (the judge and the replay stay the operator's tools). Open now:
1. **A direction without a supported test.** `direction.md` says a direction is written only from a supported
   hypothesis; the cycle waits only for a hypothesis written as `pipeline` from the start. When `plan_test` finds that
   a comparison cannot test a claim, it writes the direction at once. All 5 directions of the third campaign came that
   way (H015, the night's success, refines the rejected H003). Keep the path and say it in the definition, or enforce
   the rule: the operator's choice.
2. **The gap counts only the losses a strategy could offset** (`portfolio_gap.md`). The night's one success added
   return in a box the portfolio barely trades; the gap ranks that box last (0.09 points). One case.
3. **Directions in one box tie** (the gap is per box: fourth campaign, H001 and H013 at 24.38).
4. **The layer does not read what the research already tried per box.**
5. ~~**The judge reuses the portfolio creation's own code**~~ (the operator, 2026-12-10): **done 2026-12-11**
   (merged `826b0119a5c`): rule 5 lives in `combine.rule5` (with `combine.boxes_of`), the worst fall at given factors in
   `sizing.fall_at_factors`; `choose`, the judge, the replay and the Book call them. Proof: 10 output files identical
   before and after (`../reasoning/judge/validation/reading.md`); 584 tests passed before and after.
6. **Two rules choose a box** (found in the review, 2026-12-13): level 1's box chooser (`direction.md`, the money left
   against a full position, divided by the failed tries; `--target-box auto`) and the layer's gap (`portfolio_gap.md`,
   the portfolio's losses over its deepest falls) answer "where to search" by different rules; a research direction's
   box is given by hand, so it overrides the chooser. One rule, or each its own use: the operator's choice.
7. **Master:** the layer lives on the working branch (`../reasoning/`, `common/`).

## The operator's review of the layer (2026-12-10, recorded as given; applied after the review)
| # | Command | Applies to |
|---|---|---|
| R1 | **The layer's question is standard: "How can we build a stronger portfolio?"**, not "why has the portfolio been weaker since 2022?". Its expected outcome is **proposals** (ideas, changes), not explanations of a weakening. An explanation is an input to a proposal, never the end. A question tied to the current state (a date, a decline) is a patch; the standard question holds for any portfolio, any time. (Operator: "Standard question - not patch on current state.") | the layer's business objective (`reasoning/README.md`, this card), the diagnosis (its question and prompt), `hypothesis.md` (what a hypothesis is for), the cycle's report |
| R2 | **Why the layer exists: the research workflow's direction mechanism is not deep enough.** Today the direction comes from step 7 (next ideas from one idea's result) and `select_next` (the next idea by one score); finding where to go next needed a step back by hand. The layer is that deeper direction mechanism: its main output is **the direction of the next research**. Not a comparison of the layer with the workflow. (Designer's addition, to confirm: it may also propose a change to the portfolio directly, a removal, a protection, a rule, when the judge or a replay shows it helps.) | the layer's "why" (`reasoning/README.md`, this card's objective), the explainer page |
| R3 | **Three levels.** (1) The research workflow: brief to analyst (steps 1 to 7), a loop coordinated by "decide next" (`select_next`, `loop`). (2) The portfolio creation logic on top (`combine`, rules 1 to 5, versions by rule), triggered automatically, composing the portfolio. (3) On top of both, the direction: what this layer rebuilds. So a finding about one strategy (e.g. removing 018-05) is never an edit of the portfolio: it challenges the portfolio creation logic (which rule let it in, would another rule do better: a replay of level 2). | the layer's picture (explainer, README), the judge's `remove` (a symptom to trace to a rule), the replay |
| R4 | **The layer gives direction to the research workflow; it does not challenge the workflow's rules or the portfolio creation logic** (the operator, 2026-12-10 late). Its one output: research directions (briefs for `run_brief`). The judge and the replay tool stay as tools, not the layer's outputs | the whole layer: question, prompts, test kinds, report (night run `runs/NIGHT_20261210_REASONING_DIRECTION_RUN.md`) |

## Limits (honest)
- The operator's challenges are only partly standardizable: the checklist and the principles catch method errors and
  the principles written; knowledge not written as a principle is not caught.
- Writing hypotheses and plans is an agent's job: its quality is measured on the exercises, not proven in general.
- A direction is judged by what its research run finds: a strategy real, paying, and that the judge says strengthens
  the portfolio. One direction of five did so on the night of 2026-12-10 (`../runs/NIGHT_20261210_REASONING_DIRECTION_RUN.md`).

## Decisions
| Date | Decision | By | Why |
|---|---|---|---|
| 2026-12-09 | Build the layer on top, side by side; no switch without the operator | the operator | "work in autonomy creating this new workflow ... create, identify expected behavior, and test to validate" |
| 2026-12-10 | The six definitions in force, amended: the 10 aspects each get a business definition and a "Not this" line (`hypothesis.md`); information gets granularity and live availability (`information.md`: five questions, the live bot's table, read by the catalogue's new `live` field), its "why this cannot leak" note kept as "when a value is known"; P3 "Predict when you can; protect when you cannot"; P8 "...not necessarily where it goes" (also in `regime.md`) | the operator | "The list of 10 parts ... business defined?"; "granularity ... real-time (live consideration)?"; "Go for both" |
| 2026-12-10 | The judge decides on the return at the accepted fall alone (higher on all years and from 2022, at every setting); Calmar, the worst fall at the factors and Sharpe are shown, not tested. Re-run of the 8 changes: numbers identical; keep_gain moves to "does not help" (⅓ short by 0.05 point a year), removing 032-01 to "helps" (+0.04 point) | the operator | the fall test refused a change that pays more for a little more fall (the size already pays for it); "Yes, go" |
| 2026-12-10 | Checking a rule is a replay, run by the layer like any test (`common/replay.md`, `reasoning/replay/`); adopting it stays the operator's. Before a replay, a comparison or a change when one can separate the hypothesis. Built in 5 sessions (parts step5, admission, sizing, regime; the cycle's wiring) | the operator | the 9 rule hypotheses of the two campaigns could not be checked; "Yes, go, split in sessions" |
| 2026-12-10 | **The judge's frame: each portfolio sized as a version with its weights would be** (coin factors, correlation factor and size measured again), not the live file's factors kept. Re-run of the 8 changes: keep_gain now helps at every setting (49.5-50.1 % against 46.7 %), removing 018-05 helps by more (54.8 %), removing 032-01 no longer helps; the others unchanged | the operator | the old frame misled twice (E1 up, the exposure cap down): a change that lowered weights put less money to work while the size did not move; "fix the judge's frame" |
| 2026-12-10 | **R1-R4 applied to the layer** (branch `night20261210_layer_r4`): the standard question; the one output is research directions (`common/direction.md`, "A research direction"), ranked by their measured gap (`common/reasoning_cycle.md`); hypotheses only in the frame (`common/hypothesis.md`: market, regime, information, ideas, portfolio; comparison or pipeline), the others recorded `out of frame`; the layer plans no change and no replay (the judge and the replay stay the operator's tools) | the operator (R4), built by a layer session | "resoning is supposed to give direction to research workflow. Not challenging the whole workflow or the portfolio creation logic" |
| 2026-12-13 | **A hypothesis, redesigned** (`common/hypothesis.md`): one question (what new strategy raises the return at the accepted fall), one rule (it earns more than it costs during the portfolio's falls), four positions (both ways, rise without cost, rise with cost, hedge), an address (box, market behaviour, information) in place of the five aspects, two checks (the place, the opportunity); six open points with the designer's suggestions. Built: not yet (the code reads the earlier frame until the rebuild) | the operator | the review of section 3: the five aspects overlapped (H003 and H015, H001 and H013 named the same box under two aspects); "strengthening could be also enhancing the rise"; "Ok, go" |
| 2026-12-15 | **The need, redesigned from the why** (the layer's order: fact, why, need, how; ranking later): the need is what the portfolio lacks so that the cause the why found weighs less. Its target is one number, the opposite of the why's last finding about the whole portfolio; that number is split by the parts the why stopped on, on the same days; it says nothing of how. On v8: exposure more clearly lower before market falls than before rises, measured by the gap (exposure before rises minus before falls, with its t, the why's "tells apart" test): 0.040, t -4.2; signals make 68 % of it, holding periods 33 % though they hold half the exposure before falls. Not built yet; replaces the need of `reasoning/room/` when built | the operator ("Ok approved") | the need follows from the why, in its own quantity, so a find is checked by the same chain; the split keeps level 3 in view without asking to change held strategies; the gap, not the share kept: a strategy short every day lowers the share (75 % to 64 %) while seeing nothing coming, and leaves the gap unchanged |
| 2026-12-15 | Held strategies never change (kept); topic 73 opened for combine (how a variant replaces its parent) | the operator | under combine's rule 4 a later related variant never enters; directing research to variants would be wasted until combine can admit them |
