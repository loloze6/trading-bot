---
line: 7.b inconclusive
backtest: 103-01.b2_wide-range-day-3-day-rise_1d
idea tested: 103-01.b2_wide-range-day-3-day-rise
step 5: inconclusive
step 6: not profitable enough
mode: one call
explorations: 2
cost: 0.3934 USD
---
## Findings
- **F1:** Step 5's main measure points the way the idea predicts but falls short of the bar: the slope t is +1.52 on 1,373 in-regime grid cases (509 with forecast above 0). The unusual move is +0.56 % per case over 3 days, with t 1.02 on 445 days, a strength of 0.066. So the effect has the size of a real idea (about 0.05), but this data cannot tell it from 0.
- **F2:** The effect is not graded along the width. It sits almost entirely in the widest fifth of days. On the explore half's 3-day grid (497 in-regime cases), the widest fifth (range about 1.98 times its 20-day mean) has a mean excess return of +2.78 % (n 100, total +3.73 %). The other four fifths sit near zero: +0.58 %, +0.26 %, -0.34 % and -0.37 %. Days just wider than usual (mean multiple +0.11) earn -0.37 %. A linear forecast spreads its weight over many cases that carry no move, which dilutes the slope (t 0.99 on this half).
- **F3:** The close's direction is mixed between the halves, which is why the supporting check failed. On the explore half, wide down days earn +1.27 % excess (n 81) and wide up days +1.32 % (n 99), against -0.61 % for narrow down days and +0.87 % for narrow up days. On all windows, step 5 found -0.06 % on its 247 wide down days.
- **F4:** No other horizon shows the effect more clearly than the plan's 3 days. On the same grid, the slope t of excess return on the clipped width is -1.11 at 1 day (1,530 cases), +0.99 at 3 days (497), -1.48 at 5 days (297) and +0.48 at 10 days (145).
- **F5:** The effect is uneven across coins and years, which adds noise rather than marking a clean subset. Wide days beat narrow days on BTC (+1.90 % against -0.26 %, n 196), BCH, DOGE and ZEC. They do worse on ETH (+0.23 % against +1.52 %, n 129) and ATOM (-1.94 % against -0.73 %). In 2017, wide and narrow days earn alike (+2.15 % against +2.44 %, n 142); in 2021, wide days earn +1.42 % against +0.35 % (n 207).
- **F6:** The backtest ran on few coins, and more are available. The explore half holds 6 coins with 6,786 bars between them, and only 16 % of coin-days are in the regime. The data offers 19 coins on 1d bars over folds A to D, so more in-regime cases can be had without narrowing the idea.

## Ideas
- `103-01.b2.b1_wide-day-rise-more-coins` (from F1, F6): In a rising, agitated market, the wider a day's high-to-low range is against the coin's average daily high-to-low range over the past 20 days, the larger the coin's rise over the next 3 days, whether that day closed up or down.
- `103-01.b2.b2_widest-days-rise-three-days` (from F2, F3, F4): In a rising, agitated market, the further a day's high-to-low range rises above twice the coin's average daily high-to-low range over the past 20 days, the larger the coin's rise over the next 3 days, whether that day closed up or down.

Explorations: `exploration/` (each round's function and its result). Ideas: `ideas/`.
