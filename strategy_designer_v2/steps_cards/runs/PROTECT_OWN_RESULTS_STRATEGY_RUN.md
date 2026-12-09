# Protect, own results per strategy: does halving a strategy that has lost over its last 60 days protect the live portfolio? (2026-12-09; written before the measure)

Date: 2026-12-09, asked by the designer's session (session_012maTgWM76oDznqZN8sKFQE). MEASURE ONLY: a simulation on
finished records and daily closes; no backtest, no model call, nothing in `trading-bot/` changed, no component built.
Script and small outputs: `protect_own_results_strategy/`, run with a venv made from `trading-bot/requirements.txt`, on
branch `protect-own-results-strategy` (from `protect-keep-gain`, whose `protect_keep_gain/protect_keep_gain.py` and
`rise_breaks/rise_breaks.py` `Book` it reuses, unchanged). Same frame as `PROTECT_KEEP_GAIN_RUN.md`, so the results
compare.

## Why (the business question)
Three protections were tested on the live portfolio (`PROTECT_KEEP_GAIN_RUN.md` and its two siblings):
| Protection | Calmar all years / 2022-26 | Worst fall at the factors | Result |
|---|---|---|---|
| none | 2.711 / 1.521 | 21.38 % | baseline |
| keep the gain | 2.763 / 1.600 | 20.54 % | protects modestly |
| faster volatility | 2.31 / 1.23 | 23.4 % | does not |
| stretched rise | 2.460 / 1.264 | 22.30 % | does not |

Two lessons: (a) the sizing brings the portfolio back to one reference swing before the fall is measured, so a
protection helps only if it cuts the fall **per unit of swing**; (b) the fall that sets the size is a slow 10-month
bleed (2025-07 to 2026-05, 12 of 15 strategies losing): not a crash, and no swing or stretch measure sees it.

A protection that reacts to the strategy's own results fits a slow bleed: a strategy that has stopped working holds
less until it works again. It does not predict. The operator's rule: a protection is a **component of a strategy** that
lowers the forecast, never a hard-coded engine rule; here it is only simulated.

**The question: if every strategy of the live portfolio held half its positions while its own result over its last 60
days is below zero, would the portfolio's Calmar be higher, on all years and on 2022-2026, and its worst fall at the
factors lower?**

## The words (fixed before measuring)
- **The portfolio, the baseline, a position, the measured cost:** as in `PROTECT_KEEP_GAIN_RUN.md` (the live file
  `trading-bot/portfolios/v8_24coins/portfolio.json`, 15 strategies, 24 coins, after measured costs at 538 USD,
  `rise_breaks.py`'s `Book`). The baseline must reproduce `runs/stage5_mock/expected_range.daily.csv.gz` "after measured
  costs" and the 21.38 % worst fall at the factors; checked first.
- **A strategy's daily result on day d:** the sum, over the portfolio's coins, of the strategy's record return on that
  coin-day (`ret`, its book as the portfolio holds it, before the portfolio's weights and the coin multipliers; a coin
  with no record that day counts 0). It is the strategy's own record at full size: the protection's own halving does
  not enter it (no feedback loop; the strategy judges its signal, not its scaled book).
- **Its recent result on day d:** the sum of its daily results over the 60 calendar days d-60 to d-1 (read at the
  previous close). Defined only from the 60th day after the strategy's first record day; before that, no halving.
- **Halved on day d:** its recent result on day d is below 0 (strictly). Then **every position of that strategy, on
  every coin, is at scale 1/2 on day d**, else 1. The scale multiplies that strategy's part of the coin-day (its
  return, its recorded trades, its position), as `rise_breaks.py` scales a strategy.
- **The cost of the extra trading:** a change of scale between two days on a position held at the previous close is a
  trade of |change| × that position, charged at the measured cost (`Book.daily`, unchanged).
- **One setting for all strategies:** 60 days, threshold 0, scale 1/2. Not tuned.
- **Sensitivity (reported only, never to choose):** 30 days, everything else the same.
- **Both together:** this protection and keep-the-gain (the setting of `PROTECT_KEEP_GAIN_RUN.md`: halve a position
  that gave back half of a best gain of at least one 20-day daily volatility) applied at once; the two scales multiply
  (1/4 when both act), as two components that each lower the forecast would.

Why this can't leak: the recent result of day d sums the strategy's record returns of days d-60 to d-1, each realised
at a close at or before the previous close (day d-1's close); the scale of day d is therefore known before day d's
return. The setting is fixed here, not chosen on the data.

## The measures (against the baseline, on all years and on 2022-2026)
- **Calmar:** yearly return ÷ the deepest fall, of the portfolio's daily return after measured costs.
- **The worst fall at the factors** (`Book.factors_fall`) and **the size that follows:** 0.40 ÷ (2 × that fall).
- **Sharpe:** mean ÷ standard deviation of the daily return × √365.
- **The yearly return at the accepted fall**, the method of `protect_keep_gain.py`: the portfolio rerun with the file's
  `size` replaced by the size that follows (every coin multiplier × new size ÷ file size, the same arithmetic, units
  rounded at that size), its yearly return over the span. Baseline: 46.7 % all years, 26.2 % 2022-26.
- **The share of days it acts:** of the portfolio days, the share with at least one strategy halved; per strategy, the
  share of its days (from its 60th day) halved, and the share of its held strategy-coin-days halved.
- **The 5 deepest falls:** the baseline's 5 deepest separate falls (the 2025-07 to 2026-05 bleed first), their depth
  without and with the protection on the same dates; and the protected portfolio's own 5 deepest.
- The same for the 30-day sensitivity and for both together.

## Expected outcomes (written before the numbers)
| # | Outcome | Shown by |
|---|---|---|
| (1) It protects | Calmar higher on all years AND on 2022-26, and the worst fall at the factors lower |
| (2) It does not | Calmar not higher on both; said whether it cut return more than fall |
| (3) Mixed | anything else (e.g. Calmar higher on one span only, or higher Calmar with a higher worst fall at the factors) |

**What I expect most (before the numbers): (3), leaning (1) on 2022-26.** For: in the bleed, 12 of 15 strategies lost
for months, so after its first 60 days most of the portfolio would be at half, and the second half of the bleed would
be taken at half size. Against: a 60-day sum is negative often in normal times too (a strategy with a Sharpe near 1
alone loses over 60 days roughly a quarter to a third of the time), so it halves good strategies in their ordinary dips
and misses the rebound that follows; and the sharp falls of a few days (2017, 2022-11) are not seen at all. The worst
fall at the factors is measured on the factors' own records, where the bleed is again the deepest: I expect it lower,
but the cut per unit of swing small. On all years I expect Calmar about flat or lower (the 2016-21 dips are short).
Both together: I expect them to add partly (they act on different things: one on a position's give-back, one on a
strategy's months), not fully.

## Untested (written before)
- A **daily-close simulation**: approximate for the intraday strategies (018-05, 026-03, 026-04 hourly; 092-01
  4-hourly): the scale acts at daily closes only.
- **No cap** (3 × the account) **or safety stop** modelled (as `expected_range.py`).
- **One setting** (60 days, threshold 0, scale 1/2), plus the 30-day variation reported only.
- **Few falls:** the worst falls are a handful of episodes; the 5 deepest are read one by one, not as a statistic.
- The recent result counts every coin of the portfolio equally (before the coin multipliers); a strategy whose coins
  have different multipliers is judged on its unweighted sum.
