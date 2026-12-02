# REGIME_OR_STRATEGY_TOOL_BUILD (2026-12-02): regime or strategy, the tool

A build, branch `regime-or-strategy-tool` (from `ccr-6624e33e-aakrpv`), and its proofs. No backtest, no model call.
The operator, 2026-12-01: "in the research workflow we do not have a way to see whether the regime or the strategy
explains a bad result"; approved to build 2026-12-02, on the standard `runs/REGIME_OR_STRATEGY_PICTURE_RUN.md` proposed
(branch `regime-or-strategy-picture`, "The proposal"). Nothing in `trading-bot/` or `strategy-research/` changes.

## Purpose
Make the picture's standard, "the rule's own later verdict", a tool of the workflow: one calculation in
`common/regime.py`; one reader that splits any result (a portfolio version, one backtest record) into the regime's part
and the strategy's part; the split in the portfolio's analysis (a table by box; the direction's need beside its score);
one line a step 7 line can read.

## The business definition (`common/regime.md`, "A label's later verdict")
A strategy written for a regime can lose because (a) the coin was not really in that regime (its label was late: the
**regime** failed) or (b) it was, and the strategy lost (the **strategy** failed). **A coin-day's label held when the
same rule, reading the closes from that day to the end of its confirmation length (20 days, the method's own setting),
gives the same state; it was late otherwise.** The net on held labels is the strategy's part, on late labels the
regime's; each with one standard error by day. **One rule says whose loss it is:** a part loses when its net is under
minus two standard errors: the regime's, the strategy's, both, or none beyond noise.
- **The agitation element:** judged the same way (a state of the same rule, held 20 days; no other number), and the
  box's label (both elements: late when either is late). The picture checked the trend only; the agitation's readings
  are new and untested against any expectation.

## Expected outcomes (set by the designer's brief before the build; this file was written after the proofs ran)
| # | Outcome | Shown by |
|---|---|---|
| P1 | The cards' tests pass, with tests on hand-made records | pytest |
| P2 | The new code gives the picture's numbers: 038-02 all windows late -47.0 / held +267.7, falling-market windows -22.3 / +6.7; 070-01.b1.b1 late -14.4 / held +64.0; 001-01 falling-market windows late +22.7 / held -59.9; any difference explained | `regime_or_strategy_tool/proof.py`, `proof_b.md` |
| P3 | On v8: the table by box and the direction's split (falling calm short: how much of its +40.3 need is on held labels and how much on late ones); the analysis's other files unchanged | the analysis rerun into a scratch folder |

## The operator's decisions on the build (2026-12-02, after the first proofs; relayed by the designer)
1. **On demand only.** Nothing automatic: the portfolio's analysis does not compute it (its part 7,
   `regime_or_strategy.csv` and `need_by_label` beside the direction's score, built and proven below, were removed;
   the analysis's outputs are byte-identical to before the build). The calculation, the reader, the contract's rule 4,
   the guard test and `regime.md`'s section stay. Reason: the workflow found paying strategies without it; it must
   inform without steering.
2. **Its own card and folder:** `orchestration/regime_or_strategy/` (`card.md`, `helper/`), called by hand by the
   operator or the designer; the later uses (with each analysis, in the direction, in step 7) are written there as
   possible, not adopted.
The tables below say what was built first; "What stays" says the state after these decisions.

## What was built (first)
| Part | Where | What |
|---|---|---|
| The calculation | `common/regime.py`: `hindsight_verdicts`, `hindsight_at`; names `HINDSIGHT`, `HELD`, `LATE`, `UNDETERMINED` | per bar and element, the label held / late / undetermined: the state the rule gives 19 bars later (`hold x bars per day - 1`), on the states the record's method gives at its bar size (the series its columns come from), **cut at the record's last bar** |
| The contract | `common/regime.md`: the contract's **rule 4** and the section "A label's later verdict" | read after the fact only; never by steps 3 to 6 (code and prompts, step 3's config builder), the engine or its wrapper; a test fails if their code names it |
| The split | `orchestration/portfolio_analysis/helper/regime_or_strategy.py` | `--version V` or `--record RECORD`, `--windows`, `--json`: each coin-day's label at the previous close (the box's) judged; the parts, by element, by box, by window; the line for step 7 |
| In the analysis | `analyse_portfolio.py` | part 7 of `analysis.md` (by box, every window and the weak ones: trend, agitation, both; late / held ± one standard error; whose loss); `regime_or_strategy.csv` (window x box x element x verdict); `direction.json` `need_by_label` and its table under the ranked boxes. **The score, the ranking, the box and every other file unchanged** |
| A small refactor | `analyse_portfolio.py` | `record_coin_days(record)` (was inside `book_coin_days`) and `weighted({key: (weight, coin-days)})` (was inside `contributions`), so that one record alone is read by the same code as a version |
| For step 7 | proposal only (`card.md`, "Regime or strategy: the reader") | step 7's prompts unchanged |
| Cards | `common/regime.md`, `common/direction.md` ("Shown beside the score": the need by the label's later verdict, replacing "Not in this rule (later)"), `common/README.md`, `orchestration/portfolio_analysis/card.md` | |

## What stays (after the operator's decisions)
| Part | Where |
|---|---|
| The calculation | `common/regime.py`: `hindsight_verdicts`, `hindsight_at` |
| The contract | `common/regime.md`: rule 4 (its one reader: the function below, on demand) and "A label's later verdict" |
| The guard | `common/test_regime.py`, `test_no_step_3_to_6_code_nor_the_engine_reads_the_later_verdict` |
| The function | `orchestration/regime_or_strategy/card.md`, `helper/regime_or_strategy.py` (`pinned.ensure()` first, as every helper), `helper/test_regime_or_strategy.py` |
| The refactor | `analyse_portfolio.py`: `record_coin_days`, `weighted` (outputs unchanged) |
| Cards | `common/direction.md` ("Not in this rule": the split written as a possible later use, not adopted), `common/README.md`; `orchestration/portfolio_analysis/card.md` as before the build |

**Why this cannot leak, and why it must never feed a decision:** the later verdict reads closes after a day on
purpose; it reads none after the record's own last bar (a test: the verdicts are those of the states cut there,
whatever the price file holds after it; the last 19 days are undetermined); every name starts with `hindsight_`; the
contract's rule 4 lists its readers; `test_no_step_3_to_6_code_nor_the_engine_reads_the_later_verdict` scans steps 3 to
6's helpers (code and prompts) and every Python file of `trading-bot/` (price data left out) for its names, and fails
(checked: a probe line in `06_profitability/helper/` made it fail; removed).

## Reading
### P1, the tests
The cards' tests: **308 passed** (pinned venv, pandas 2.3.3; before the build 301: 7 new).

New tests: `common/test_regime.py` (the verdicts on hand-made states, trend and agitation and both; the cut at the
record's last bar; the guard), `orchestration/regime_or_strategy/helper/test_regime_or_strategy.py` since its move (a hand-made record:
each coin-day judged on its label at the previous close, cut at the last bar; the parts add up by element, box and
window; the line's one rule), `test_analyse_portfolio.py` (the need's split adds up to the need, signed by side; removed
with the need's split).

### P2, the picture's numbers (trend element; `regime_or_strategy_tool/proof_b.md`)
| Result | Picture: late / held | New code: late / held (± one standard error) | Difference |
|---|---|---|---|
| 038-02 (rising), all windows | -46.95 / +267.73 | **-46.95 ± 8.29 / +267.73 ± 47.41** | 0, same coin-days |
| 038-02, falling-market windows | -22.27 / +6.70 | **-22.27 ± 5.31 / +6.70 ± 8.88** | 0 |
| 070-01.b1.b1, all windows | -14.39 / +63.95 | **-14.39 ± 6.77 / +63.95 ± 22.98** | 0 |
| 001-01, falling-market windows | +22.70 / -59.94 | **+22.73 ± 8.19 / -59.97 ± 15.73** | 1 coin-day of 5,747 held instead of late (0.03 points) |
| 074-01.b1.d2, falling-market windows | +6.32 / +33.29 | +6.32 ± 3.76 / +33.29 ± 12.98 | 0 |
(The picture's run file rounds 038-02's -46.95 to -47.0.) **The one difference is in the inputs, not the
calculation:** the picture's own script (`coin_day_truth.py`, its daily closes filled forward and cut at the research
windows' end) run today on the same record gives exactly the new code's verdicts, row by row (0 rows differ); the
record or a price file changed by one coin-day between the picture's base and this branch's. The cut is the same here
(the record's last bar is the research windows' last day, 0 days apart).
The lines for step 7: 038-02 in falling-market windows "the loss is the regime's"; 070-01.b1.b1 "the regime's"; 001-01
in falling-market windows "the strategy's"; 074-01.b1.d2 "none beyond noise"; as the picture read them.

### P3, v8, as first built (rerun into a scratch folder; the published analysis untouched; removed from the analysis since)
These numbers are what the function gives on v8 today (`--version v8 --windows 12,18,21,28,30,31`, by box), read once;
the analysis no longer writes them.
- `periods.csv`, `contributions.csv.gz`, `supply.csv`: **the same bytes** as the published v8; `direction.json`: the
  same apart from the new key `need_by_label`; `analysis.md`: the same apart from the need's split (part 6) and part 7.
  Rerun twice: every file the same bytes both times (`regime_or_strategy.csv`: 1,735 rows, 91 KB, a verdict with no coin-day left out).
- **The direction's split** (weak windows w12, w18, w21, w28, w30, w31; points):

| Box | Need (the score's) | Label held (both elements) | Label late | Trend held / late | Agitation held / late |
|---|---|---|---|---|---|
| **falling calm, short** (recommended) | +40.30 | **+47.63** | **-7.33** | +66.76 / -26.46 | +26.38 / +13.92 |
| rising agitated, short (second) | +19.32 | -5.44 | +24.75 | -3.50 / +22.81 | +12.47 / +6.85 |
| choppy calm, short (third) | +15.91 | -1.20 | +17.11 | +1.30 / +14.61 | |

  **Falling calm short: the whole of its +40.3 need, and more, is on labels that held (+47.6); on late labels a full
  short lost -7.3** (by the trend alone: +66.8 held, -26.5 late: shorts held on coins still called falling as they
  turned up). The money the recommended box offers is a specialist's money, not a turn's. The next two boxes are the
  other way: their money is almost all on late labels (rising agitated short +24.8 of +19.3; choppy calm short +17.1
  of +15.9): money for a turn, which a specialist of the box cannot take.
- **The table by box, every window** (`analysis.md`, part 7; both elements, late / held): the regime's loss beyond
  noise in one box (falling agitated short, -1.5 ± 0.6); the strategy's in four, all small (rising agitated short
  -3.3 ± 1.6, choppy calm long -7.5 ± 3.1, choppy calm short -2.1 ± 1.0, choppy agitated short -2.6 ± 1.3); the large
  earning boxes earn on held labels (rising calm long +33.7, rising agitated long +36.5). In the weak windows, every
  box's parts are within a few points; the regime's in rising agitated long (-1.2 ± 0.5), the strategy's in choppy calm
  long (-3.1 ± 1.3).

### P4, after the operator's decisions
- **The portfolio's analysis is byte-identical to before the build:** v8 rerun into a scratch folder after the
  merge of the latest `ccr-6624e33e-aakrpv` (pinned-python and the direction by money merged): `analysis.md`,
  `contributions.csv.gz`, `direction.json`, `periods.csv`, `supply.csv` are the same bytes as the published
  `orchestration/portfolio_analysis/v8/`, and no other file is written. The refactor (`record_coin_days`, `weighted`)
  changes no output.
- **Proof (b) rerun from the function's new folder:** `proof_b.md` the same bytes (20 of 24 rows 0 difference; the
  4 rows of 001-01's one coin-day, as above).
- **The cards' tests:** **315 passed** after the merge and the move (pinned venv; the pinned environment's structural test included: the function makes its check first).

## Step back
**What does it show?** The standard reproduces the picture exactly on its inputs, and on v8 it changes the reading of
the direction: the recommended box (falling calm, short) has its money on labels that held, so a specialist can take
it; the two boxes behind it have theirs at turns. The operator kept it on demand only: it informs, it does not steer.
**The one use a practitioner would make next, by hand:** reread the falling specialists that failed on the 25 coins
with the function (070-01.b1.b1 is the first case: its loss is the regime's), and decide on them as people.
**A possible later use, not adopted (the function's card):** `07_common/helper/analyse.py` adds the record's line
(`regime_or_strategy.record_result` then `summary`) to the material of a line's first call, beside step 5's verdict and
step 6's check, for the element the tested idea names (its trend, its agitation, or the box's label when both; all
three when it names none). Gain: the line reads "the regime's" before proposing a refinement of a sound idea. Effort:
small (one function call, one paragraph in `common_rules.md`). Risk: a model reads "the regime's" as license to keep a
weak idea; the line carries its standard errors. Before adopting: a run with and without it, compared.

## What is untested
- The agitation element and the box's label (both elements): computed and shown; never checked against an expectation.
- The standard error treats days as independent: a floor (positions held several days make it too small).
- Records on hourly and four-hour bars: judged on their own bar size's states (the lengths times the bars per day),
  as the rule is; the picture read them on the daily rule. No hourly record is among the proof's inputs.
- A record that ends before the research windows' end: its last 19 days undetermined (by design: no close after the
  record's last bar).
- Step 7's line: not wired (a possible later use). No step, no orchestrator and no analysis calls the function.
- The published analyses need no rerun: the analysis's outputs are unchanged by the build.
- No unseen coins, no final coins, no holdout.
