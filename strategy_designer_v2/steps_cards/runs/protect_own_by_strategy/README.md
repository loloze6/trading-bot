# Protect, own results, one strategy at a time (2026-12-09)

Asked by the designer's session (session_012maTgWM76oDznqZN8sKFQE) for outcome 3 of `runs/OWN_RESULTS_WINDOW_CURVE_RUN.md`
(branch `ccr-6624e33e-aakrpv`): **is the gain of the 60-day own-results protection carried by a few strategies (fragile)
or by most of them?** MEASURE ONLY: no backtest, no model call, nothing in `trading-bot/` changed.

**What was run.** The rule of `runs/PROTECT_OWN_RESULTS_STRATEGY_RUN.md` (halve all of a strategy's positions while its
own last 60 days, all coins together, are below 0), at N = 60, applied to **one strategy at a time**, the 14 others at
full size; 15 runs, each against the baseline (no protection). Same frame, same code (`own_results`, `Book`, `measures`
reused unchanged), live file `trading-bot/portfolios/v8_24coins/portfolio.json`, 538 USD, 3,864 days 2016-01-02 to
2026-08-31.

**Check.** Baseline and all-15 reproduce the parent run exactly (Calmar 2.711 / 1.521 and 3.123 / 1.753; worst fall at
the factors 21.38 % and 17.03 %). Rerun twice: identical files.

**Files.** `protect_own_by_strategy.py` (about 15 s), `by_strategy.csv` (one row per strategy, every measure and its
change), `summary.json` (the three totals).

## Words
- **Change:** the single-strategy run minus the baseline, in points (Calmar) or in fractions (falls, returns).
- **Worst fall at the factors; yearly return at the accepted fall:** as the parent run (size = 0.40 ÷ (2 × the all-years
  worst fall at the factors), the portfolio rerun at that size).
