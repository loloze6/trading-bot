# Worst falls: where exactly do the live portfolio's worst falls come from? (2026-12-09; written before the measure)

Date: 2026-12-09, asked by the designer's session (session_012maTgWM76oDznqZN8sKFQE). MEASURE ONLY: readings of
finished records; no backtest, no model call, nothing in `trading-bot/` changed, no component designed or built.
Script and small outputs: `worst_falls/`, run with a venv made from `trading-bot/requirements.txt`, on branch
`measure-worst-falls` (from `ccr-6624e33e-aakrpv`).

## Why (the business question, the operator, 2026-12-09)
The portfolio's worst fall limits its size (`common/sizing.md`, factor 4): size = accepted fall ÷ (2 × worst fall at
the factors); today 40 % ÷ (2 × 21.4 %) = 0.94. A smaller worst fall puts more money on every winning strategy. The
operator's way to get it: a **component of a strategy** that lowers the forecast, and so the position, in the
conditions where the portfolio loses, weighted with the other strategies; never a rule hard-coded in the engine. The
judge is Calmar (yearly return ÷ deepest fall), with and without the change. Before anyone designs such a component:
**where exactly do the worst falls come from?** This run describes; it does not design.

## The words (fixed before measuring)
- **The portfolio:** the live file `trading-bot/portfolios/v8_24coins/portfolio.json` (15 strategies, 24 coins, the
  file's multipliers: size × coin scalar × correlation factor). Its daily return is computed exactly as
  `runs/stage5_mock/expected_range.py` does (v8's records, rule-5 weights, each coin's combined return, the coins
  averaged day by day, rounded to the venue's units at 538 USD, **after measured costs**). Check before anything else:
  the total reproduces the column "after measured costs" of `runs/stage5_mock/expected_range.daily.csv.gz`.
- **A strategy's (or a coin's) part of a day:** the day's portfolio return is a mean over coins of a sum over
  strategies, and every term (gross return, rounding ratio, cost on the traded share) is linear in each strategy's
  weighted return and trade; so the day's return splits exactly into one part per strategy and coin. Over several days
  the parts are **summed** (not compounded); the gap between the sum and the compounded fall is reported.
- **A fall:** a peak-to-trough episode of the portfolio's equity: the 5 deepest, not overlapping (each episode runs
  from its peak to the recovery of that peak; `runs/market_regime_check/market_regime_check.py`'s `falls`). Its days:
  from the day after the peak to the trough.
- **A down window from 2022:** a test window of `04_backtest/windows/research_2016.json` (window n = row n of
  `orchestration/portfolio_analysis/v21/periods.csv`) from 2022 on, where `holding_return` < 0 (holding the coins
  lost). Its days: the window's test dates. (periods.csv was made on v21; only its windows and its holding return are
  used here, both facts of the market, not of v21.)
- **The loss of a fall:** the sum of the strategies' parts over its days (net). **A strategy's share of the loss:** its
  part ÷ the net loss (a strategy that gained in the fall has a negative share). **Gross losses:** the sum of the parts
  of the strategies that lost; **the top 4's share** = the 4 largest losers' parts ÷ gross losses (at most 100 %). The
  same for coins (top 6 of 24, a quarter, as the coin reading guide).
- **A strategy's share of the positions in a fall:** its summed absolute allocation (weight × position at the previous
  close × the coin's multiplier) over the fall's coin-days ÷ the same for all strategies. "In about their share" =
  the top 4 losers' share of the loss within 15 points of their share of the positions.
