---
line: 7.c no effect
backtest: 133-02_low-funding-precedes-rise_1d
idea tested: 133-02_low-funding-precedes-rise
step 5: no effect
step 6: not profitable enough
mode: one call
explorations: 2
cost: 0.3605 USD
---
## Findings
- **F1:** The tested relation is absent at every horizon. The slope of the excess return on the signed funding deviation has t -0.41 at 1 day (2275 cases), -0.76 at 3 days (743), +0.32 at 5 days (443), -0.02 at 10 days (203) and -0.69 at 20 days (83). This matches step 5's t of -0.023 and its unusual move of -0.30 % per case (t -0.90).
- **F2:** Where funding was furthest below its usual level, the coin did not do better. With funding z under -1.5, the 5-day excess was -0.68 % (10 cases). In the coin's lowest quintile of funding deviation it was +0.77 % (t 0.50, 111 cases), close to the top quintile's +3.6 %.
- **F3:** Raw negative funding is too rare to carry the low-funding side. It occurs in only 28 of 443 five-day cases (+2.4 % excess, t 0.58). Funding sits at its baseline value of 0.0003 for at least the 25th to 50th percentiles, so most days carry no deviation at all.
- **F4:** The market leaned the other way, towards persistence. Ranked within each coin, a higher funding deviation was followed by a higher excess return: slope t +1.20 at 5 days (563 cases) and +1.38 at 10 days (263 cases). The top quintile of deviation gained +3.6 % over 5 days (t 1.22) and +4.5 % over 10 days (t 0.86). The 40–60 % quintile lost 3.1 % (t -1.80) and 3.4 % (t -1.01).
- **F5:** The same lean appears on the funding level itself. The coin's top quintile of funding was followed by +4.0 % excess over 5 days (t 1.30, 115 cases) and +8.2 % over 10 days (t 1.12, 54 cases). The lower four quintiles were all negative at 5 days, between -0.9 % and -1.3 %.
- **F6:** The persistence lean is concentrated after a rise. When the coin's 10-day return was positive, the 5-day slope on the funding-deviation rank was +0.079 (t 1.55, 315 cases). After a 10-day fall it was -0.039 (t -1.00, 248 cases).
- **F7:** No regime holds the tested reversal. The 5-day slope is t 1.12 in choppy, 0.44 in falling and -0.31 in rising markets, and t 1.57 in calm against -0.50 in agitated markets. The top-quintile moves (+3.6 % over 5 days) are about ten times the 0.32 % cost of a trade, so cost would not decide a persistence idea.

## Ideas
- `133-02.c1_high-funding-persists-upward` (from F4, F5, F1): The further a coin's perpetual funding over the last day rises above its own usual level over the past 90 days, the more the coin's price rises over the next 10 days.
- `133-02.c2_hot-funding-extends-rallies` (from F6, F4): The further a coin's perpetual funding over the last day rises above its own usual level over the past 90 days, after the coin has risen over the last 10 days, the more the coin's price rises over the next 5 days.

Explorations: `exploration/` (each round's function and its result). Ideas: `ideas/`.
