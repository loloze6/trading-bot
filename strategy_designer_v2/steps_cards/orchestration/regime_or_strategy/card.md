# Function card: regime_or_strategy (orchestration; built 2026-12-02, on demand only)

A function card (no model call): whether a result's loss is the regime's or the strategy's, read after the fact.
(Sections adapted from `../../HOW_WE_DESIGN_A_CARD.md`: no model of its own, so "The AI" says why there is none; no
variants were compared, the standard was chosen by the picture run `REGIME_OR_STRATEGY_PICTURE_RUN.md` of the branch
`regime-or-strategy-picture`, a file not in this repository: `../../runs/REGIME_OR_STRATEGY_TOOL_BUILD_RUN.md` quotes it, and
`../../runs/regime_or_strategy_tool/proof_b.md` reproduces its numbers; "When" and "By whom" are added because this function is called by people only.)
**Why its own folder:** every function has its own card. It reads the portfolio's contributions with the analysis's
own code (`../portfolio_analysis/helper/analyse_portfolio.py`: `record_coin_days`, `weighted`, `contributions`), but
it is not part of the analysis: nothing it gives is written in a version's folder or read by the direction.

## Business objective, one question
**When a strategy or a portfolio version lost, in some periods or overall, was the coin not really in the regime its
label said (the regime failed), or was it, and the strategy lost (the strategy failed)?**
Why: the operator, 2026-12-01: "in the research workflow we do not have a way to see whether the regime or the
strategy explains a bad result". A loss at the regime's turns, read as a failed idea, drops a sound idea.

## The definition (in force: `../../common/regime.md`, "A label's later verdict")
- **A coin-day's label** is the coin's regime at the previous close (the box a contribution is counted in,
  `../../common/contribution.md`).
