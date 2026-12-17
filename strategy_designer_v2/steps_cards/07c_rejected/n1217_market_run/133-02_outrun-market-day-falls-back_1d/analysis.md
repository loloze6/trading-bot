---
line: 7.c no effect
backtest: 133-02_outrun-market-day-falls-back_1d
idea tested: 133-02_outrun-market-day-falls-back
step 5: no effect
step 6: not profitable enough
mode: one call
explorations: 2
cost: 0.4020 USD
---
## Findings
- **F1:** A coin's gap from the market's one-day move says nothing about what follows, at any horizon. Regressed on the gap standardised over its own past 60 days, the coin's later gap against the market has slopes with day-clustered t of 0.52 at 1 day (7,760 cases, 1,813 days), 0.52 at 3 days (2,524 cases, 622 days), -0.35 at 5 days and -0.15 at 10 days.
- **F2:** The tested short side is neither a reversal nor large enough to pay. After a coin outran the market, its drift-removed 3-day return in the short direction is -0.07 % (t -0.17, 1,270 cases), the same as after it lagged (-0.10 %, t -0.31, 1,716 cases). Step 5's size is +0.10 % per case (t 0.59), 0.3 times the 0.34 % cost of a trade.
- **F3:** What the market did instead is reverse the shared part of the move. The next-day coin return on the market's own one-day move has slope -0.124 with day-clustered t -2.76 (9,300 cases, 2,173 days). Holding the coin's gap fixed, the market coefficient is -0.125 (t -7.75) at 1 day and -0.48 (t -2.60) at 10 days.
- **F4:** This reversal is graded and sits mostly after market falls. On days in the market's lowest fifth (mean -6.9 %), the coin's next-day return averages +1.35 % (1,865 cases). It is +0.52 % in the second fifth and -0.34 % in the middle fifth. After the highest fifth (+6.4 %) it is +0.09 %, so the rise side gives back little.
- **F5:** Where the coin's own gap shows any sign, it points toward continuation, not reversal, and never with t of 2 or more. The largest outruns (standardised gap above 2) gain a further 6.3 % drift-removed over 3 days (t 1.58, 84 cases). Outruns in agitated markets continue (-1.27 % on the short side, t -1.25), while those in calm markets reverse (+0.69 %, t 1.49).
- **F6:** The tested short side has no stable sign across years. The drift-removed 3-day return after an outrun, in the short direction, is +1.20 % in 2016 (t 2.30), -4.49 % in 2017 (t -2.21), and has t between -0.5 and 1.6 in 2018 to 2021.

## Ideas
- `133-02.c1_market-down-day-rebounds` (from F3, F4, F1): When the crypto market's equal-weighted average falls over a day, a coin rises over the next day, and the larger the market's one-day fall, the larger the coin's rebound.

Explorations: `exploration/` (each round's function and its result). Ideas: `ideas/`.
