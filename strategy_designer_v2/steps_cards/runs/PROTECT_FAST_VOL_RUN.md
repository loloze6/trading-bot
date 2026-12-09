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

## The measure
(below, after the run)
