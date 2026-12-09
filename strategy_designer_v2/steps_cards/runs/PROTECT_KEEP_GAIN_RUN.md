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

## Reading (2026-12-09, about 21:45 Paris; live file, 24 coins, 3,864 days 2016-01-02 to 2026-08-31, 538 USD)
Outputs in `protect_keep_gain/`: `measures.csv` (the measures, three variants), `falls.csv` (the 5 deepest falls),
`acts.csv` (share of each strategy's held days halved), `result.json` (all of it). Script:
`protect_keep_gain/protect_keep_gain.py` (about 15 s; rerun twice, identical files). The state rule checked by hand on
a 10-day toy path (halved when the gain fell from +20 % to +9 %, held at +12 %, released at a new best +25 %).

**Check.** The baseline reproduces `expected_range.daily.csv.gz` "after measured costs" on all 3,864 days (largest
difference 5e-10); worst fall at the factors 21.38 %, size that follows 0.9355 (the file's `size` is 0.9357).

**Outcome: (1) it protects**, by the card's rule: Calmar higher on all years and on 2022-26, the worst fall at the
factors lower. Against the expectation ((2) leaning (3)). But the gain to the account is small: see the last row.

| | No protection | **Given back a half** (the setting) | Given back a third (sensitivity) |
|---|---|---|---|
| Calmar, all years | 2.711 | **2.763** (+1.9 %) | 2.768 |
| Calmar, 2022-26 | 1.521 | **1.600** (+5.2 %) | 1.597 |
| Yearly return, all years / 2022-26 (at the file's size) | 46.7 % / 26.2 % | 44.9 % / 26.0 % | 43.8 % / 25.3 % |
| Deepest fall, all years (= 2022-26's) | 17.24 % | 16.23 % | 15.83 % |
| Worst fall at the factors, all years | 21.38 % | **20.54 %** (-3.9 %) | 20.28 % |
| Worst fall at the factors, 2022-26 | 22.91 % | 22.20 % | 21.92 % |
| Size that follows (40 % ÷ (2 × fall)) | 0.9355 | 0.9737 | 0.9862 |
| Sharpe, all years / 2022-26 | 2.204 / 1.474 | 2.214 / 1.544 | 2.207 / 1.536 |
| **Yearly return at the accepted fall, all years / 2022-26** | 46.7 % / 26.2 % | **47.1 % / 27.3 %** | 46.7 % / 26.8 % |
| Held strategy-coin-days halved (all years; 2022-26 the same) | | 13.8 % | 18.1 % |
| Portfolio days with at least one halved position | | 77.9 % | 82.7 % |

**What it cut, return against fall.** At the file's size it cut the yearly return by 4.0 % (relative) and the
portfolio's deepest fall by 5.9 %; but the worst fall at the factors, which sets the size, by 3.9 % only. So once the
size is raised to the accepted fall, the return is +0.4 point a year on all years and +1.1 point on 2022-26. Insurance
that pays for itself, a little; not a large gain.

**The 5 deepest falls (the baseline's, depth on the same dates)**
| Peak → trough | No protection | Half | Third |
|---|---|---|---|
| 2025-07-22 → 2026-05-17 (not recovered) | 17.24 % | 16.23 % | 15.83 % |
| 2022-11-05 → 2022-11-09 | 13.39 % | **11.52 %** | 11.45 % |
| 2017-01-04 → 2017-01-11 | 12.51 % | 12.31 % | 12.38 % |
| 2016-06-16 → 2016-06-22 | 12.47 % | 11.69 % | 11.25 % |
| 2017-03-16 → 2017-03-18 | 12.33 % | 12.30 % | 12.30 % |
It cuts every one of the five, by 0.03 to 1.9 points; most in November 2022 (a break after a rise, 4 days) and in the
long 2025-26 fall; hardly in the two 2017 falls (sharp, 2-7 days: little gain had been given back at a close before
the fall was taken).

**Where it acts** (`acts.csv`): almost only on the strategies that hold for several days. Share of their held days
halved: 067-02 30 %, 018-05 22 %, 032-01 21 %, 001-01 15 %, 092-01 3 %; 2 % or less on the ten others (7 never: their
positions last a day or two, too short to make a gain of one daily volatility and give half of it back). So it is in
substance a protection of the two recurring losers (001-01, 018-05) and of two other continuation strategies.

**Sensitivity.** Given back a third: the same direction on every measure (Calmar 2.768 / 1.597, factors fall
20.28 %); it acts on more days (18 % against 14 %), cuts the fall a little more and the return more, so the return at
the accepted fall is lower than with a half (46.7 % / 26.8 %). The result does not depend on the exact fraction; it is
not a reason to choose either.

## Against the expectation
Expected (2) leaning (3): found (1), modest. Expected: halving after a give-back cuts the trend's re-acceleration as
much as the loss. Found: on the multi-day strategies the give-back is more often the start of the break than a pause
(cf. `MOVE_KEPT_RUN`: +6 % at best, then -1 %). Also as expected, the sharp falls of a few days (2017) are barely
touched: a daily give-back rule acts only once a close has given half back.

## What this means (not a design)
- A **candidate component** for the research to build and judge properly: a strategy component that lowers the
  forecast to half once the position has given back half of a gain of at least one daily volatility, until a new best
  or the exit. Built per strategy, at the strategy's own bars (hourly for 018-05), and judged by the workflow's own
  test and the portfolio's Calmar, not by this simulation.
- The account's gain is small (+0.4 point a year all years, +1.1 on 2022-26); the reason to build it is the lower
  worst fall at an almost equal or higher return, as the operator's theory says.
- Proposed next, not done: the same rule measured per strategy (which strategies it helps and which it hurts) before a
  build, so it is added only where it pays (one rule, applied where measured, not a special case).

## Untested (what this does not show)
- **Daily-close simulation:** approximate for the portfolio's intraday strategies: 018-05, 026-03, 026-04 (hourly) and
  092-01 (4-hourly) (the brief named 028-04; the file holds 026-03 and 026-04). Entries, give-backs and exits inside
  the day are not seen; the entry close is the opening day's close.
- **The cap** (3 × the account) and **the safety stop** are not modelled.
- **One fixed setting** (half, one daily volatility over 20 days, scale one half) plus one variation; no other tried.
- **The worst falls are few:** the gain in Calmar rests on 2 episodes (2022-11 and 2025-26) for most of its size; with
  so few falls, +5 % of Calmar on 2022-26 is not a statistical result.
- Scaling a coin-day's whole part also scales a trade opening a new position in that day; the cost of a change of
  scale is charged as a trade of |change| × the previous-close position at the measured cost (included).
