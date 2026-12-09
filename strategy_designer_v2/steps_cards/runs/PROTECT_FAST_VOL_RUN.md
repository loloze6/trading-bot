# Protection: faster volatility. Does holding less when a coin's recent swing rises cut the worst fall more than the return? (2026-12-09; written before the measure)

Date: 2026-12-09, asked by the designer's session (session_012maTgWM76oDznqZN8sKFQE). MEASURE ONLY: a simulation on
finished records and daily closes; no backtest, no model call, nothing in `trading-bot/` changed, no component built.
Script and small outputs: `protect_fast_vol/`, run with a venv made from `trading-bot/requirements.txt`, on branch
`protect-fast-vol` (from `measure-rise-breaks`; it reuses `rise_breaks/rise_breaks.py`'s portfolio arithmetic).

## Why (the business question)
The operator (2026-12-09): "We do not need to predict a rise break, but lower the position (and possibly reduce the
gain, yes), protecting against a rise break." A protection is insurance: it costs some return in normal times and
pays when a rise breaks. It is worth it if it cuts the portfolio's worst fall proportionally more than its return:
the size follows the worst fall (`common/sizing.md`: size = accepted fall 40 % ÷ (2 × worst fall at the factors)), so
the return at the accepted fall can rise. A protection is a **component of a strategy** that lowers the forecast, and
so the position; never an engine rule. Here it is only simulated.
Context: `WORST_FALLS_RUN.md`, `RISE_BREAKS_RUN.md` (condition 4, the 10-day ÷ 60-day swing, was among the measures),
`MOVE_KEPT_RUN.md`: the worst days sit where the coin is stretched or its swing is rising.

**The question: if every strategy scaled its position on a coin by how much the coin's recent swing exceeds its usual
swing, would the live portfolio's Calmar be higher, on all years and on 2022-2026?**

## The words (fixed before measuring)
- **The portfolio:** the live file `trading-bot/portfolios/v8_24coins/portfolio.json` (15 strategies, 24 coins, its
  weights and multipliers, size 0.9357), after measured costs, account 538 USD, as `rise_breaks.py`'s `Book` reads it.
  **The baseline** (no protection) must reproduce `stage5_mock/expected_range.daily.csv.gz` ("after measured costs")
  day by day and the 21.38 % worst fall at the factors; checked first.
- **Today's sizing:** each position is already scaled by the coin's volatility on the strategy's last 60 bars
  (`common/sizing.md`, the position volatility factor). The protection comes on top of it.
- **The coin's swing over N days, at the previous close of day d:** the standard deviation of the coin's daily
  close-to-close returns over the N daily bars ending with bar d-1 (all N returns needed).
- **The protection factor** of coin c on day d: **swing 60 ÷ the larger of (swing 10, swing 60)**. It is 1 when the
  10-day swing is at or below the 60-day one, below 1 when it is above; it never exceeds 1, so the position never grows.
  Missing (fewer than 60 returns): 1.
- **Applied:** to every strategy of the portfolio on that coin-day: its return that day and its position at the
  previous close are multiplied by the factor. A change of the factor from one day to the next on a held position is a
  trade of |change| × the position at the previous close, charged at the measured cost (as `rise_breaks.py`).
- **The protection acts** on a coin-day when its factor is below 1. **Its share of days:** the share of the portfolio's
  held coin-days (a strategy at a weight > 0 held a position at the previous close or traded that day) on which it acts.
