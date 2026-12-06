---
line: 7.b inconclusive
backtest: 064-01.g2.c1.c2.c1_volume-swell-fades-ten-days_1d
idea tested: 064-01.g2.c1.c2.c1_volume-swell-fades-ten-days
step 5: inconclusive
step 6: not profitable enough
mode: one call
explorations: 2
cost: 0.3967 USD
---
## Findings
- **F1:** Step 5's main measure is on the side the idea predicts but short of the bar (t +1.03 over 371 grid cases; the supporting difference is +2.5 % with Welch t 1.35). My recomputation on the explore half gives the same picture at every horizon: the main t is 1.74 at 5 days, 1.65 at 10 days and 1.89 at 20 days, on 144 cases. The effect is consistent but too faint for this sample.
- **F2:** The positive measure comes almost entirely from the long half. Shrunk-volume cases beat the coin's normal 10-day return by +2.7 % (79 cases); on the strict 10-day grid they beat it by +8.1 % (t 1.96, 37 cases). The lowest volume-ratio quintile (ratio −0.50) alone shows +17.7 % over 10 days and +41.3 % over 20 days, on 14 cases.
- **F3:** The short half, which is this research's side, shows no fall. Grown-volume cases are −1.2 % against the coin's normal 10-day return (t −0.40, 56 cases), and in total they still rise +1.7 % over 10 days. On the strict grid they are −0.2 % (t −0.04, 21 cases) and +3.3 % over 20 days. Across terciles of growth the move is not graded (−4.6 %, +15.9 %, −11.9 %, 7 cases each).
- **F4:** Where the short half does fall, it is split by coin and by year, not by a regime condition. Over 10 days, grown-volume cases fall in XRP (−26.6 %, 5 cases), XMR (−2.3 %, 10) and ZEC (−1.3 %, 7), but rise in BTC (+2.9 %, 26) and ETH (+3.0 %, 8). They rise +7.9 % in 2017 (17 cases) and fall in 2018 to 2021. Market moves this large (a 10-day standard deviation of 12 to 35 % per quartile) drown a mean of about 1 %.
- **F5:** The test sees few cases because rising agitated days are only 16 % of the coins' days. On the explore half, 5 coins give just 144 grid cases. The data available holds 13 more coins in rising agitated periods: LTC, ADA, DOGE, LINK, TRX, UNI, AAVE, AVAX, SOL, INJ, NEAR, SUI, TAO and ONDO, many of them in folds A and D.
- **F6:** As tested, the book cannot pay on the short side. The total move per case is −0.88 % against a cost of 0.29 % per trade, but the grown-volume cases this research would short gain +1.7 % in total over 10 days (F3). The book lost money: Sharpe −0.53, yearly return −28.8 %.

## Ideas
- `064-01.g2.c1.c2.c1.b1_volume-swell-fades-more-coins` (from F1, F5, F2, F3): In a rising, agitated market, the larger a coin's 30-day total volume has grown against the 30 days before, taken as the plain ratio of the two months' volume, the lower its return over the next 10 days.

Explorations: `exploration/` (each round's function and its result). Ideas: `ideas/`.