- **Conditions of a losing position** (each coin-day part is read in):
  - **the coin's regime at the previous close:** the coin's daily regime by the regime contract
    (`orchestration/combine/helper/boxes.py`, `daily_regimes`: `common/regime.md`'s rule on the coin's daily closes),
    at the close the position was held from. (The common records' `chart_bars` carry no regime column; this is the one
    place the workflow reads a coin's own daily regime: `common/direction.md`.) None = not ready or unknown.
  - **the market's state at the previous close:** `market_regime_check.py`'s market regime (the regime rule on the
    equal-weight index of the live file's coins), at the previous close.
  - **long or short:** the sign of the strategy's position at the previous close.
  - **the forecast's size:** |forecast| at the previous close, from the record's `forecast` column (the last bar of
    the previous day), in bins 0-5, 5-10, 10-15, 15-20 (20 is the cap).
  For each condition: its share of the falls' gross losses, against its share of the positions in the falls and over
  all days (the base rate). And per forecast bin: the return per unit of position in the falls and over all days
  (does a bigger forecast lose more per unit? `topics/48_trades-one-by-one.md` point 2 found it does not change a daily
  bet's quality).
- **Leave-one-out on the live portfolio:** each of the 15 strategies removed in turn; the weights of the 14 others
  recomputed by rule 5 (1 ÷ the number of strategies in its most crowded box, `combine.choose` on the 14, as
  `NIGHT_ADMISSION_GAIN_RUN.md` did) and **no other candidate considered** (no search). Held fixed: the file's
  multipliers, the coins, the costs, the days. Reported: yearly return, worst fall, **Calmar** (yearly ÷ worst fall),
  and the worst fall at the factors recomputed on the 14 (`combine/helper/sizing.py`, `factors`) with the size it would
  give (40 % ÷ (2 × that fall)), against the live portfolio's.

## Expected outcomes (written before the numbers; the 60 % and "4 of 15" are a reading guide, fixed here)
| # | Outcome | What it looks like | What it means for the lever |
|---|---|---|---|
| (1) Concentrated | In most falls (at least 3 of the 5 deepest, and most down windows), at most 4 of 15 strategies carry at least 60 % of the gross losses, **more** than their share of the positions (by more than 15 points), the same strategies recurring, in identifiable conditions (a regime, a side or a forecast level holding most of the loss and clearly more than its share of the positions) | a few strategies lose out of proportion, in a recognisable state | a component on those strategies is the lever. It would need to see: the condition (e.g. the coin's or the market's regime at the previous close) before the losses, on dates other than these falls, and its removal of those positions must keep the strategies' gains elsewhere (judged by Calmar on other years) |
| (2) Spread | The top 4's share of the gross losses is under 60 %, or within 15 points of their share of the positions, in most falls: every strategy loses about in proportion to what it holds | the falls are the portfolio's whole exposure meeting a bad market | no single strategy's component fixes it; the lever is the whole portfolio's exposure in those conditions |
| (3) Mixed | Concentrated in some falls and spread in others, or concentrated but on different strategies each time, or concentrated in strategies with no common condition | | read fall by fall: a component may help some falls only |

The same reading for coins: concentrated if 6 of 24 coins carry at least 60 % of a fall's gross losses beyond their
share of the positions.

**What we expect most (before the numbers): (3) Mixed, leaning (2).** Many of v8's strategies bet on rebounds after
falls and hold longs; a broad crypto sell-off should hit all the long positions at once, so we expect the losses to
sit in one identifiable condition (long positions, in falling or agitated markets), spread across strategies roughly
by the positions they hold, with one or two falls driven by a single heavy strategy. Leave-one-out: we expect no single
removal to lower the worst fall at the factors by more than a fifth, and the removals that lower it most to also lower
the yearly return (Calmar about unchanged).

## What this cannot show (written before)
- The deepest falls are 5 episodes: this describes them, it does not prove a pattern. A condition read on them is a
  hypothesis; a component chosen on these falls must be judged on other years (dates not used to choose it).
- The parts are summed, not compounded (the gap is reported).
- Leave-one-out with fixed multipliers: the yearly return and the worst fall move with the scale; Calmar is nearly
  scale-free; the worst fall at the factors is the number that sets the size.
- The records' arithmetic has neither the cap (3 × the account) nor the safety stop (as `expected_range.py`).

## Reading
(to be written after the measure)
