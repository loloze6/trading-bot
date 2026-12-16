---
line: 7.e profitable but not proven
backtest: 133-02_up-versus-down-day-volume_1d
idea tested: 133-02_up-versus-down-day-volume
step 5: inconclusive
step 6: profitable enough
mode: one call
explorations: 2
cost: 0.4356 USD
---
## Findings
- **F1:** The book's gain on the days of its regime is mostly timing, not the market's own rise. Of a mean 37.4 bps a day over 801 regime days, the market part is 12.4 bps and timing is 25.0 bps (t 2.59). Holding the same coin-days earned 68.7 bps a day, with a Sharpe of 2.64 against the book's 2.60 on the explore half.
- **F2:** The raw up-day versus down-day mean-volume log ratio predicts excess returns in rising calm. Its predictive strength is highest at the shortest horizon and falls as the horizon grows. On non-overlapping grids its slope t is 3.34 at 1 day (1055 cases), 2.86 at 3 days (337), 2.58 at 5 days (201) and 2.57 at 10 days (98). The plan measured it at 5 days with zero forecasts included, where step 5 found t 1.90 on 616 cases.
- **F3:** The lean is not a stand-in for the price's own path or for volume level. Controlling for the 20-day return, the share of up days and the 20-day against 120-day volume, its t stays at 3.24 at 1 day (733 cases) and 3.11 at 3 days (233). The 20-day return has t 0.26 and 0.22 there.
- **F4:** The effect lives in rising calm only. The same raw ratio has a 1-day slope t of 3.34 in rising calm (1055 cases) and between -1.14 and +1.19 in every other regime. Examples: rising agitated 0.55 (1646 cases), falling calm -1.14 (1300 cases), choppy calm 0.34 (675 cases).
- **F5:** The effect is graded but uneven at 5 days. Across quintiles of the ratio in rising calm, the 5-day excess return runs -1.15 %, +1.13 %, -0.21 %, +2.89 % and +4.66 % (about 49 cases each).
- **F6:** The effect is graded at 3 days too. The 3-day excess runs -0.67 %, -0.55 %, +0.82 %, +1.50 % and +1.60 % across quintiles (about 67 cases each), while the share of up days stays flat at 0.55 to 0.57.
- **F7:** The gain is concentrated. ETH contributes 2.16 and BTC 1.22 of the 4.21 summed position-day returns, and the 10 best of 337 trades carry 1658 of 4036 summed net trade percent. By coin, the 1-day slope t is 3.08 for ETH, 2.24 for XRP and 1.17 for BTC. By year it is 2.21 in 2020 only, with -1.03 in 2019.

## Ideas
- `133-02.e1_volume-lean-next-day-drift` (from F2, F3, F4, F1): In a rising calm market, the heavier a coin's average volume on its up days is than its average volume on its down days over the last 20 days, the more its price rises over the next 1 day.
- `133-02.e2_volume-lean-three-day-drift` (from F2, F3, F6, F4): In a rising calm market, the heavier a coin's average volume on its up days is than its average volume on its down days over the last 20 days, the more its price rises over the next 3 days.

Explorations: `exploration/` (each round's function and its result). Ideas: `ideas/`.
