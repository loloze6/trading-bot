# Own-results protection at N = 120 days (one point of the window curve, 2026-12-09)

Measure only, for `runs/OWN_RESULTS_WINDOW_CURVE_RUN.md` (purpose and expected outcomes there, branch
`ccr-6624e33e-aakrpv`). Script: `protect_own_window_120.py`, a copy of
`protect_own_results_strategy/protect_own_results_strategy.py` with only the window changed (60 → 120, 3 lines: the
call and two variant names). Same frame as `PROTECT_OWN_RESULTS_STRATEGY_RUN.md`. No backtest, no model call, nothing
in `trading-bot/` changed. About 15 s; rerun twice, identical files. Not judged here: the curve is read by the designer.

**Check.** The baseline reproduces `expected_range.daily.csv.gz` on all 3,864 days (largest difference 5e-10): Calmar
2.711 / 1.521, worst fall at the factors 21.38 %. The no-protection, 30-day and keep-the-gain rows of `measures.csv` are
identical to the 60-day run's.

| | No protection | Own results, 120 days | (60 days, for reference) |
|---|---|---|---|
| Calmar, all years / 2022-26 | 2.711 / 1.521 | **2.507 / 1.301** | 3.123 / 1.753 |
| Worst fall at the factors, all years / 2022-26 | 21.38 % / 22.91 % | **21.48 % / 23.65 %** | 17.03 % / 18.42 % |
| Size that follows (0.40 ÷ (2 × fall)) | 0.9355 | **0.9311** | 1.1744 |
| Sharpe, all years / 2022-26 | 2.204 / 1.474 | **2.186 / 1.407** | 2.158 / 1.462 |
| Yearly return at the file's size, all years / 2022-26 | 46.7 % / 26.2 % | 41.9 % / 21.8 % | 40.6 % / 22.8 % |
| Yearly return at the accepted fall, all years / 2022-26 | 46.7 % / 26.2 % | **41.8 % / 21.7 %** | 52.2 % / 29.0 % |
| The bleed 2025-07-22 → 2026-05-17 (depth, same dates) | 17.24 % | **16.72 %** (trough still 2026-05-17) | 13.01 % |
| Held strategy-coin-days halved, all years / 2022-26 | | **32.3 % / 39.6 %** | 39.8 % / 45.8 % |
| Portfolio days with at least one strategy halved | | 95.9 % | 97.1 % |

The other baseline falls at 120 days: 2022-11 13.39 → 9.95 %, 2017-01 12.51 → 10.85 %, 2016-06 12.47 → 11.52 %,
2017-03 12.33 → 10.16 %. Share of the bleed's days halved per strategy: 0.3 % (030-03) to 97 % (074-01); `acts.csv`.

Files: `measures.csv`, `falls.csv`, `acts.csv`, `result.json` (the "both" variant is 120 days with keep-the-gain).
