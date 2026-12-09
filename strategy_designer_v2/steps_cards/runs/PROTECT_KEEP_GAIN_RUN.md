# Protect, keep the gain: does halving a position that gives back half its gain protect the live portfolio? (2026-12-09; written before the measure)

Date: 2026-12-09, asked by the designer's session (session_012maTgWM76oDznqZN8sKFQE), one of three protection sessions
sharing one frame so their results compare. MEASURE ONLY: a simulation on finished records and daily closes; no
backtest, no model call, nothing in `trading-bot/` changed, no component built. Script and small outputs:
`protect_keep_gain/`, run with a venv made from `trading-bot/requirements.txt`, on branch `protect-keep-gain` (from
`measure-rise-breaks`, whose `rise_breaks/rise_breaks.py` `Book` it reuses).

## Why (the business question)
The operator's theory (2026-12-09): *"We do not need to predict a rise break, but lower the position (and possibly
reduce the gain, yes), protecting against a rise break."* A protection is insurance: it costs some return in normal
times and pays when a rise breaks. It is worth it if it cuts the portfolio's worst fall proportionally more than its
return: the size follows the worst fall (`common/sizing.md`, max drawdown factor: size = accepted fall 40 % ÷ (2 × the
worst fall at the factors)), so the return at the accepted fall can rise. The operator's rule: a protection is a
**component of a strategy** that lowers the forecast, and so the position; never a hard-coded engine rule. Here it is
only simulated.

Context: `RISE_BREAKS_RUN.md` found no condition at the previous close that foretells the two recurring losers' bad
days; the worst days sit where the coin is stretched or its swing is rising (bigger moves both ways).
`MOVE_KEPT_RUN.md` (branch `measure-move-kept`): long daily trades of 3+ bars in down windows reach about +6 % at best,
then end at -1 %. This protection acts on exactly that: a move that paid and is being given back.

**The question: if every strategy of the live portfolio held half its position on a coin once that position had given
back half of its best gain, would the portfolio's Calmar be higher, on all years and on 2022-2026, and its worst fall
at the factors lower?**

## The words (fixed before measuring)
- **The portfolio:** the live file `trading-bot/portfolios/v8_24coins/portfolio.json` (15 strategies, 24 coins, its
  multipliers), after measured costs at 538 USD, as `rise_breaks.py`'s `Book` computes it. **The baseline** (no
  protection) must reproduce `runs/stage5_mock/expected_range.daily.csv.gz` "after measured costs" and the 21.38 % worst
  fall at the factors; checked first.
- **A position** (of a strategy on a coin): the record's position held at a daily close (the position at the close of
  day t = the record's `prev_pos` of day t+1). Its **direction**: its sign. It **opens** at the first close at which it
  is held after a close with no position or with the other sign; it **ends** at the first close with no position or the
  other sign. A change of size with the same sign is the same position.
- **Its entry close:** the coin's daily close at the close it opens (a daily approximation: an hourly strategy may have
  entered inside the day).
- **Its open gain at close t:** direction × (close t ÷ entry close − 1). **Its best gain:** the highest open gain over
  the closes from the entry close to t. **A new best close:** a close whose open gain is strictly above the best gain
  before it.
- **The coin's daily volatility at close t:** the standard deviation of the coin's daily close-to-close returns over
  the 20 days ending at close t (20 returns).
- **The protection triggers at close t** when the position is held at close t, its best gain ≥ the coin's daily
  volatility at t, and its open gain ≤ (1 − 1/2) × its best gain (it has given back half or more of its best gain).
- **Halved after close t** (the state): the position is held at close t and either it triggers at t, or it was halved
  after close t−1, is the same position, and close t is not a new best close. So the halving lasts until the position
  ends or changes sign, or a new best close is made (then it may trigger again later, by the same rule).
- **The scale of day d** (per strategy and coin): 1/2 when halved after close d−1, else 1. It multiplies that strategy's
  part of the coin-day (its return, its recorded trades, its position), as `rise_breaks.py` scales a strategy.
- **The cost of the extra trading:** a change of scale between two days on a position held at the previous close is a
  trade of |change| × that position, charged at the measured cost, as `rise_breaks.py` (`Book.daily`) charges it.
- **Applied to every strategy** of the portfolio, per strategy and coin; one setting for all.
- **The sensitivity variation (reported only, never to choose):** given back a third (open gain ≤ (1 − 1/3) × best
  gain), everything else the same.

Why this can't leak: the state after close t reads the coin's closes up to t and the record's positions held at closes
up to t (`prev_pos` of day t+1 is the position at close t, decided by the strategy from data up to t); the scale of day
d is the state after close d−1, so it is known before day d's return. The setting is fixed here, not chosen on the
data.

## The measures (against the baseline, on all years and on 2022-2026)
- **Calmar:** yearly return ÷ the deepest fall, of the portfolio's daily return after measured costs.
- **The worst fall at the factors** (factors 2 and 3, `sizing.factors`, on the common records' coins, as the file's
  `sizing_source` measured it; `Book.factors_fall`), and **the size that follows:** 0.40 ÷ (2 × that fall).
- **The yearly return at the accepted fall:** the portfolio rerun with the file's `size` replaced by the size that
  follows (the same arithmetic, units rounded at that size), its yearly return. The baseline at its own size (0.9355).
- **Sharpe:** mean ÷ standard deviation of the daily return × √365.
- **The share of days the protection acts:** of the strategy-coin-days held at the previous close, the share at scale
  1/2; and the share of portfolio days with at least one halved position.
- **The 5 deepest falls:** the baseline's 5 deepest separate falls (peak to trough, each ending at recovery), their
  depth without and with the protection on the same dates; and the protected portfolio's own 5 deepest.

## Expected outcomes (written before the numbers)
| # | Outcome | Shown by |
|---|---|---|
| (1) It protects | Calmar higher on all years AND on 2022-26, and the worst fall at the factors lower. It is then a candidate component for the research to build and judge properly |
| (2) It does not | Calmar not higher on both; said whether it cut return more than fall |
| (3) Mixed | anything else (e.g. Calmar higher on one span only, or higher Calmar with a higher worst fall at the factors) |

**What I expect most (before the numbers): (2), leaning (3).** A give-back rule is a trailing exit: it exits trends
early and pays on reversals. The portfolio's strategies have their own exits, and `RISE_BREAKS_RUN` found the big
losing days come with big winning days (a bigger move both ways); halving after a give-back of half also halves the
re-acceleration that often follows a pullback in a trend. The deepest falls are market-wide breaks, sharp over a few
days; a position must first give back half its gain at a daily close before it is halved, so much of the first fall's
day is taken unprotected. I expect it to cut the return about as much as the fall, Calmar about flat; on 2022-26
(choppier) it may help a little.

## Untested (written before)
- A **daily-close simulation**: approximate for the two hourly strategies (028-04, 018-05), whose entries, exits and
  give-backs happen inside the day; the entry close and the scale act only at daily closes.
- **The cap** (3 × the account) and **the safety stop** are not modelled (as `expected_range.py`).
- **One fixed setting** (half, after one daily volatility, 20 days), plus one stated variation; no other setting.
- **The worst falls are few** (a handful of market episodes); the 5 deepest are read one by one, not as a statistic.
- Scaling a coin-day's whole part by the day's scale also scales a trade that opens a new position inside that day
  (when the position ends or flips intraday); a small approximation, as in `rise_breaks.py`.