- **It held** when the same rule, reading the closes from that day to the end of its confirmation length (20 days,
  the method's own setting), gives the same state; **it was late** otherwise; **undetermined** in the last 19 days of a
  record (no close after the record's last bar is read). Judged per element: the trend, the agitation, and both (the
  box's label: late when either element is late).
- **The regime's part** of a result is its net on late labels; **the strategy's part**, its net on held labels; each
  in points (sums of contributions), with its coin-days and one standard error by day.
- **Whose loss it is** (one rule): a part **loses** when its net is under minus two standard errors. The loss is **the
  regime's** (only the late part loses), **the strategy's** (only the held part), **both**, or **none beyond noise**.
The formula: `../../common/regime.py`, `hindsight_verdicts` and `hindsight_at`.

## When it is called
By hand, on demand, to answer a question stated before it is run: for example "why did 038-02 lose in the
falling-market windows?" or "is v8's loss in the weak windows the regime's or its strategies'?". Never on a schedule,
never inside a run.

## By whom
The operator or the designer. **No step and no orchestrator calls it** (`run_idea`, `loop`, `run_brief`, `combine`,
`update.py`, the portfolio's analysis do not).

## Input
- **A portfolio version** (`--version v8`): its strategies, weights and common records, read as the portfolio's
  analysis reads them (`contributions`); or **one backtest record** (`--record RECORD`: a folder with
  `chart_bars.csv.gz` or its coins' `bars.csv.gz`), read as a portfolio of that strategy alone (weight 1, each day the
  mean over its coins).
- **The windows** (optional, `--windows 12,18`): the windows read, by number (`../../common/period.md`); none: every window.
- The coins' price files (the states the record's method gives at its bar size; no close after the record's last bar).

## Output
- **Printed:** one line per element (trend, agitation, both), e.g. on 038-02, falling-market windows: *"Regime or
  strategy (trend label): net -15.6 points; label late (the regime's part) -22.3 ± 5.3 points on 659 coin-days; label
  held (the strategy's part) +6.7 ± 8.9 points on 1546 coin-days; undetermined +0.0 on 0: the loss is the regime's."*
- **`--json FILE`** (written only where the caller asks, e.g. the folder of the question's run): the net, the
  coin-days, the windows read; per element the parts, the reading and the line; the split **by box** and **by window**
  (one row per group, element and verdict: net, coin-days, standard error).
- **Nothing is written in a version's folder, a record, or any file a step reads.**

## How to read it and use it
| Reading | What it supports (a decision for people) |
|---|---|
| **The regime's** loss (038-02 in the falling-market windows: -22.3 ± 5.3 late, +6.7 ± 8.9 held; 070-01.b1.b1) | do not drop the idea for it: the lever is the regime's reading at turns, or an idea written for the turn |
| **The strategy's** loss (001-01 in the falling-market windows: +22.7 ± 8.2 late, -60.0 ± 15.7 held) | the idea fails where it trades: a variant, or a regime for it |
| **Both** | both levers; read the box and window tables to see where each part sits |
| **None beyond noise** | the result does not say; more coin-days, or another question |
| A box's result made on late labels | money for a turn, not for a specialist of the box |
Read with its limits: the standard error treats days as independent (a floor); the agitation element and the box's
label have never been checked against an expectation (`../../runs/REGIME_OR_STRATEGY_TOOL_BUILD_RUN.md`, untested).

## What it never does
- No rule, score, admission, ranking, direction or prompt reads it.
- Never read by steps 3 to 6 (their code and prompts; step 3's config builder), the engine or its wrapper: the
  regime's contract, rule 4 (`../../common/regime.md`), and a test (`../../common/test_regime.py`,
  `test_no_step_3_to_6_code_nor_the_engine_reads_the_later_verdict`) that fails if their code names it.
- It reads no close after a record's last bar; it reads no final coin and no sealed holdout.
- It changes no record, no version and no analysis.

## The AI
None: the split is a sum over finished records by a fixed rule; the reading is a person's.

## Possible later uses, not adopted (each would need the operator's go)
| Use | What it would do | Before adopting |
|---|---|---|
| With each version's analysis | the split by box written with every analysis (built and proven on v8 on 2026-12-02, then removed) | the operator's go |
| The direction | count only the money on held labels in a box's need (a specialist can take it), or show the split beside the score | the operator's go; the score's rule changes (`../../common/direction.md`) |
| Step 7 | the record's line in a line's first call, beside step 5's verdict and step 6's check, for the element the idea names | a run with and without it, compared |

## Quality criteria
- On the picture's fixed inputs, the picture's numbers (`../../runs/regime_or_strategy_tool/proof_b.md`).
- The parts add up to the result, by element, by box and by window; a coin-day's verdict is that of its label at the
  previous close; no close after the record's last bar is read (`helper/test_regime_or_strategy.py`).
- The same inputs give the same output.

## Fixed inputs
The picture's: 038-02 and 070-01.b1.b1 (replays), 001-01 (paying_rerun), 074-01.b1.d2 (night9), on every window and
v6's falling-market windows; v8.

## Who judges the output
The person who asked the question.

## Storage and naming
```
orchestration/regime_or_strategy/
  card.md
  helper/regime_or_strategy.py        the function (VENV_PYTHON ... --version V | --record RECORD [--windows] [--json FILE])
  helper/test_regime_or_strategy.py   tests on hand-made records
```

## Decisions
| Date | Decision | Reason |
|---|---|---|
| 2026-12-02 | Built (the operator's go, on the picture's standard: the rule's own later verdict) | the workflow had no way to say whether a bad result is the regime's or the strategy's |
| 2026-12-02 | **On demand only**: not computed with the portfolio's analysis, not beside the direction's score, not in step 7 | the workflow found paying strategies without it; it must inform without steering |

## Done when
Built and proven 2026-12-02 (`../../runs/REGIME_OR_STRATEGY_TOOL_BUILD_RUN.md`): the picture's numbers; the cards'
tests; the portfolio's analysis byte-identical to before the build (v8, in a scratch folder).

## What this function does not do
It does not judge an idea, choose a box, write a brief or an idea, or change any rule.
