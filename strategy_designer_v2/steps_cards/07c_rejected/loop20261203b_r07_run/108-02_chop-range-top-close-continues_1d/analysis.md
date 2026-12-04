---
line: 7.c no effect
backtest: 108-02_chop-range-top-close-continues_1d
idea tested: 108-02_chop-range-top-close-continues
step 5: no effect
step 6: not profitable enough
mode: one call
explorations: 3
cost: 0.5657 USD
---
## Findings
- **F1:** In choppy agitated markets, the idea's own situation shows nothing: closes in the top fifth of the 30-day range return +0.05 % over holding over the next 5 days (t 0.02, 19 cases, 15 days), and closes within 3 % of the 30-day high return -1.26 % (t -0.37, 10 cases), so the grading by nearness to the high fails at the very top.
- **F2:** Strength that has paused does carry. Coins with a positive 20-day return and a negative 5-day return beat holding by +6.89 % over the next 5 days (t 3.11, 15 cases, 13 days; total move +8.46 %) and by +5.28 % over the next 3 days (t 2.75, 28 cases, 22 days).
- **F3:** The same holds for coins in the upper half of their 30-day range. Those that fell over the last 5 days beat holding by +9.50 % over 5 days (t 4.48, 11 cases) and +6.28 % over 3 days (t 2.86, 23 cases). Those still climbing beat it by only +1.38 % (t 0.65, 35 cases) and +0.51 % (t 0.30, 58 cases).
- **F4:** The deeper the pause, the larger the rise, though not cleanly. Among coins up over 20 days, the 5-day excess falls from +10.4 % after a 5-day drop beyond 5 % (t 2.78, 7 cases), to +3.8 % after a 0–5 % drop, to +1.1 % after a 0–5 % rise, then -1.3 % after a rise above 15 % (t -0.23, 10 cases), with a 3-day correlation of -0.20 between the 5-day move and the excess.
- **F5:** The same picture shows in the range: closes in the 0.6–0.8 band beat holding by +5.46 % over 5 days (t 1.92, 22 cases) and +5.17 % over 3 days (t 1.95, 35 cases), and closes 7–12 % below the 30-day high by +9.97 % over 5 days (t 2.20, 19 cases), while closes more than 20 % below lose 3.29 % (t -1.09).
- **F6:** The paused-strength effect is not carried by one coin or one year. Upper-half coins that pulled back have a positive mean 3-day excess on all four coins with cases: ETH +9.0 %, LTC +5.7 %, XMR +6.3 %, ZEC +5.9 %. They are also positive in every year with cases, from 2017 to 2021 (+4.3 % to +9.6 %). The samples are small: 11 to 28 cases.
- **F7:** The paused-strength move is about 20 to 30 times the 0.30 % cost of a trade, against a total move for the tested idea of +0.25 %, which is 0.9 times that cost.

## Ideas
- `108-02.c1_agitated-chop-strength-dip-continues` (from F1, F2, F4, F6, F7): In a choppy, agitated market, a coin with a gain over the past 20 days whose close has fallen over the past 5 days rises over the next 5 days, and the larger its 5-day fall within its 20-day gain, the larger the rise.
- `108-02.c2_range-top-pullback-resumes-rising` (from F3, F5, F6, F7): In a choppy, agitated market, a coin closing in the upper half of its 30-day high-low range after a fall over the past 5 days rises over the next 3 days, and the deeper that 5-day fall, the larger the rise.

Explorations: `exploration/` (each round's function and its result). Ideas: `ideas/`.
