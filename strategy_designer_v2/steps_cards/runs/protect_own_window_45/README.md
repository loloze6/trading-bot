# Own-results protection at N = 45 days (2026-12-09)

One window of the curve in `runs/OWN_RESULTS_WINDOW_CURVE_RUN.md` (branch `ccr-6624e33e-aakrpv`; purpose and expected
outcomes written there before any session ran). Asked by the designer's session (session_012maTgWM76oDznqZN8sKFQE).
Measure only: no model call, no backtest, nothing in `trading-bot/` changed. This window is not judged here.

**Script:** `protect_own_window_45.py` is `protect_own_results_strategy/protect_own_results_strategy.py` with one change:
the 30-day sensitivity slot runs 45 days (3 lines differ: the docstring, the window, the variant's name). The rule, the
frame, the 60-day setting, keep-the-gain and "both" are unchanged. Venv from `trading-bot/requirements.txt`; about 15 s.

**Check first.** The original script, rerun unchanged, gives its 4 committed files byte-identical: baseline Calmar
2.711 / 1.521, worst fall at the factors 21.38 %, reproduces `expected_range.daily.csv.gz` on 3,864 days (largest
difference 5e-10). This script, run twice: identical files; its 60-day row equals the original's.

| | No protection | **Own results, 45 days** | Own results, 60 days (reference) |
|---|---|---|---|
| Calmar, all years | 2.711 | **2.827** | 3.123 |
| Calmar, 2022-26 | 1.521 | **1.546** | 1.753 |
| Worst fall at the factors, all years | 21.38 % | **18.54 %** | 17.03 % |
| Worst fall at the factors, 2022-26 | 22.91 % | 20.06 % | 18.42 % |
| Size that follows (40 % ÷ (2 × fall)) | 0.9355 | **1.0787** | 1.1744 |
| Sharpe, all years / 2022-26 | 2.204 / 1.474 | **2.116 / 1.389** | 2.158 / 1.462 |
| Yearly return at the file's size, all years / 2022-26 | 46.7 % / 26.2 % | 39.6 % / 21.7 % | 40.6 % / 22.8 % |
| **Yearly return at the accepted fall, all years / 2022-26** | 46.7 % / 26.2 % | **46.7 % / 25.4 %** | 52.2 % / 29.0 % |
| The bleed 2025-07-22 → 2026-05-17, depth | 17.24 % | **14.01 %** | 13.01 % |
| Held strategy-coin-days halved, all years / 2022-26 | | **40.6 % / 46.2 %** | 39.8 % / 45.8 % |
| Portfolio days with at least one strategy halved | | 97.6 % | 97.1 % |

The baseline's other 4 deepest falls, depth none / 45 d / 60 d: 2022-11 13.39 / 11.33 / 10.47 %; 2017-01 12.51 / 10.78 /
10.73 %; 2016-06 12.47 / **12.74** / 11.71 %; 2017-03 12.33 / 10.91 / 10.91 %.

Against the baseline, at 45 days: Calmar higher on both spans (+4.3 % all years, +1.6 % on 2022-26); worst fall at the
factors lower (-2.84 points); Sharpe lower on both spans; yearly return at the accepted fall equal on all years
(46.72 % against 46.72 %), 0.9 point lower on 2022-26.

Files: `measures.csv`, `falls.csv` (baseline's 5 deepest and each variant's own 5 deepest), `acts.csv` (per strategy,
share of days halved, also in the bleed), `result.json` (all of it).

Untested: as in `PROTECT_OWN_RESULTS_STRATEGY_RUN.md` (daily-close simulation, no cap or safety stop, few falls).
