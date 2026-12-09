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

## Reading (live file, 24 coins, 3,864 days 2016-01-02 to 2026-08-31, 538 USD, after measured costs)
Outputs in `worst_falls/`: `result.json` (episodes, conditions, checks), `falls_by_strategy.csv`, `falls_by_coin.csv`,
`conditions.csv`, `forecast.csv`, `loo.csv`. Script: `worst_falls/worst_falls.py`.

**Checks.** The daily total reproduces `expected_range.daily.csv.gz` "after measured costs" on all 3,864 days (largest
difference 5e-10). Rule 5 on the 15 gives the file's weights. The leave-one-out's base gives the file's worst fall at
the factors, 21.38 % (size 0.9355; the file 0.9357), measured as the file's `sizing_source` was: on the 19 coins with
common records (the 5 final coins have none there). The fall that sets the size is the same episode as fall 1 below
(2025-07-22 to 2026-05-17, 21.38 % at the factors). At the file's multipliers the portfolio makes +46.7 % a year,
worst fall 17.2 %, **Calmar 2.71**.

**Outcome: (3) Mixed.** Two strategies lose out of proportion in almost every episode, but no measured condition (the
coin's regime, the market's, the forecast's size) marks the losing days: the losses sit in each condition about in its
share of the positions. And the deepest falls are not in falling markets.

**1-2. The falls and who made them** (top 4 losers' share of the gross losses / their share of the positions;
"concentrated" = at least 60 % and more than 15 points above their positions, the guide fixed before)
| Episode | Days | Fall | Coins | Strategies that lost | Top 4: losses / positions | By the guide |
|---|---|---|---|---|---|---|
| fall 1: 2025-07-23 to 2026-05-17 | 299 | 17.2 % | 24 | 12 of 15 | 73 % / 38 % | concentrated |
| fall 2: 2022-11-06 to 11-09 | 4 | 13.4 % | 23 | 11 | 70 % / 71 % | spread |
| fall 3: 2017-01-05 to 01-11 | 7 | 12.5 % | 3 | 10 | 63 % / 45 % | concentrated |
| fall 4: 2016-06-17 to 06-22 | 6 | 12.5 % | 3 | 8 | 77 % / 68 % | spread |
| fall 5: 2017-03-17 to 03-18 | 2 | 12.3 % | 3 | 9 | 63 % / 57 % | spread |
| 8 down windows from 2022 (holding lost 14 % to 46 %) | 120 each | portfolio: +7.5 % to -8.9 % | 20-24 | 5 to 11 | 69-98 % / 31-58 % | all 8 concentrated |
Deepest falls: concentrated in 2 of 5 (the guide asked 3). Down windows: concentrated in 8 of 8, but in 5 of them the
portfolio **gained** (holding the coins lost; the shorts earned); it lost only in windows 21, 30 and 31 (-2.8 %, -8.9 %,
-2.7 %, the last two inside fall 1). Three of the five deepest falls are 2016-2017 crashes when only 3 coins traded.

**The same two strategies every time:** 001-01.a1.c1 (high RSI, trend continues, long) is among the top 4 losers in
13 of 13 episodes, 018-05.b1 (hourly plunge in an uptrend rebounds, long) in 12 of 13, 031-01.g1.g1.g2.g1.d1 (Thursday
rise into the weekend) in 8 of 13. In fall 1 (the one that sets the size): 001-01 26 % of the losses on 12 % of the
positions, 018-05 24 % on 15 %, 031-01...d1 14 % on 4 %; while 032-01 (calm chop, 31 % of the positions) carries 6 %
and 030-03 gained. Across the 13 episodes 001-01 and 018-05 lose about twice their share of the positions.

**Coins:** the top 6 of 24 coins carry 50 % / 51 % of the losses in falls 1 and 2 (on 23 % / 36 % of the positions):
under the 60 % guide. In the down windows 57-100 %, but different coins each time (no coin recurs outside the overlap
of window 30 with fall 1). Not concentrated on coins.

**3. Conditions** (share of the losses / share of the positions, in the episode)
- **The coin's regime:** about in proportion everywhere. Fall 1: falling calm 31/33, choppy calm 26/22, unknown 21/20,
  rising calm 13/15. Fall 2: choppy calm 41/36, falling calm 34/42. Falls 3-5 (2016-17): rising calm and agitated.
- **The market's state:** fall 1 spread over falling calm 33/39, rising calm 32/26, unknown 29/29; fall 2 and 3
  choppy calm (100 %), fall 4 rising calm, fall 5 rising agitated. **No deepest fall came in a falling market**; the
  falling-market windows of 2022 were gains.
- **Side:** the losses are long: 98-100 % in falls 2-5 (on 89-100 % long positions), 72 % in fall 1 (on 69 %). Long is
  the portfolio's exposure (78 % of all positions), so in proportion.
- **The forecast's size:** the share of the losses by |forecast| bin follows the positions (fall 1: 15-20 holds 29 % of
  the losses on 26 % of the positions; fall 2: 22/28; fall 5: 69/71), except fall 3 (57/38). Per unit of position, a
  long at 15-20 lost 176 bps in the deepest falls against 74-107 for the lower bins, but earned 123 bps against 62-66 on
  all other days: a bigger move both ways, the same quality, as topic 48 point 2 found. The forecast's size does not
  mark the falls.

