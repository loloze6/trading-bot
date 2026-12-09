# Own-results protection, window N = 180 days (2026-12-09)

One point of the window curve fixed in `runs/OWN_RESULTS_WINDOW_CURVE_RUN.md` (branch `ccr-6624e33e-aakrpv`), in the
frame of `runs/PROTECT_OWN_RESULTS_STRATEGY_RUN.md`. Measure only: no backtest, no model call, nothing in `trading-bot/`
changed. Numbers reported, not judged.

**The rule:** halve all of a strategy's positions while its own result over its last 180 days, all coins together, is
below 0, read at the previous close. Everything else as the 60-day run (threshold 0, scale 1/2, 538 USD, live file).

**Script:** `protect_own_window_180.py`, a copy of `protect_own_results_strategy/protect_own_results_strategy.py`; the
only change is the variants: no protection, 60 days (kept as a check), 180 days (the 30-day and keep-the-gain variants
dropped). Run with a venv from `trading-bot/requirements.txt`; about 10 s; rerun twice, identical files.
Outputs: `measures.csv`, `falls.csv`, `acts.csv`, `result.json`.

**Check.** The baseline reproduces `expected_range.daily.csv.gz` "after measured costs" on all 3,864 days (largest
difference 5e-10); Calmar 2.711 / 1.521, worst fall at the factors 21.38 %. The 60-day variant gives exactly the known
numbers (3.123 / 1.753, 17.03 %).

| | No protection | Own results, 60 days (known) | **Own results, 180 days** |
|---|---|---|---|
| Calmar, all years / 2022-26 | 2.711 / 1.521 | 3.123 / 1.753 | **2.457 / 1.276** |
| Worst fall at the factors, all years | 21.38 % | 17.03 % | **21.35 %** |
| Worst fall at the factors, 2022-26 | 22.91 % | 18.42 % | 23.32 % |
| Size that follows (40 % ÷ (2 × fall)) | 0.9355 | 1.1744 | **0.9368** |
| Sharpe, all years / 2022-26 | 2.204 / 1.474 | 2.158 / 1.462 | **2.165 / 1.395** |
| Yearly return at the file's size, all years / 2022-26 | 46.7 % / 26.2 % | 40.6 % / 22.8 % | 41.7 % / 21.7 % |
| **Yearly return at the accepted fall**, all years / 2022-26 | 46.7 % / 26.2 % | 52.2 % / 29.0 % | **41.8 % / 21.7 %** |
| The bleed 2025-07-22 → 2026-05-17, depth | 17.24 % | 13.01 % | **16.98 %** (same trough date) |
| Held strategy-coin-days halved, all years / 2022-26 | | 39.8 % / 45.8 % | **28.1 % / 35.0 %** |
| Portfolio days with at least one strategy halved | | 97.1 % | 94.1 % |

**Per strategy** (`acts.csv`): share of a strategy's days halved (from its 180th day) 17 % (030-03) to 53 % (074-01,
026-04), mean 29 %; from 2022 mean 36 %; in the bleed mean 57 % (030-03 0 %, 092-01 41 %, 001-01 45 %, 018-05 55 %,
031-01.g1.g1.g2.g1.d1 96 %, 074-01 95 %, 026-03 97 %).

**The other deep falls (the baseline's, same dates):** 2022-11 13.39 % → 10.21 %; 2017-01 12.51 % → 10.85 %; 2016-06
12.47 % → 12.47 %; 2017-03 12.33 % → 10.64 %. Its own 5 deepest: the bleed 16.98 %, 2016-06 12.47 %, 2022-06 → 2022-11
11.46 %, 2019-06 → 2019-12 10.88 %, 2017-01 10.85 %.

Against the curve card's definition of "helps" (Calmar above the baseline on both spans AND worst fall at the factors
lower): Calmar is below the baseline on both spans; the worst fall at the factors is 0.03 points lower on all years,
0.41 points higher on 2022-26.

Untested: as `PROTECT_OWN_RESULTS_STRATEGY_RUN.md` (daily-close simulation, no cap or safety stop, few falls).
