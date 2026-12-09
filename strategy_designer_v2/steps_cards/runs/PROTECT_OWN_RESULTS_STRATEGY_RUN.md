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

## Reading (2026-12-09, about 23:30 Paris; live file, 24 coins, 3,864 days 2016-01-02 to 2026-08-31, 538 USD)
Outputs in `protect_own_results_strategy/`: `measures.csv` (the measures, five variants), `falls.csv` (the 5 deepest
falls), `acts.csv` (per strategy, the share of its days halved), `result.json` (all of it). Script:
`protect_own_results_strategy/protect_own_results_strategy.py` (about 12 s; rerun twice, identical files). The rule
checked by hand on 001-01 for three days (e.g. 2025-09-15: sum of the 60 previous days -0.36, halved; 2024-03-01: +2.84,
full).

**Check.** The baseline reproduces `expected_range.daily.csv.gz` "after measured costs" on all 3,864 days (largest
difference 5e-10); worst fall at the factors 21.38 %, size that follows 0.9355. Keep-the-gain, rerun here, gives exactly
the numbers of `PROTECT_KEEP_GAIN_RUN.md`.

**Outcome: (1) it protects, at the setting (60 days), clearly more than keep-the-gain. But the 30-day sensitivity gives
(2): the result depends on the window.** Against the expectation ((3) leaning (1) on 2022-26).

| | No protection | **Own results, 60 days** (the setting) | Own results, 30 days (sensitivity) | Keep the gain | Both (60 days and keep the gain) |
|---|---|---|---|---|---|
| Calmar, all years | 2.711 | **3.123** (+15 %) | 2.397 | 2.763 | 3.098 |
| Calmar, 2022-26 | 1.521 | **1.753** (+15 %) | 1.349 | 1.600 | 1.778 |
| Worst fall at the factors, all years | 21.38 % | **17.03 %** (-20 %) | 20.36 % | 20.54 % | 16.43 % |
| Worst fall at the factors, 2022-26 | 22.91 % | 18.42 % | 21.94 % | 22.20 % | 17.88 % |
| Size that follows (40 % ÷ (2 × fall)) | 0.9355 | 1.1744 | 0.9823 | 0.9737 | 1.2173 |
| Yearly return, all years / 2022-26 (at the file's size) | 46.7 % / 26.2 % | 40.6 % / 22.8 % | 37.6 % / 21.1 % | 44.9 % / 26.0 % | 38.8 % / 22.3 % |
| Deepest fall (at the file's size) | 17.24 % | 13.01 % | 15.68 % | 16.23 % | 12.53 % |
| Sharpe, all years / 2022-26 | 2.204 / 1.474 | 2.158 / 1.462 | 2.034 / 1.358 | 2.214 / 1.544 | 2.156 / 1.505 |
| **Yearly return at the accepted fall, all years / 2022-26** | 46.7 % / 26.2 % | **52.2 % / 29.0 %** | 39.5 % / 22.3 % | 47.1 % / 27.3 % | 51.8 % / 29.1 % |
| Held strategy-coin-days scaled down, all years / 2022-26 | | 39.8 % / 45.8 % | 42.1 % / 46.8 % | 13.8 % / 13.8 % | 47.4 % / 52.4 % |
| Portfolio days with at least one strategy scaled down | | 97.1 % | 97.3 % | 77.9 % | 99.2 % |

The method for the yearly return at the accepted fall is `protect_keep_gain.py`'s: every coin multiplier × (size that
follows ÷ the file's size), the same arithmetic rerun (units rounded at that size, the measured cost at the new order
size), its yearly return over the span.

**What it cut, return against fall (60 days).** At the file's size it cut the yearly return by 13 % (relative, both
spans), the deepest fall by 25 % and the worst fall at the factors by 20 %. Sharpe is a little lower (2.204 to 2.158):
it does not improve the day-to-day return per unit of swing; it cuts the **deep falls** more than the return, which is
what the size reads. Once the size is raised to the accepted fall (0.94 to 1.17): +5.5 points a year on all years,
+2.8 on 2022-26. Keep-the-gain gave +0.4 and +1.1.

