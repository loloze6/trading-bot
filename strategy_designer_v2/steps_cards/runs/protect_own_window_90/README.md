# The own-results protection at N = 90 days (2026-12-09)

One point of the window curve (`runs/OWN_RESULTS_WINDOW_CURVE_RUN.md`, purpose and expected outcomes written by the
designer before any session ran). MEASURE ONLY: no backtest, no model call, nothing in `trading-bot/` changed.

The rule: halve all of a strategy's positions while its own last 90 days, all coins together, are in loss, read at the
previous close. Script: `protect_own_window_90.py`, a copy of
`protect_own_results_strategy/protect_own_results_strategy.py` with only the window changed (90 in place of the 30-day
sensitivity; keep-the-gain and "both" left out; 60 days kept to check the copy reproduces). Run on a venv made from
`trading-bot/requirements.txt` (pandas 2.3.3), about 12 s; rerun twice, the four output files identical.

**Check.** The baseline reproduces `expected_range.daily.csv.gz` "after measured costs" on all 3,864 days (largest
difference 5e-10); Calmar 2.711 / 1.521, worst fall at the factors 21.38 %. The 60-day line gives exactly the numbers of
`PROTECT_OWN_RESULTS_STRATEGY_RUN.md` (3.123 / 1.753, 17.03 %).

| | No protection | Own results, 60 days (known) | **Own results, 90 days** |
|---|---|---|---|
| Calmar, all years / 2022-26 | 2.711 / 1.521 | 3.123 / 1.753 | **2.207 / 1.154** |
| Worst fall at the factors, all years / 2022-26 | 21.38 % / 22.91 % | 17.03 % / 18.42 % | **23.51 % / 25.71 %** |
| Size that follows (0.40 ÷ (2 × fall)) | 0.9355 | 1.1744 | **0.8507** |
| Sharpe, all years / 2022-26 | 2.204 / 1.474 | 2.158 / 1.462 | **2.127 / 1.346** |
| Yearly return at the file's size, all years / 2022-26 | 46.7 % / 26.2 % | 40.6 % / 22.8 % | 39.7 % / 20.8 % |
| **Yearly return at the accepted fall, all years / 2022-26** | 46.7 % / 26.2 % | 52.2 % / 29.0 % | **35.6 % / 18.4 %** |
| The bleed 2025-07-22 → 2026-05-17, depth on the same dates | 17.24 % | 13.01 % | **17.98 %** |
| Held strategy-coin-days halved, all years / 2022-26 | | 39.8 % / 45.8 % | **35.5 % / 41.5 %** |
| Portfolio days with at least one strategy halved, all years / 2022-26 | | 97.1 % / 99.8 % | 96.4 % / 100 % |

By the curve card's definition ("helps" = Calmar above the baseline on both spans and the worst fall at the factors
lower), **90 days does not help**: Calmar lower on both spans, worst fall at the factors higher.

**The 5 deepest falls of the baseline, depth on the same dates (none / 60 d / 90 d):** the bleed 17.24 / 13.01 /
17.98 %; 2022-11-05 → 11-09 13.39 / 10.47 / 10.32 %; 2017-01 12.51 / 10.73 / 10.76 %; 2016-06 12.47 / 11.71 / 11.39 %;
2017-03 12.33 / 10.91 / 9.86 %. At 90 days the sharp falls are cut about as much as at 60, but the bleed is deeper, and
its trough moves later (2026-08-14, the protected portfolio still falling near the end of the data), against 2026-01-27
at 60 days.

Share of days halved in the bleed, per strategy (`acts.csv`): 074-01 89 %, 011-01.b2.b2 84 %, 026-03 81 %, 001-01 71 %,
018-05 67 %, 030-03 6 %.

Outputs: `measures.csv`, `falls.csv`, `acts.csv`, `result.json`.

Untested (as the 60-day run): daily-close simulation (approximate for the intraday strategies), no cap or safety stop,
few falls, unweighted coin sum per strategy.
