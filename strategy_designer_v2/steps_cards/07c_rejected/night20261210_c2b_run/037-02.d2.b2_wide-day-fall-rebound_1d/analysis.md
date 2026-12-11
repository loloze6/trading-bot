---
line: 7.c no effect
backtest: 037-02.d2.b2_wide-day-fall-rebound_1d
idea tested: 037-02.d2.b2_wide-day-fall-rebound
step 5: no effect
step 6: not profitable enough
mode: one call
explorations: 2
cost: 0.3729 USD
---
## Findings
- **F1:** On the down days of falling agitated markets (152 cases in the explore windows), the day's width, its high-to-low range over the mean range of the prior 20 days, does not predict the next day's excess return: day-clustered slope t 0.68 at 1 day and 1.39 at 2 days, Spearman 0.03 (p 0.68), and the terciles of width differ little (+0.53 %, +0.42 %, +0.79 %, all t under 1.31).
- **F2:** What drives the next days is the size of the fall against the coin's own recent daily swings, its fall over the standard deviation of its prior 20 daily returns. Its slope t is 1.44 at 1 day and 1.96 at 2 days. Its top tercile earns +1.59 % excess the next day (t 2.34, 50 cases), against -0.20 % for the bottom tercile. Over 2 days the top tercile earns +5.44 % (t 2.68, 22 non-overlapping cases) and the bottom tercile -1.21 %.
- **F3:** Inside that top tercile of falls against recent swings, width adds nothing. The wider half earns +1.72 % the next day (24 cases) and the narrower half +1.48 % (26 cases), so the brief's claim that narrow-day falls do not rebound is not seen.
- **F4:** The rebound after the largest falls against recent swings shows on every coin with cases in the regime: ATOM +2.7 % (9 cases), ETH +0.7 % (7), LTC +1.3 % (26), XMR +2.1 % (8). It also shows in every year with cases, 2019 to 2021 (+0.9 % to +2.3 % for the top two quintiles of the tested product).
- **F5:** The tested product of fall and width ranks the next day only weakly (Spearman 0.11, p 0.17). Its top quintile earns +1.91 % (t 1.99, 30 cases) but its middle quintiles are near 0. What the product holds comes from the fall's size: the fall quartiles rise from -0.47 % to +1.25 % and +1.11 %, while the width terciles stay flat.
- **F6:** The move after the largest falls against recent swings is several times the 0.34 % cost of a trade: +1.59 % over 1 day and +5.44 % over 2 days in the top tercile. The tested idea's total move was +0.34 % per case, 1.0 times the cost.

## Ideas
- `037-02.d2.b2.c1_swing-scaled-fall-rebounds` (from F2, F3, F4, F6): In a falling, agitated market, the larger a coin's one-day fall measured against the standard deviation of its own daily returns over the past 20 days, the larger its rise over the next two days.
- `037-02.d2.b2.c2_large-fall-rebounds-two-days` (from F1, F5, F2): In a falling, agitated market, the larger a coin's one-day fall in percent, the larger its rise over the next two days.

Explorations: `exploration/` (each round's function and its result). Ideas: `ideas/`.
