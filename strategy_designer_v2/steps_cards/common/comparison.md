# Comparison: one result, taken apart, set against what would have happened otherwise

(Shared definition. **Status: in force 2026-12-10 (the operator: "Go for both"; proposed 2026-12-09, topic 72); built as
`reasoning/comparison/`.** Notion B of topic 72. It gives one shape to the twelve measures made by hand on
2026-12-09: the expiry test, the market regime check, the move kept, the worst falls, the chance of confirmation, the
precursors.)

## Business objective, one question
**Is a result different from what would have happened otherwise, where, and is the difference more than chance?**

## What a comparison is
**A comparison is one measure of a subject, split by fixed dimensions, set against a baseline, on stated parts of the
history, with its expected outcomes written before it is read.** Standard practice: **performance attribution** (split
the result) with a **counterfactual baseline** (what the alternative would have earned) and an **out-of-sample
reading** (choose on one part, judge on another).
- It reads existing records only (the strategies' common records, their trades, the coins' prices). It runs no
  backtest and changes nothing; a change to what trades is a `change` (`change.md`).
- The same specification on the same records gives the same result (no randomness without a fixed seed).

## Its parts (the specification; each value from a fixed list)
| Part | What it is | Values |
|---|---|---|
| **subject** | whose result | `portfolio` (the version's daily return), `strategies` (each held strategy's daily return in the portfolio), `trades` (each strategy's trades) |
| **portfolio** | which version | a portfolio file (default: the live one, `trading-bot/portfolios/v8_24coins/portfolio.json`) |
| **measure** | what is measured | `mean` (per day; for trades, the mean realised return per trade), `sharpe`, `correlation` (a member's daily return with the subject's, or with the baseline's), `calmar`, `worst_fall`, `return` (chained), `share_of_losses` (a member's share of the subject's losses on the days split), `points` (the member's daily return added, in percentage points: the cells sum to the subject's; `portfolio_gap.md`), `best_gain` and `kept` (trades: the best close reached in the trade's direction, the share of it kept at the exit) |
| **split** | how it is taken apart (none, one or two; a regime split may name one element: `market_regime.trend`, `market_regime.agitation`, `coin_regime.trend`, `coin_regime.agitation`) | `period` (before / from a date), `year`, `window` (w1 to w32), `market` (the window's holding return up or down), `market_regime` (`regime.py` on the coins' equal-weight index, at the previous close), `coin_regime` (the coin's own, at the previous close), `strategy`, `coin`, `side`, `source_of_return` (`idea_category.md`), `fall` (the subject's deepest peak-to-trough falls, by rank), `coin_age` (`old`: coins with data before 2022; `new`: the others), `bars_held` (trades: 1, 2, 3 to 5, 6 or more bars), `box` (the coin's regime at the previous close and the side held: "falling agitated, long"), `portfolio_day` (the portfolio's own day: `loss day`, `gain day`; read after the fact, for a diagnosis) |
| **filter** | which part of the data | `coins`: `all` or `old` (coins with data before 2022); `sides`: `all`, `long`, `short`; `period`: `all`, `before` or `from` the period split's date |
| **baseline** | against what | `none` (descriptive), `holding` (the same coins held, equal weight, same days), `random_entry` (trades: the same coin, side, window and bars held, entered at a random bar, fixed seed), `other_part` (the same subject before against after a date) |
| **parts** | which history decides | `all`, or `choose` and `judge` (two date ranges: anything selected is selected on `choose` and read unchanged on `judge`) |
| **test** | how "more than chance" is read (no minimum count per member: the counts are shown, P6) | `none`, `sign_across` (members of the split lower against higher; two-sided sign test), `difference` (the mean difference with a t clustered by day) |
| **expected** | the outcomes, fixed before reading | a list of outcomes, each a rule on the result (e.g. "at least 12 of 17 lower, p under 0.05"); written in the test's plan (`reasoning/plan_test/`, its top-level `expected`: each `{"id", "rule", "verdict"}`, the verdict it gives the hypothesis when met), not in the specification the campaign runs (a proof may give the tool machine-readable outcomes under an optional `expected` key, which it checks; `reasoning/comparison/card.md`); with several splits, a rule names the reading (the split's values) it applies to |

## What each subject accepts (the tool's own check, `reasoning/comparison/helper/compare.py`, `read_spec`, is the one place)
| Subject | Measures | Baselines | Splits |
|---|---|---|---|
| `portfolio`, `strategies` | `mean`, `sharpe`, `correlation`, `calmar`, `worst_fall`, `return`, `share_of_losses`, `points` | `none`, `holding`, `other_part` | all but `bars_held` |
| `trades` | `mean`, `best_gain`, `kept` | `none`, `random_entry`, `other_part` | all |
The steps that write a specification (`plan_test`, `challenge`) check it with the tool's own function before handing it on.

## The result (one file)
The specification, then one table per split (rows: the split's values; columns: the measure, the baseline's measure,
their difference, the counts of days, members and episodes behind each cell), the test's value, and which expected
outcome the numbers meet (by the rule written, not by reading). Counts are always shown: a cell of one episode says
one episode.

## Rules
- **The subject is what the hypothesis's statement names** (the portfolio, its strategies, their trades), whatever its
  aspect: "the strategies weakened" is read strategy by strategy (a sign test across them), not on the portfolio.
- **Members and episodes are counted, not only days:** a difference resting on one fall says so.
- **No lookahead:** a split read "at the previous close" uses only data known then.
- **One frame per measure:** a portfolio measure is read on the version's own multipliers; a comparison never rescales
  the size (that is the judge's, `change.md`).

## What a comparison does not do
It does not change what trades, choose a strategy, write an idea, or judge a hypothesis (the reader does, from its
expected outcomes).