- **Share of held days halved:** of the strategy's held coin-days (a position at the previous close), the share at 1/2.
- **Own part, halved days / full days:** the strategy's share of the portfolio's daily return (its record return × its
  weight × the coin multiplier, averaged over the portfolio's coins as the portfolio averages them), at full size and
  before costs, as a yearly rate (mean × 365), on the days the rule would halve it against the days it would not (from
  its 60th day). It says whether the rule halves the strategy when it pays less.

## Result, one row per strategy (sorted by the Calmar change on all years)
| Strategy | Calmar all / 22-26 | Worst fall at factors all / 22-26 (pts) | Yearly at accepted fall all / 22-26 (pts) | Held days halved all / 22-26 | Own part halved vs full, all years | same, 22-26 |
|---|---|---|---|---|---|---|
| 018-05.b1 | **+0.340 / +0.223** | -2.11 / -2.23 | +5.91 / +3.67 | 33 % / 42 % | -0.4 % vs 11.3 % | -1.4 % vs 9.8 % |
| 031-01.g1.g1.g2.g1.d1 | **+0.208 / +0.146** | -0.90 / -0.96 | +2.20 / +1.46 | 34 % / 37 % | 0.5 % vs 4.9 % | -1.0 % vs 5.9 % |
| 001-01.a1.c1 | **+0.072 / +0.057** | -0.56 / -0.55 | +0.88 / +0.61 | 40 % / 48 % | 1.9 % vs 15.8 % | 0.4 % vs 12.8 % |
| 031-01.g1 | +0.041 / +0.013 | -0.30 / -0.35 | +0.46 / +0.03 | 41 % / 42 % | 1.3 % vs 1.3 % | 1.6 % vs 1.0 % |
| 032-01.b1.b1.e2.d1.d1.d2 | +0.025 / +0.040 | -0.27 / -0.28 | -0.71 / -0.01 | 47 % / 54 % | 5.1 % vs 4.4 % | 1.0 % vs 0.9 % |
| 092-01.e1.e1.e1 | +0.021 / +0.008 | -0.44 / -0.52 | +0.29 / 0.00 | 35 % / 39 % | 2.8 % vs 3.4 % | 1.7 % vs 2.1 % |
| 026-03.d3.d1.d1 | +0.020 / +0.005 | -0.32 / -0.27 | +0.60 / +0.16 | 49 % / 53 % | 1.0 % vs 1.2 % | 0.6 % vs 0.1 % |
| 011-01.b2.b2.b1.d3.b1 | +0.017 / +0.018 | -0.12 / -0.11 | -0.13 / +0.12 | 39 % / 41 % | 1.7 % vs 1.0 % | 0.4 % vs 0.8 % |
| 011-01.b2.b1.d1 | +0.012 / -0.014 | -0.16 / -0.15 | +0.12 / -0.32 | 38 % / 40 % | 1.2 % vs 1.1 % | 2.0 % vs 0.1 % |
| 074-01.b1.d2 | -0.018 / -0.012 | -0.26 / -0.27 | +0.36 / +0.13 | 51 % / 56 % | 0.4 % vs 1.2 % | 0.2 % vs -1.3 % |
| 026-04.b2.d1.d2.d2 | -0.036 / -0.033 | +0.04 / +0.09 | -0.37 / -0.43 | 56 % / 56 % | 1.0 % vs 0.4 % | 1.2 % vs 1.2 % |
| 067-02.b1.b1.d3 | -0.037 / -0.027 | +0.29 / +0.31 | -0.92 / -0.64 | 33 % / 33 % | 1.2 % vs 1.5 % | 1.0 % vs 3.0 % |
| 077-01.b1 | -0.047 / -0.014 | +0.13 / +0.13 | -0.48 / -0.06 | 49 % / 57 % | 1.6 % vs 0.3 % | -0.4 % vs 0.1 % |
| 031-01.g1.g1.g1.g3 | -0.049 / -0.034 | +0.45 / +0.48 | -1.51 / -0.96 | 29 % / 30 % | 2.1 % vs 1.2 % | 2.0 % vs 0.5 % |
| 030-03.b1.b2.d1 | -0.106 / -0.070 | +0.60 / +0.68 | -2.04 / -1.29 | 30 % / 36 % | 2.6 % vs 0.8 % | 2.2 % vs -0.0 % |

(Calmar baseline 2.711 / 1.521; worst fall at the factors 21.38 % / 22.91 %; yearly at the accepted fall 46.7 % / 26.2 %.)

## The totals
| | All years | 2022-26 |
|---|---|---|
| Strategies raising Calmar | 9 of 15 | 8 of 15 |
| **Raising Calmar on both spans** | **8 of 15** (6 lower it on both; 011-01.b2.b1.d1 mixed) | |
| All-strategies Calmar gain (all 15 protected) | +0.412 | +0.232 |
| Sum of the 15 single-strategy gains | +0.463 (112 % of it) | +0.306 (132 %) |
| **Top 3 (018-05, 031-01.g1.g1.g2.g1.d1, 001-01): share of the all-strategies gain** | **150 %** | **184 %** |
| Top 1 (018-05) alone | 83 % | 96 % |
| Worst fall at the factors: sum of 15 changes / all-strategies change | -3.93 / -4.35 pts | -4.00 / -4.49 pts |
| Yearly at the accepted fall: sum of 15 changes / all-strategies change | +4.66 / +5.45 pts | +2.47 / +2.80 pts |
| Strategies whose own part is lower on halved days than on full days | 7 of 15 | 7 of 15 |

## Reading
- **Carried by a few: fragile.** Three strategies give more than the whole gain (150 % and 184 %); 018-05 alone gives
  83 % and 96 %. Without these three, the other 12 together lower Calmar (-0.157 all years, -0.120 2022-26, summed).
- **Why those three:** they are the ones the rule halves when they stop paying. 018-05 earns -0.4 % a year of the
  portfolio on its halved days against 11.3 % on its full days; 001-01 1.9 % against 15.8 %; 031-01.g1.g1.g2.g1.d1 0.5 %
  against 4.9 %. On most of the others the halved days pay about as much as the full days, or more (030-03: 2.6 %
  against 0.8 %): halving them only lowers exposure, and costs return.
- **They roughly add up.** The 15 single gains sum to a bit more than the all-together gain (112 %, 132 %); the worst
  fall at the factors and the return at the accepted fall add up to 85-90 %. No large interaction.
- **The halving is not selective by strategy:** every strategy is halved on 29 % to 56 % of its held days. The gain comes
  from where the rule happens to coincide with a strategy's lasting losses (018-05 and 001-01 are the two recurring
  losers of the 2025-26 bleed), not from it acting more on them.

For outcome 3 of the curve run: **few strategies (3, mostly 1), not most of them.**

## Untested
- Each strategy alone; pairs and other subsets not run (the sums say interactions are small).
- One setting (60 days, threshold 0, scale 1/2); the curve over windows is the other session's.
- The own part is before costs and at full size; daily-close simulation, no cap or safety stop (as the parent run).
- With so few deep falls, a strategy's Calmar change mostly reads its part in the 2025-26 bleed.