- **The measures** (on all years, 2016-01 to 2026-08, and on 2022-01-01 onward), each with and without:
  - **Calmar:** the yearly return ÷ the deepest fall of the daily equity (both at the file's size);
  - **the worst fall at the factors** (as the file's `sizing_source` measures it, `common/sizing.py` `factors`), and
    **the size that follows**: 40 % ÷ (2 × that fall);
  - **the yearly return at the accepted fall:** the daily returns rescaled from the file's size (0.9357) to the size
    that follows, compounded to a year;
  - **Sharpe:** mean daily return ÷ its standard deviation × √365;
  - **the share of days the protection acts;**
  - **the 5 deepest falls:** the baseline's 5 deepest (peak to trough, separate falls) and the protected portfolio's fall
    over the same dates; and the protected portfolio's own 5 deepest.
- **Sensitivity, to report only (never to choose):** the same with the 20-day swing in place of the 10-day.

## Why this cannot leak
The factor of day d reads daily closes of bars up to d-1 only (Kraken daily bars close at 23:59:59 UTC; bar d-1's
close is day d's previous close), and it is decided before day d's return. Its setting is fixed above, not tuned.

## Expected outcomes (written before any number is read)
1. **It protects:** Calmar higher on all years AND on 2022-26, and the worst fall at the factors lower. It is then a
   candidate component for the research to build and judge properly.
2. **It does not:** Calmar not higher on either. The reading says whether it cut the return more than the fall.
3. **Mixed:** higher on one span, not the other, or Calmar higher while the worst fall at the factors is not lower.

## Untested (stated before)
- A daily-close simulation: approximate for the two hourly strategies (028-04, 018-05), whose positions change inside
  the day; the factor is fixed for the whole day.
- The cap (position at most 2) and the safety stop are not modelled.
- One fixed setting (10 and 60 days); the 20-day variant only shows sensitivity.
- The worst falls are few (a handful of separate falls in ten years): a change in them is weak evidence.

## The measure (2026-12-09, `protect_fast_vol/`: `measures.csv`, `falls.csv`, `result.json`)
**Baseline check:** 3 864 days, all in common with `expected_range.daily.csv.gz`, largest daily difference 5e-10;
worst fall at the factors 21.38 %. Reproduced.

**One word made precise after the first run (no number tuned).** "The yearly return at the accepted fall" was first
computed as the live daily series rescaled by the new size. That mixes two frames: the worst fall at the factors
re-measures each coin's factor on the scaled records (`sizing.py` `factors`: each coin brought back to the reference
daily volatility), so a smaller average position is scaled back up there (mean coin factor 1.25 → 1.51). The return at
the accepted fall is therefore read in the factors' own frame: the records (engine costs only) at the re-measured coin
and correlation factors, times 40 % ÷ (2 × the worst fall at the factors). The baseline there makes 42.7 % a year (the
live series makes 46.7 %: measured costs and the live file's fixed coin factors differ).

| Measure | Baseline | Protected (10 d ÷ 60 d) | Sensitivity (20 d ÷ 60 d) |
|---|---|---|---|
| Calmar, all years | **2.71** | **2.31** | 2.44 |
| Calmar, 2022-26 | **1.52** | **1.23** | 1.32 |
| yearly return / deepest fall, all years | 46.7 % / 17.2 % | 36.8 % / 15.9 % | 39.6 % / 16.2 % |
| yearly return / deepest fall, 2022-26 | 26.2 % / 17.2 % | 19.6 % / 15.9 % | 21.4 % / 16.2 % |
| worst fall at the factors, all years | **21.4 %** | **23.4 %** | 22.9 % |
| worst fall at the factors, 2022-26 | 22.9 % | 25.0 % | 24.1 % |
| size that follows (40 % ÷ 2 × fall) | 0.936 | 0.854 | 0.875 |
| yearly return at the accepted fall, all years | 42.7 % | 38.1 % | 39.1 % |
| yearly return at the accepted fall, 2022-26 | 19.6 % | 16.4 % | 17.2 % |
| Sharpe, all years / 2022-26 | 2.20 / 1.47 | 2.20 / 1.38 | 2.21 / 1.40 |
| share of held coin-days it acts | 0 | 36.9 % (mean factor 0.92) | 41.8 % (0.93) |
| share of days it acts on some held coin | 0 | 78 % | 81 % |

**The baseline's 5 deepest falls, and the protected portfolio over the same dates:**

| # | Peak → trough | Baseline | Protected | Sensitivity |
|---|---|---|---|---|
| 1 | 2025-07-22 → 2026-05-17 (10 months) | 17.2 % | 15.9 % | 16.2 % |
| 2 | 2022-11-05 → 2022-11-09 (4 days) | 13.4 % | 10.1 % | 11.6 % |
| 3 | 2017-01-04 → 2017-01-11 | 12.5 % | 8.6 % | 8.7 % |
| 4 | 2016-06-16 → 2016-06-22 | 12.5 % | 9.7 % | 11.1 % |
| 5 | 2017-03-16 → 2017-03-18 | 12.3 % | 6.9 % | 8.9 % |

The protected portfolio's own 5 deepest: 15.9 % (2025-26), 11.0 % (2019-06 → 2019-12), 10.9 % (2020-02 → 2020-03),
10.2 % (2022-06 → 2022-11), 9.7 % (2016-06).

## The reading
**Outcome 2: it does not protect.** Calmar is lower on all years (2.71 → 2.31) and on 2022-26 (1.52 → 1.23), and the
worst fall at the factors is higher (21.4 % → 23.4 %). **It cut the return more than the fall:** the yearly return
-21 % (46.7 → 36.8 %), the deepest fall -8 % (17.2 → 15.9 %); at the accepted fall the account makes 38.1 % a year
instead of 42.7 %. Sharpe is unchanged (2.20): it lowers risk and return in proportion on ordinary days, and gives no
edge. The sensitivity (20 days) says the same, a little milder.

What it shows: the protection does its job on the **fast** falls: the four short crashes (2 to 7 days) are cut by
25 % to 45 %. But the portfolio's **deepest fall is a slow one** (2025-07 → 2026-05, ten months) where the coins'
swing does not jump, and it is cut by 8 % only, while the insurance is paid on 37 % of held coin-days. Once the
coin factors bring the volatility back to the reference, that slow fall weighs more, and the worst fall at the
factors rises. So the worst fall that sets the size is not a breaking rise with a swing spike; it is a grind.

Step back (a practitioner's next change, not done here): the aspect not yet measured is **what the 2025-07 → 2026-05
fall is made of** (which strategies and coins, how many days, whether it is many small losses or a few large ones).
A protection that answers it would read something slow (e.g. a strategy's own recent losses over weeks), not a
day-to-day swing. Proposed to the designer, not built.

Untested, as stated: daily-close simulation (approximate for 028-04 and 018-05); cap and safety stop not modelled;
one fixed setting; the deepest falls are few (5 shown, one of them sets the size).
