---
line: 7.c no effect
backtest: 133-03_up-volume-share-shift-rise_1d
idea tested: 133-03_up-volume-share-shift-rise
step 5: no effect
step 6: profitable enough
mode: one call
explorations: 2
cost: 0.3975 USD
---
## Findings
- **F1:** The tested shift (the up-day volume share of the last 10 days minus that of the 20 days before) does not grade the next move in rising calm markets: on in-regime grid cases its correlation with the 5-day excess return is 0.075 (t 1.03, 190 cases), 0.113 at 10 days (t 1.08, 92 cases), and with the 10-day share and the 10-day return added its own coefficient turns negative (t -0.57); step 5 read t 0.47 on 616 cases.
- **F2:** The 5-day excess return is U-shaped across quintiles of the shift, not rising with it: +3.1 % in the lowest quintile, -0.6 %, +0.7 %, +0.7 % in the middle three and +4.3 % in the highest (38 cases each), so a shift toward down days is followed by gains as large as a shift toward up days.
- **F3:** What does grade the next move is how far the 30-day up-day volume share exceeds the 30-day share of up days (volume leaning on up days beyond what the count of up days explains): day-clustered slope t 2.49 at 5 days (190 cases, 120 days), 2.82 at 10 days (92 cases, 58 days) and 2.72 at 20 days (41 cases, 25 days); the plain 30-day share is weaker (t 1.38 at 5 days, 1.34 at 10) and the share of up days alone predicts nothing (t -0.07 at 5 days, 0.02 at 10).
- **F4:** The volume lean is not the price path in disguise: with the 30-day return added, its t stays 2.74 at 5 days and 2.98 at 10 days, while the 30-day return's own t is -0.01 and -0.26.
- **F5:** Graded by terciles of that lean, the 5-day excess return is -1.8 %, +2.5 % and +4.2 % (63, 63 and 64 cases), and the raw 5-day return -0.1 %, +4.1 % and +5.6 %, so in rising calm markets the lowest tercile earns nothing while the highest earns about 5.6 % in 5 days before costs (0.32 % per trade).
- **F6:** The lean's link with the 10-day excess return holds in both halves of the explore windows (correlation 0.43 on w1-w9, 23 cases; 0.24 on w10-w18, 69 cases) and is positive on ETH (0.47, 32 cases), XRP (0.86, 8), BCH (0.51, 6), BTC (0.10, 35) and ZEC (0.05, 10).

## Ideas
- `133-03.c1_up-day-volume-weight-lean` (from F3, F4, F5, F6): In a rising calm market, the more a coin's share of volume traded on up days over the last 30 days exceeds its share of up days over those 30 days, the more its price rises over the next 10 days.
- `133-03.c2_up-volume-weight-short-horizon` (from F1, F2, F3, F5): In a rising calm market, the more a coin's share of volume traded on up days over the last 30 days exceeds its share of up days over those 30 days, the more its price rises over the next 5 days.

Explorations: `exploration/` (each round's function and its result). Ideas: `ideas/`.
