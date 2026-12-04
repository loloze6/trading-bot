# What explains a candidate's help to the portfolio: its box, its kind, or its fit?

Date: 2026-12-04 (the designer, carrying out item 9 of `TEST_DIRECTION_BAR_PICKING_RUN.md`; measure only, the
operator's go). Readings of finished records: the 114 candidates outside v9 of `NIGHT_LOOP_AIM_RUN.md`
(`night_loop_aim/q2c_candidates.csv`) and each one's category record (`common/idea_category_record.md`). No backtest,
no model call, nothing in `trading-bot/`, no portfolio version. Script and outputs: `measure_help_box_kind_fit/`.

## Business definitions (plain words)
- **A candidate's help**: how much the portfolio v9's Sharpe (return per unit of risk) changes when the candidate is
  added to it, read on windows 19-32 only (2022 onwards: the dates the readings below did not see). Field
  `gain_sharpe_h2` of `q2c_candidates.csv` (the leave-one-in of the night loop aim run).
- **Its box** (`common/regime.md`): the market state and side where it holds most of its positions (main box; 8
  values among the 114).
- **Its kind of idea** (`common/idea_category.md`): what it watches (information), why it should earn (source of
  return) and its method; read from its config by `common/idea_category.py` (no classing by hand).
- **Its fit**: how little it moves with the portfolio: the correlation of its daily return with v9's on windows 1-18
  (`corr_h1`; low = good fit). With it, its own Sharpe on windows 1-18 (`sharpe_h1_y`): fit and quality are the two
  terms of the textbook rule (a strategy helps when its Sharpe exceeds its correlation times the portfolio's Sharpe).

## Method, and why it fits 114 cases
- **Variance split**: share of the spread of help across the 114 candidates that each factor explains (R², and
  adjusted R², which charges each factor for the values it spends: a box uses 7 degrees of freedom, a kind 10 or
  more, fit 1 or 2). Each factor alone, then all together, then each one's unique share (what the full set loses
  without it). Categories with one candidate are pooled as "other" so a value is not fitted to one case.
- **Rank correlations** (Spearman) for the numeric factors: robust to a few large gains or losses.
- **Luck figure**: shuffle the factor's values across candidates 2,000 times; the share of shuffles whose adjusted R²
  is at least the real one. With 114 cases and factors of 8-15 values, R² alone flatters the factor with most values;
  the shuffle gives each factor the same test.
- Why this and nothing heavier: 114 cases are too few for interactions or models with many terms; a linear split with
  a shuffle answers "which matters most" and says how sure.

## Expected outcomes (written before the measure)
| # | Outcome | Meaning |
|---|---|---|
| E1 | Fit (correlation, with own Sharpe) explains most, beyond luck; box and kind add little once fit is known | help comes from how a strategy moves against the portfolio, not from where or what it trades: steer by fit |
| E2 | The kind of idea explains most, beyond luck | some kinds of idea complement v9: steer the briefs by kind |
| E3 | The box explains most | the box is the right unit after all (contradicts the last two runs) |
| E4 | Nothing beyond luck | help on 19-32 is not predictable from 1-18 by these; step back to another aspect |
Expectation: E1 (the earlier rho -0.38 with correlation).

## Results (read after the measure; `measure_help_box_kind_fit/`: `measure.py`, `candidates.csv`, `results.json`, `log.txt`)
**Check first:** the 114 are those of the night loop aim run (same keys, same help); every one has a category record
(33 from `paying_rerun_run`, which has no plans of its own, read from the same plan id in the run it reran). The help
on 19-32: mean -0.054 Sharpe, median -0.035, 23 of 114 above 0 (best +0.071, worst -0.359).

### 1. Each factor alone, then together (share of the spread of help explained; luck = shuffles doing as well, of 2,000)
| Factor | Parameters | R² | Adjusted R² | Luck | On ranks: adjusted R², luck |
|---|---|---|---|---|---|
| **Box** (8 values) | 7 | 0.21 | **0.16** | **0.5 %** | 0.16, 0.05 % |
| Side alone (long / short) | 1 | 0.05 | 0.05 | 1 % | |
| Kind: information + source of return (7 values, 1 pooled) | 6 | 0.06 | 0.01 | 31 % | 0.01, 32 % |
| Information only / source only / method only | 3 / 4 / 1 | 0.03 / 0.05 / 0.01 | 0.00 / 0.01 / 0.00 | 34 / 21 / 31 % | |
| Fit: correlation with v9 on 1-18 | 1 | 0.02 | 0.01 | 13 % | |
| **Fit + own Sharpe on 1-18** | 2 | 0.09 | **0.07** | **0.9 %** | 0.08, 0.5 % |
| Box + fit + own Sharpe | 9 | 0.34 | 0.28 | | |
| Box + kind | 13 | 0.27 | 0.17 | | |
| All together | 15 | 0.41 | **0.33** | | 0.30, 0 % |
Unique share (what "all together" loses without it, adjusted R²): **box 0.23, fit + own Sharpe 0.15, kind 0.05**.

### 2. Rank correlations with the help on 19-32 (Spearman, 114)
| Read on 1-18 | rho | Luck |
|---|---|---|
| Correlation with v9 | **-0.23** | 2.5 % |
| Own Sharpe | -0.01 | 95 % |
| Margin = own Sharpe - correlation x v9's Sharpe (the textbook rule) | +0.29 | |
Fit counts only with quality: alone, own Sharpe says nothing; with the correlation, each +0.1 of correlation costs
0.018 of help and each +1 of own Sharpe adds 0.07 (0.026 and 0.088 within a box).

### 3. Where the box's share comes from
| Main box | Candidates | Median correlation 1-18 | Mean help 19-32 | Above 0 |
|---|---|---|---|---|
| rising agitated long | 42 | 0.76 | -0.025 | 11 |
| falling calm long | 39 | 0.74 | -0.085 | 7 |
| falling calm short | 13 | 0.17 | **-0.109** | 2 |
| rising calm long | 8 | 0.47 | -0.041 | 0 |
| choppy calm long | 7 | 0.32 | -0.004 | 3 |
| choppy agitated / falling agitated long, rising agitated short | 2 / 2 / 1 | 0.21 / 0.12 / 0.55 | -0.008 / -0.024 / 0.000 | 0 / 0 / 0 |
| Kind | Candidates | Median correlation | Mean help | Above 0 |
|---|---|---|---|---|
| price, trend | 77 | 0.72 | -0.049 | 15 |
| price, reversal | 19 | 0.39 | -0.074 | 2 |
| price, none named by the config | 8 | 0.75 | -0.069 | 3 |
| others (5 kinds) | 10 | | | 3 |
**What it shows:** the box separates harm, not help: no box has a mean help above 0; it says where candidates hurt
most (falling calm long and short: 52 candidates, 9 above 0). The kind explains nothing beyond luck, but it barely
varies: 77 of 114 are "price, trend", 104 use price alone; the test cannot judge kinds the search did not try. Fit
explains a real, smaller share (7 % alone, 15 % beside the box), and only together with the own Sharpe; the box does
not carry it (falling calm short is the least correlated box and the most harmful).

## Reading: which expected outcome
**None of E1-E4 exactly; closest to E3 with E1 as its complement.** The box explains most (16 %, luck 0.5 %, robust on
ranks), fit with own Sharpe adds a separate 15 % beside it, the kind nothing measurable (it does not vary). The earlier
rho -0.38 was read on the whole period; out of sample it is -0.23. Together, 33 % of the spread: two thirds remain
unexplained. And every factor ranks losses: 91 of 114 candidates lower v9's Sharpe on 19-32 whatever their box, kind
or fit.

## "Steer runs by fit", in plain words (a proposal only)
| Option | What it means | Gain | Effort | Risk |
|---|---|---|---|---|
| (a) The brief tells the writer what the portfolio holds | step 1 lists v9's strategies, boxes and kinds, and asks for ideas that do not move with them | unmeasured: a writer cannot see a correlation before the test; ideas could get less correlated and also worse (own Sharpe matters as much) | small (text from `portfolio.json` into the brief) | steers toward unusual but weak ideas; a prompt change that is hard to prove |
| (b) A run's tested ideas ranked by fit with quality | after step 4, each idea's margin (own Sharpe - correlation x portfolio Sharpe) on windows 1-18 enters `select_next`'s one score: which idea to refine next, not which to admit | rho +0.29 out of sample on 114 (luck under 1 %); 15 % of the spread beside the box | medium (one term in one score; the margin is already computed by the night loop aim's script) | admission by the same condition was rejected out of sample (`NIGHT_TEST_ADMISSION_SHARPE_DIRECTION_RUN.md`): here it only orders the search |
| (c) Box then fit | the direction avoids the boxes where candidates hurt most, and within a box ranks by (b) | the two together explain 28 % (adjusted) against 16 % and 7 % | (b) plus the box's mean help read on past windows | the box's harm was read on one split; its persistence across cuts is untested |

## Recommendation
**Do not build "steer by fit" yet; measure (c) across time first.** One measure-only run, like the bar-picking test's
rolling cuts 12-28: at each cut, rank the candidates by box (mean past help) then margin, and check that the top of
the ranking helps more after the cut than the rest. Reasons: the box and fit are the two factors beyond luck and they
are complementary; the kind cannot be judged until the search tries other kinds (a brief by kind is a separate
question: 104 of 114 use price alone); and all of this was read on one split with 23 positive cases, too few to
change a score shared by the loop. Untested: other portfolios than v9, other splits, the yearly measure.
