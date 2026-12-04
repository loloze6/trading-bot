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
