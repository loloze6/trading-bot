# Protect, own results per strategy and coin: does halving a strategy on a coin where its last 60 days lost protect the live portfolio? (2026-12-09; written before the measure)

Date: 2026-12-09, asked by the designer's session (session_012maTgWM76oDznqZN8sKFQE). MEASURE ONLY: a simulation on
finished records and daily closes; no backtest, no model call, nothing in `trading-bot/` changed, no component built.
Script and small outputs: `protect_own_results_coin/`, run with a venv made from `trading-bot/requirements.txt`, on
branch `protect-own-results-coin` (from `protect-keep-gain`, whose `protect_keep_gain.py` and `rise_breaks.py` `Book`
it reuses, unchanged). A parallel session tests the same rule per strategy, all coins together
(`protect-own-results-strategy`); the two will be compared.

## Why (the business question)
Three protections were tested on the live portfolio in the same frame (`PROTECT_KEEP_GAIN_RUN.md`):
| Protection | Calmar all years / 2022-26 | Worst fall at the factors | Result |
|---|---|---|---|
| none | 2.711 / 1.521 | 21.38 % | baseline |
| keep the gain | 2.763 / 1.600 | 20.54 % | protects modestly |
| faster volatility | 2.31 / 1.23 | 23.4 % | does not |
| stretched rise | 2.460 / 1.264 | 22.30 % | does not |

Two lessons. (a) The sizing brings the portfolio back to one reference swing before the fall is measured, so a
protection helps only if it cuts the fall **per unit of swing**. (b) The fall that sets the size is a slow 10-month
bleed (2025-07 to 2026-05, 12 of 15 strategies losing), not a crash; no swing or stretch measure sees it.

This protection reacts instead of predicting: **a strategy that has stopped working on a coin holds less of it until it
works there again.** A slow bleed is exactly where a reaction has time to act. The operator's rule: a protection is a
component of a strategy that lowers the forecast, never a hard-coded engine rule; here it is only simulated.

**The question: if every strategy of the live portfolio held half its position on a coin while its own last 60 days on
that coin summed below zero, would the portfolio's Calmar be higher, on all years and on 2022-2026, and its worst fall
at the factors lower?**

## The words (fixed before measuring)
- **The portfolio, the baseline, a position, the cost of a change of scale, the worst fall at the factors, the size
  that follows:** as in `PROTECT_KEEP_GAIN_RUN.md` (the same `Book`, the same arithmetic). The baseline must reproduce
  `runs/stage5_mock/expected_range.daily.csv.gz` "after measured costs" and the 21.38 % worst fall at the factors.
- **A strategy's daily return on a coin, day t:** the record's return of that strategy on that coin for day t (the
  `ret` of the coin-day, as `Book.R` holds it: the strategy's own return at its own unit size, before the portfolio's
  weights and multipliers, after the engine cost). A day with no record row counts as 0.
- **Its recent result on that coin, read at the previous close of day d:** the sum of its daily returns on that coin
  over the 60 calendar days d−60 … d−1. Fewer than 60 days of history: the sum over the days there are.
- **The scale of day d** (per strategy and coin): 1/2 when the recent result read at day d's previous close is **below
  0** (strictly), else 1. The same strategy on other coins is unchanged. It multiplies that strategy's part of the
  coin-day (its return, its recorded trades, its position), as `rise_breaks.py` scales a strategy; a change of scale on
  a held position is a trade charged at the measured cost.
- **The scale does not feed back:** the recent result reads the record's own returns (what the strategy would have
  made at full size), not the halved ones. A halved strategy is released as soon as its full-size record turns
  positive over 60 days, as a forecast component reading the strategy's own signal would.
- **Applied to every strategy** of the portfolio, per strategy and coin; one setting for all (60 days, half, below 0).
- **The sensitivity variation (reported only, never to choose):** 30 days, everything else the same.
- **Both together:** this scale times the keep-the-gain scale of `protect_keep_gain.py` (given back a half), so a
  position both rules halve is held at a quarter. Read to see whether the two add up.

Why this can't leak: the scale of day d reads only the record's returns of days d−60 to d−1; a day's return is known
at that day's close (Kraken daily bars close at 23:59:59 UTC; the record's return of day t is the move up to close t),
so all of it is known at day d's previous close, before day d's return. The setting (60 days, half, below 0) is fixed
here by the designer's brief, not chosen on the data; 30 days is reported, not chosen.

## The measures (against the baseline, on all years and on 2022-2026)
- **Calmar:** yearly return ÷ the deepest fall of the portfolio's daily return after measured costs.
- **The worst fall at the factors** (`Book.factors_fall`, as the file's `sizing_source` measured it) and **the size
  that follows:** 0.40 ÷ (2 × that fall).
- **Sharpe:** mean ÷ standard deviation of the daily return × √365.
- **The yearly return at the accepted fall, the way `protect_keep_gain.py` computes it:** the portfolio rerun with
  every coin's multiplier scaled by (size that follows ÷ the file's `size` 0.9357), so the whole book is at the size
  its own worst fall at the factors allows; its yearly return. The baseline gives 46.7 % all years, 26.2 % 2022-26.
- **The share of days it acts:** of the strategy-coin-days held at the previous close, the share at scale 1/2; the
  share of portfolio days with at least one halved position; per strategy, the share of its held days halved.
- **The 5 deepest falls:** the baseline's 5 deepest (the 2025-07 to 2026-05 bleed first), their depth without and with
  the protection on the same dates; and the protected portfolio's own 5 deepest.

## Expected outcomes (written before the numbers)
| # | Outcome | Shown by |
|---|---|---|
| (1) It protects | Calmar higher on all years AND on 2022-26, and the worst fall at the factors lower |
| (2) It does not | Calmar not higher on either span; said whether it cut return more than fall |
| (3) Mixed | anything else (e.g. Calmar higher on one span only, or higher Calmar with a higher worst fall at the factors) |

**What I expect most (before the numbers): (3), leaning (1) on 2022-26.** For: the bleed is slow and spread over
strategies that keep losing on the same coins for months; a 60-day sum turns negative within the first two months and
then halves them for the rest of the bleed, where a crash rule would not. Against: (i) the sharp falls (2017, 2022-11)
come in a few days, after which the 60-day sum is still positive, so they are taken at full size; (ii) a strategy's
result on one coin over 60 days is noisy (a few trades), so the rule will halve many strategy-coins just after an
ordinary losing streak and miss the rebound; (iii) the size is set by the worst fall at the factors, which mixes all
history: if the binding fall there is a sharp one, the rule will lower the bleed but not the size. I expect it to act
on roughly 30-45 % of held days (half of a noisy sum is below zero, less for strategies that pay), to cut the bleed's
depth by a few points, and to cut the return about as much: Calmar up on 2022-26, flat or down on all years. Both
together: the two overlap (a given-back position often has a losing recent result), so less than the sum of each.

## Untested (written before)
- A **daily-close simulation**: approximate for the intraday strategies (018-05, 026-03, 026-04 hourly; 092-01
  4-hourly); the scale changes only at daily closes.
- **No cap** (3 × the account) **and no safety stop** are modelled (as `expected_range.py`).
- **One setting** (60 days, half, below 0), plus 30 days reported; no other tried.
- **Few falls:** the worst falls are a handful of market episodes; read one by one, not as a statistic.
- Scaling a coin-day's whole part also scales a trade that opens a new position inside that day; a small
  approximation, as in `rise_breaks.py`.

## Reading
(after the numbers)
