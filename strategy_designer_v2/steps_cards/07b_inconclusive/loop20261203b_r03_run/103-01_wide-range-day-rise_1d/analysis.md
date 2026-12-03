---
line: 7.b inconclusive
backtest: 103-01_wide-range-day-rise_1d
idea tested: 103-01_wide-range-day-rise
step 5: inconclusive
step 6: not profitable enough
mode: one call
explorations: 2
cost: 0.3872 USD
---
## Findings
- **F1:** Step 5's main slope is on the side the idea predicts but short of the bar, at +0.00182 with t 1.29 on 559 grid cases over 213 days, while the down-close slope is −0.00082. In the explore half only ETH, XMR, XRP and ADA ever reach the rising agitated regime (230, 176, 117 and 0 usable bars), so each 5-day grid holds just 101 cases.
- **F2:** Over 3 days instead of 5, the same graded relation shows. The excess return's slope on the range multiple is +0.040 (t 2.17, 170 non-overlapping cases), and its slope on the recorded forecast is +0.0042 (t 2.35). Over 5 days the slope is −0.0016 (t −0.05), and over 2 days it is −0.0021 (t −0.22).
- **F3:** Over 3 days the effect holds on down closes as well as up closes. The slope is +0.052 (t 1.52, 78 cases) on down-close days and +0.032 (t 1.57, 92 cases) on up-close days. In the widest quartile the excess is +2.85 % on down closes (25 cases) and +3.22 % on up closes (18 cases), against +2.26 % and −1.60 % in the narrowest. Over 5 days the down-close slope turns negative (−0.016, t −0.40), which is why the supporting check failed.
- **F4:** Over 5 days the relation is a hump, not a rise. The excess return by multiple quintile runs −2.4 %, +3.5 %, +4.4 %, +2.4 %, −1.1 % (about 20 cases each), so the widest days give back their move by day 5. Over 3 days the excess rises from the narrowest to the widest quartile.
- **F5:** The 3-day effect is the same sign on every coin but concentrated in one year. The slope is positive on ETH (+0.025, t 1.04, 76 cases), XMR (+0.043, t 1.66, 57) and XRP (+0.053, t 1.05, 37). By year it is +0.057 (t 2.55, 117 cases) in 2021 and −0.022 (t −0.67, 53 cases) in 2020, so the test has few independent periods of the regime.
- **F6:** The idea's size does not pay for a trade at the plan's horizon. The unusual move is −1.10 % per case (t −1.36, 325 days) and the total move is −0.56 % per case, against a 0.32 % cost per trade.

## Ideas
- `103-01.b1_wide-range-day-more-coins` (from F1, F5): In a rising, agitated market, the wider a day's high-to-low range is against the coin's average daily high-to-low range over the past 20 days, the larger the coin's rise over the next 5 days.
- `103-01.b2_wide-range-day-3-day-rise` (from F2, F3, F4): In a rising, agitated market, the wider a day's high-to-low range is against the coin's average daily high-to-low range over the past 20 days, the larger the coin's rise over the next 3 days, whether that day closed up or down.

Explorations: `exploration/` (each round's function and its result). Ideas: `ideas/`.
