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

## Reading (2026-12-09, about 22:45 Paris; live file, 24 coins, 3,864 days 2016-01-02 to 2026-08-31, 538 USD)
Outputs in `protect_own_results_coin/`: `measures.csv` (the measures, five variants), `falls.csv` (the 5 deepest
falls), `acts.csv` (share of each strategy's held days halved), `result.json` (all of it). Script:
`protect_own_results_coin/protect_own_results_coin.py` (about 12 s; rerun, identical files). The rule checked by hand
on 018-05 on BTC (its busiest coin): on 102 sampled days, the 60-day sum recomputed directly gave the same scale every
time.

**Check.** The baseline reproduces `expected_range.daily.csv.gz` "after measured costs" on all 3,864 days (largest
difference 5e-10); worst fall at the factors 21.38 %, size that follows 0.9355. The keep-the-gain row reproduces
`PROTECT_KEEP_GAIN_RUN.md` exactly.

**Outcome: (2) it does not protect.** Calmar is lower on both spans. The worst fall at the factors is a little lower,
but the return falls much more than the fall. Against my expectation ((3), leaning (1) on 2022-26).

| | No protection | **Own results, 60 days** (the setting) | Own results, 30 days (sensitivity) | Keep the gain alone | Both (60 days × keep the gain) |
|---|---|---|---|---|---|
| Calmar, all years | 2.711 | **2.486** (-8.3 %) | 2.283 | 2.763 | 2.580 |
| Calmar, 2022-26 | 1.521 | **1.291** (-15.1 %) | 1.206 | 1.600 | 1.376 |
| Yearly return, all years / 2022-26 (at the file's size) | 46.7 % / 26.2 % | 37.1 % / 19.2 % | 36.0 % / 19.0 % | 44.9 % / 26.0 % | 35.6 % / 19.0 % |
| Deepest fall (all years = 2022-26) | 17.24 % | 14.90 % | 15.76 % | 16.23 % | 13.81 % |
| Worst fall at the factors, all years | 21.38 % | **20.67 %** (-3.3 %) | 21.73 % | 20.54 % | 19.97 % |
| Worst fall at the factors, 2022-26 | 22.91 % | 22.49 % | 23.69 % | 22.20 % | 21.93 % |
| Size that follows (40 % ÷ (2 × fall)) | 0.9355 | 0.9676 | 0.9204 | 0.9737 | 1.0015 |
| Sharpe, all years / 2022-26 | 2.204 / 1.474 | 2.124 / 1.339 | 2.090 / 1.328 | 2.214 / 1.544 | 2.129 / 1.390 |
| **Yearly return at the accepted fall, all years / 2022-26** | 46.7 % / 26.2 % | **38.5 % / 20.1 %** | 35.2 % / 18.7 % | 47.1 % / 27.3 % | 38.7 % / 20.4 % |
| Held strategy-coin-days halved, all years / 2022-26 | | 45.0 % / 47.9 % | 47.9 % / 50.5 % | 13.8 % / 13.8 % | 51.8 % / 54.3 % (a quarter or a half) |
| Portfolio days with at least one halved position | | 97.4 % | 97.9 % | 77.9 % | 98.3 % |

The yearly return at the accepted fall is computed as `protect_keep_gain.py` does: every coin's multiplier scaled by
(size that follows ÷ the file's size 0.9357), the portfolio rerun, its yearly return.

**What it cut, return against fall.** At the file's size it cut the yearly return by 20.7 % (relative), the portfolio's
own deepest fall by 13.6 %, and the worst fall at the factors, which sets the size, by 3.3 % only. So once sized to the
accepted fall, the account loses 8.2 points a year on all years and 6.1 points on 2022-26.

**Why: the days it halves still pay.** The record's full-size return on held days, halved against not halved:
| | Halved days | Not halved days |
|---|---|---|
| Own results 60 days, all years | 16.8 bps | 21.7 bps |
| Own results 60 days, 2022-26 | 13.7 bps | 15.4 bps |
| Keep the gain, all years | 5.2 bps | 21.8 bps |
| Keep the gain, 2022-26 | -1.0 bps | 17.1 bps |
A strategy that lost on a coin over 60 days goes on earning on it almost as much as the others (77 % of the others' return
on all years, 89 % on 2022-26). A 60-day result on one coin is mostly noise: it is below zero on 45 % of held days, for
paying strategies too. Halving those days halves a paying position; it is a smaller book, not a protection. Keep the
gain, by contrast, picks days that earn almost nothing (and lose on 2022-26), which is why it gains.

**The 5 deepest falls (the baseline's, depth on the same dates)**
| Peak → trough | No protection | Own 60 days | Own 30 days | Keep the gain | Both |
|---|---|---|---|---|---|
| 2025-07-22 → 2026-05-17 (the bleed, not recovered) | 17.24 % | **14.90 %** | 15.76 % | 16.23 % | 13.81 % |
| 2022-11-05 → 2022-11-09 | 13.39 % | 9.67 % | 9.37 % | 11.52 % | 8.35 % |
| 2017-01-04 → 2017-01-11 | 12.51 % | 10.52 % | 10.52 % | 12.31 % | 10.32 % |
| 2016-06-16 → 2016-06-22 | 12.47 % | 10.94 % | 11.57 % | 11.69 % | 10.26 % |
| 2017-03-16 → 2017-03-18 | 12.33 % | 10.49 % | 10.09 % | 12.30 % | 10.46 % |
It makes every one of the five shallower, by 1.5 to 3.7 points, the bleed by 2.3 points. But that is mostly a smaller
book (45 % of positions at half), not a sharper one: the whole equity line is smaller, the falls with it, and the gains
more. Its own deepest falls include two the baseline's top five did not: 2019-06 → 2019-12 (11.6 %) and 2020-02 →
2020-03 (10.8 %): halving after a losing stretch also halves the recovery that follows.

**Where it acts** (`acts.csv`): on every strategy, 33 % to 79 % of its held days. Lowest on 018-05 (33 %), one of the two
recurring losers of the bleed; 001-01, the other, 43 %. Highest on 026-04 (79 %, 541 held days) and 067-02 (56 %).
It does not single out the strategies that bleed.

**Sensitivity.** 30 days: worse on every measure (Calmar 2.283 / 1.206, factors fall 21.73 %, above the baseline): a
shorter sum is noisier. The direction is the same; not a reason to choose either.

**Both together.** They do not add up: Calmar 2.580 / 1.376, between the two and below keep-the-gain alone; return at
the accepted fall 38.7 % / 20.4 %, against 47.1 % / 27.3 % for keep-the-gain alone. The worst fall at the factors is
the lowest of all (19.97 %, size 1.0015), but the own-results rule's lost return outweighs it. Adding it to
keep-the-gain makes keep-the-gain worse.

## Against the expectation
Expected (3), leaning (1) on 2022-26; found (2). I expected a 60-day sum to see the slow bleed and hold it at half;
it does see it (bleed 17.2 % → 14.9 %), but the sum is below zero on almost half of all held days, in good times too,
and those days still pay 77-89 % of the others. Expected it to act on 30-45 % of held days: 45 %, at the top. Expected
the two rules to overlap: they do (both halve 52 % of held days, against 45 % + 14 %), and the combination is worse
than keep-the-gain alone.

## What this means (not a design)
- Not a candidate component in this form. A strategy's own recent result on one coin does not tell when it will lose:
  per strategy and coin, 60 days hold too few trades to separate a strategy that stopped working from an ordinary
  losing streak.
- The keep-the-gain result stands, and the reason it works is clearer by contrast: it halves days that earn almost
  nothing (5 bps, -1 bps on 2022-26); this rule halves days that still earn 17 bps.
- To compare with the parallel session's per-strategy version (all coins together): a strategy's sum over all its coins
  holds more trades, so it is less noisy; if it also fails, the reaction to own results is not the aspect at fault.

## Untested (what this does not show)
- **Daily-close simulation:** approximate for the intraday strategies (018-05, 026-03, 026-04 hourly; 092-01
  4-hourly); the scale changes only at daily closes.
- **No cap** (3 × the account) **and no safety stop** modelled.
- **One setting** (60 days, half, below zero), plus 30 days; no other threshold (e.g. below a loss of some size), no
  other scale, no longer window tried.
- **Few falls:** the falls are a handful of market episodes; read one by one, not as a statistic.
- The recent result reads the record's full-size returns, unweighted; it does not feed back the halving.
- Scaling a coin-day's whole part also scales a trade opening a new position in that day (as in `rise_breaks.py`); the
  cost of a change of scale is charged as a trade at the measured cost (included).
