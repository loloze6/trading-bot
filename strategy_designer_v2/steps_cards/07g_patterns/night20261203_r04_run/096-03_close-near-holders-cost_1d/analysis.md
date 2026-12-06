---
line: 7.g patterns
backtest: 096-03_close-near-holders-cost_1d
idea tested: 096-03_close-near-holders-cost
step 5: no effect
step 6: not profitable enough
mode: one call
explorations: 2
cost: 0.3795 USD
---
## Findings
- **F1:** The tested closeness to the 200-day VWAP does not grade the fall. Across its quintiles from farthest to nearest the cost line, the 5-day short-signed excess return reads +2.6 %, +0.6 %, +1.6 %, -0.6 % and +1.1 %, with Spearman rho -0.10 (p 0.18) on 181 falling-calm grid cases over 96 days.
- **F2:** The strongest pattern was that sharp down days were followed by further falls, and it did not hold up. On the main 5-day grid, the lowest quintile of the day's own return was followed by a short-signed excess of +4.1 % (t 3.06, 35 cases), and the slope on the volatility-scaled day return had t -1.89 (156 cases, 86 days). On the other four starting offsets of the same grid the slope's t was -0.22, -0.02, +0.37 and -1.02. Over 1, 3 and 10 days it was +0.78, +0.05 and +0.16.
- **F3:** Almost all of that sharp-down-day pattern comes from one stretch of time. The lowest-quintile cases fall 38 of 40 in 2018–2019 (windows w8, w9 and w12, mean excess +3.0 % to +7.1 %), and the one 2021 case reads -11.3 %.
- **F4:** The short loses even before costs. On these falling-calm cases its mean total return is -0.42 % per 5 days, against a mean excess over drift of +1.07 %, because the coins' average 5-day drift is positive. By year, the excess is +3.6 % in 2018 (81 cases), +2.4 % in 2019 (42), -4.9 % in 2020 (33) and -2.7 % in 2021 (14).
- **F5:** No other angle stood out once allowance is made for the about 45 cuts examined. Measured on the 5-day excess, I looked at the 5-, 10- and 20-day returns, the position in the 20-day range, the relative range and volume, where the close sits in the day's range, the weekday, and the coin. In each, no quintile had a |t| above 3.1 and no rank correlation had p below 0.03. The weekday means ranged from -1.0 % to +4.8 % on only 22 to 29 cases each.

## Ideas
- No ideas: Nothing stood out from chance in falling calm markets for shorts. The tested VWAP closeness has no grading (F1), the one candidate pattern vanishes on other grid offsets and horizons and sits in a single stretch of years (F2, F3), and no other angle passes the bar that this many looks require (F5).

Explorations: `exploration/` (each round's function and its result). Ideas: `ideas/`.
