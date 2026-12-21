---
line: 7.e profitable but not proven
backtest: 133-05.g3.d3.b1.b1_outsized-rise-uptrend-agitated_1d
idea tested: 133-05.g3.d3.b1.b1_outsized-rise-uptrend-agitated
step 5: no effect
step 6: profitable enough
mode: one call
explorations: 2
cost: 0.4253 USD
---
## Findings
- **F1:** The book's gain is half the coins' own rise and half regime choice, not the forecast's timing. On agitated coin-days its mean gain is 23.5 bps a day, of which 12.0 bps is the market's own rise. The coin rises the same on agitated days with and without a position (52.6 bps in, t 2.98; 52.4 bps out, t 2.37). The rest comes from the agitated regime itself: the daily excess return is +19.5 bps there (t 1.41, 2445 coin-days) against −19.3 bps in calm (t −1.92, 2708).
- **F2:** The tested grading runs backwards. On agitated up days with a positive 20-day return, the 5-day excess falls as the day's scaled rise grows: +9.7 % after the smallest tercile (z 0.20, t 2.98, 39 cases), +3.0 % in the middle (t 1.67), +0.8 % after the largest (z 1.85, t 0.27). At 10 days it is +8.1 % (t 2.40) for the smallest against +3.2 % (t 0.70) for the largest. This matches the verdict's slope t of −1.89.
- **F3:** What carries the 5-day excess is a moderate positive 20-day return, not a big day. In agitated markets the 5-day excess by quintile of the scaled 20-day return reads −0.4 %, +0.9 %, +2.7 % (t 1.81), +2.8 % (t 1.69), +1.3 % (t 0.72). By raw 20-day return quartile, the third quartile (+11.5 %) gives +4.0 % (t 2.73) and the top quartile (+55 %) only +1.3 % (t 0.83).
- **F4:** The gain is concentrated. LTC (3.20) and ADA (1.67) carry 4.87 of the 5.77 summed daily gain, while ATOM (−0.10) and DOGE (−0.03) lose. Window w16 (2.04) and w4 (1.53) carry about 62 % of it, and the top 10 of 512 trades carry 1720 of 5703 summed trade-percent.
- **F5:** Inside the agitated regime the book earns more off-trend than in uptrends. Mean gain is 38.1 bps a day in choppy against 17.8 bps in rising. Daily coin excess is +45.9 bps in choppy agitated (t 1.61) and +37.4 bps in falling agitated (t 1.60), against +4.7 bps in rising agitated (t 0.25).
- **F6:** The mirror shows in calm markets. Coins whose scaled 20-day return is flat or negative keep falling: the 5-day excess is −2.2 %, −2.4 %, −2.6 % in the three lowest quintiles (t −1.74, −2.54, −3.22), and the 10-day excess is −4.7 %, −3.8 %, −6.9 % (t −2.28, −2.40, −3.95). The two highest quintiles sit near 0 (−0.04 % and +0.3 % at 5 days).

## Ideas
- `133-05.g3.d3.b1.b1.e1_agitated-quiet-climb-continues` (from F2, F3, F1): In an agitated market, while a coin's 20-day return is positive, the smaller its last up day is compared with its daily moves over the last 20 days, the more the coin rises over the next 5 days.
- `133-05.g3.d3.b1.b1.e2_calm-weak-month-keeps-sliding` (from F6, F1): In a calm market, the lower a coin's 20-day return is against its daily moves over those 20 days, the more the coin falls over the next 10 days.

Explorations: `exploration/` (each round's function and its result). Ideas: `ideas/`.