**The 5 deepest falls (the baseline's, depth on the same dates)**
| Peak → trough | None | Own 60 d | Own 30 d | Keep the gain | Both |
|---|---|---|---|---|---|
| 2025-07-22 → 2026-05-17 (the bleed, not recovered) | 17.24 % | **13.01 %** | 15.68 % | 16.23 % | 12.53 % |
| 2022-11-05 → 2022-11-09 | 13.39 % | 10.47 % | 11.44 % | 11.52 % | 9.29 % |
| 2017-01-04 → 2017-01-11 | 12.51 % | 10.73 % | 11.51 % | 12.31 % | 10.51 % |
| 2016-06-16 → 2016-06-22 | 12.47 % | 11.71 % | **13.22 %** | 11.69 % | 10.94 % |
| 2017-03-16 → 2017-03-18 | 12.33 % | 10.91 % | 10.91 % | 12.30 % | 10.88 % |
- **The bleed:** with 60 days its trough moves from 2026-05-17 to 2026-01-27; from February the protected portfolio stops
  falling deeper, because by then most strategies have lost over 60 days and hold half (in the bleed, the share of days
  halved: 001-01 79 %, 074-01 86 %, 026-03 73 %, 018-05 64 %; 030-03 only 9 %). This is the slow-bleed case the
  protection was meant for, and it works there.
- **The sharp falls** (2017, 2022-11, 2016-06: 2 to 7 days) are cut too, but not because it saw them: a strategy is at
  half on about 40 % of its held days anyway, so whatever was at half when the fall came lost half. Part of the gain is
  a lower average exposure, not a reaction.
- The protected portfolio's own 5 deepest: the bleed (13.01 %), 2016-06 (11.71 %), 2017-03 (10.91 %), 2017-01
  (10.73 %), and 2020-02 to 2020-03 (10.72 %, the COVID crash, which comes in at fifth).

**Where it acts** (`acts.csv`): on every strategy, much more than keep-the-gain. Share of a strategy's days halved (from
its 60th day): 21 % (077-01) to 53 % (074-01); the two recurring losers 001-01 51 % (69 % from 2022) and 018-05 44 %
(60 % from 2022). From 2022 every strategy is halved 33 % to 69 % of its days: a large part of the portfolio's 2022-26
exposure is cut.

**Sensitivity (30 days): the opposite.** Calmar lower on both spans (2.397 / 1.349), the return at the accepted fall
lower (39.5 % / 22.3 %), although the worst fall at the factors is a little lower (20.36 %). It acts on about as many
days as 60 days (42 % against 40 %), but it reacts to shorter dips: it halves a strategy after a month's dip and misses
the rebound that follows, and in 2016-06 it made the fall deeper (13.22 % against 12.47 %). So the result is not a
property of "a strategy's own results" in general: it depends on the window. Two settings pointing in opposite
directions is not enough to say whether 60 days is a real horizon (a slow bleed is seen only by a slow measure) or a
window that happens to fit this history's falls.

**Both together.** They do not add up. Against 60 days alone: Calmar 3.098 against 3.123 on all years, 1.778 against
1.753 on 2022-26; the worst fall at the factors 16.43 % against 17.03 %; the return at the accepted fall 51.8 % against
52.2 % (all years), 29.1 % against 29.0 % (2022-26). Keep-the-gain adds almost nothing once the own-results protection
is on: both cut the same strategies' exposure in the same falls.

## Against the expectation
Expected (3) leaning (1) on 2022-26: found (1) on both spans at 60 days, larger than expected (Calmar +15 % on each).
Expected: the 2016-21 dips are short, so all years flat or lower; found: all years improve as much as 2022-26, partly
because a strategy halved 40 % of the time lowers every fall, including the sharp ones it does not see. As expected,
the 30-day window whipsaws; not expected: by that much (Calmar below the baseline on both spans). Expected, the two
protections add partly; found, they hardly add.

## What this means (not a design)
- At 60 days, the strongest of the four protections tested: the only one that moves the bleed that sets the size
  (17.2 % to 13.0 %), and +5.5 points a year at the accepted fall. It fits the theory: a slow bleed is seen only by a
  slow measure of the strategy's own results.
- **But it is not yet a result to build on:** the 30-day window reverses it. Before a build, the next measure proposed
  (not done, the operator's go): the same rule over a range of windows fixed in advance (e.g. 30, 45, 60, 90, 120,
  180 days), read as a curve, never to choose one; if the gain holds over a broad band of long windows (60 and longer),
  it is a horizon; if 60 is a lone peak, it is a fit. And the same per strategy (which strategies it helps, which it
  hurts), as proposed after keep-the-gain.
- If it holds: a candidate **component of a strategy** that lowers the forecast to half while the strategy's own
  60-day result is negative, built per strategy and judged by the workflow's own test and the portfolio's Calmar.
  Keep-the-gain would then not be worth adding on top.

## Untested (what this does not show)
- **Daily-close simulation:** approximate for the intraday strategies (018-05, 026-03, 026-04 hourly; 092-01
  4-hourly); the scale acts only at daily closes.
- **No cap** (3 × the account) **or safety stop** modelled.
- **One setting** (60 days, threshold 0, scale 1/2) plus the 30-day variation, which disagrees; no other window, no
  other threshold or scale tried.
- **Few falls:** the gain in Calmar rests mostly on the 2025-26 bleed and 2022-11; with so few falls, +15 % of Calmar
  is not a statistical result.
- The recent result sums every coin of the strategy unweighted (before the coin multipliers) and uses the strategy's
  full-size record (the protection's own halving does not feed back).
- Scaling a coin-day's whole part also scales a trade that opens a new position inside that day; the cost of a change
  of scale is charged (included).
