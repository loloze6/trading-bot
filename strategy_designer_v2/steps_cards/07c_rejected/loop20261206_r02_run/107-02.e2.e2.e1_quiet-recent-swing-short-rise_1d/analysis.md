---
line: 7.c no effect
backtest: 107-02.e2.e2.e1_quiet-recent-swing-short-rise_1d
idea tested: 107-02.e2.e2.e1_quiet-recent-swing-short-rise
step 5: no effect
step 6: profitable enough
mode: one call
explorations: 2
cost: 0.4104 USD
---
## Findings
- **F1:** The tested forecast does work in the explore half. On the rising-calm 10-day grid, the slope of the demeaned 10-day return on the forecast has t +2.26 (108 cases). The t stays between +2.36 and +3.43 at every other grid offset. So the verdict's pooled t of +0.36 over 264 cases comes from the windows and coins this exploration does not see. Those include ALGO, CRV, FIL, DOGE, LDO and GRT, which have no bars in w1 to w18.
- **F2:** What predicts is the low recent swing itself, which works on the long side. Coins in the lowest third of 20-day swing beat their coin's normal 10-day drift by +4.7 % (t 2.15, n 29), a total move of +7.5 %. The middle third beats it by +5.4 % (t 1.39, n 29). The highest third falls short by 6.8 % (t -2.57, n 30), a total move of -4.4 %. The 20-day swing's slope t is negative at all ten grid offsets (-2.07 to -3.65).
- **F3:** The brief's own measure, the share of up days over 20 days, adds nothing. Its slope t on the 10-day demeaned return is +1.11 (n 88), between -0.53 and +1.01 at the other offsets, and +0.43 to +1.11 across the 3- to 20-day horizons. Holding the 20-day return and average up-day size fixed, its t is -0.83.
- **F4:** The size of the up days carries the brief's contrast. With the share of up days and the 20-day return held fixed, a larger average up day over the last 20 days predicts a weaker 10-day move (t -2.58, n 88). The 20-day return itself stays positive (t +2.07). The average up day's slope t is -1.69 to -2.50 at seven of ten grid offsets.
- **F5:** The quiet-swing effect holds on the long-history coins. On rising-calm bars, the correlation between the 20-day swing and the demeaned 10-day return is -0.19 on BTC (423 bars), -0.43 on ETH (314), -0.50 on LTC (42), -0.31 on XRP (94) and -0.33 on ZEC (98). Only BCH, with 21 bars, goes the other way (+0.48).
- **F6:** The effect is not spread evenly over years. By year on the grid, the swing's correlation with the demeaned 10-day return is -0.37 in 2020 (36 cases), only -0.07 to -0.10 in 2016 and 2019, and +0.15 in 2021 (21 cases). Its sign can turn by period.
- **F7:** The size is large enough against costs where the effect holds. The quietest-third total move of +7.5 % over 10 days is about 23 times the 0.32 % cost of a trade, against a full-sample total move of +0.35 % (1.1 times the cost).

## Ideas
- `107-02.e2.e2.e1.c1_small-up-days-continue` (from F4, F3, F2, F7): In a rising, calm market, the smaller a coin's average up day over its last 20 days for the size of its 20-day rise, the more the coin rises over the next 10 days.
- `107-02.e2.e2.e1.c2_quiet-swing-established-coins` (from F1, F5, F7): In a rising, calm market, the lower a coin's swing over its last 20 days compared with its own usual swing, the more the coin rises over the next 10 days.

Explorations: `exploration/` (each round's function and its result). Ideas: `ideas/`.