**4. Leave-one-out** (rule 5 on the 14 others; the file's multipliers; `loo.csv`)
| Removed | Yearly | Worst fall | Calmar | Worst fall at the factors | Size it gives |
|---|---|---|---|---|---|
| none (the live file) | 46.7 % | 17.2 % | 2.71 | 21.4 % | 0.94 |
| 018-05.b1 | 42.7 % | 14.1 % | **3.04** | 19.1 % | 1.05 |
| 074-01.b1.d2 | 45.5 % | 15.7 % | 2.89 | 19.7 % | 1.01 |
| 031-01.g1.g1.g2.g1.d1 | 46.9 % | 16.5 % | 2.85 | 20.1 % | 1.00 |
| 001-01.a1.c1 | 38.0 % | 14.3 % | 2.65 | 20.7 % | 0.97 |
| the 11 others | 44.9 % to 51.2 % | 16.5 % to 20.0 % | 2.53 to 2.78 | 20.9 % to 22.7 % | 0.88 to 0.96 |
No single removal lowers the worst fall at the factors by more than 11 % (018-05: 21.4 to 19.1); 001-01, the most
recurring loser, also pays most (removing it costs 8.7 points a year, Calmar slightly down). As expected before: Calmar
moves within 2.5 to 3.0. `NIGHT_ADMISSION_GAIN_RUN.md` found a strategy's leave-one-out gain on one half says nothing on
the other (018-05: +17.0 points on 2016-21, -2.7 on 2022-26), so these are descriptions, not reasons to remove.

## Against the expectation
Expected (3) leaning (2), losses in long positions in falling or agitated markets. Found (3), but not as expected: the
losses are long, yet **not** in falling or agitated markets (calm, rising or choppy at the previous close), and they
are concentrated on two strategies (001-01, 018-05) more than expected.

## What this means for the lever (not a design)
- A component that cuts positions "in a falling regime" would not have touched these falls: no measured regime holds
  more than its share of the losses, and the falling-market windows were gains.
- The recurring losers are two long strategies that bet an up move goes on or rebounds; they lose when a rise breaks.
  A component on them would need to see the break **before** it, from data at the previous close, on dates other than
  these falls. None of the conditions measured here does.
- Fall 1, the one that sets the size, is a slow 10-month bleed (12 of 15 strategies lose), not a crash; falls 2-5 are
  2-7-day crashes with every position long.

## Untested (what this does not show)
- 5 falls (3 of them on 3 coins in 2016-17) and 8 windows: this describes, it does not prove. A component chosen on
  them must be judged on other years.
- Conditions not measured: the strategy's own recent losses (topic 48 point 5: losses cluster per coin but are not a
  signal at entry), the coins' correlation with each other, the speed of the fall, funding, volume.
- The parts are summed, not compounded (fall 1: -16.7 % summed, -17.2 % compounded).
- No cap (3 × the account) and no safety stop in this arithmetic.
- The leave-one-out with the file's multipliers held fixed; only the worst fall at the factors is recomputed.

## Next aspect to investigate (proposed, not done)
By the dead-end rule, the aspect not yet measured that fits the finding: **what precedes 001-01's and 018-05's losing
days** (their own run of losses, the coin's move in the last days, the spread of all coins falling at once), measured
on the first half and read on the second, before any component is designed.
