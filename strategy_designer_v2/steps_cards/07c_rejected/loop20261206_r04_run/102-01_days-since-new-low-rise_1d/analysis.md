---
line: 7.c no effect
backtest: 102-01_days-since-new-low-rise_1d
idea tested: 102-01_days-since-new-low-rise
step 5: no effect
step 6: not profitable enough
mode: one call
explorations: 2
cost: 0.3909 USD
---
## Findings
- **F1:** In falling agitated bars, the stated idea reverses: the slope of the 5-day excess return on the days since the last 30-day low is negative at every horizon from 1 to 5 days (t −1.62 at 1 day with 415 cases, −1.44 at 3 days with 138, −2.07 at 5 days with 82), and it is flat at 10 and 20 days (t −0.40 and +0.22).
- **F2:** Measured as recency (1/(1+days since the low)), a fresh low grades the next days' rise: t +2.35 at 1 day (415 cases), +2.64 at 2 days (205), +1.31 at 3 days (138) and +2.61 at 5 days (82); it stays almost unchanged when the distance from the low is added (t +2.33, +2.59, +1.28, +2.33), while the distance adds nothing (t +0.35, +0.27, +0.10, −0.37).
- **F3:** Cases within 5 days of a new low earn more than later cases: +1.21 % against +0.35 % excess over 1 day (54 against 361 cases, Welch t 1.44), and +9.8 % against +1.1 % over 5 days (13 cases, Welch t 3.30); clustered by day, the near-low excess has t 1.68 over 1 day (32 days) and t 1.68 over 5 days (7 days), so it is thin.
- **F4:** The 1-day near-low excess is positive at every depth of the fall into the low (+1.21 %, +1.69 % and +0.76 % across the three thirds of the 30-day drawdown), and the 5-day hit rate is 89 % for lows 3 to 5 days old (9 cases), against 45 to 64 % for lows older than 10 days.
- **F5:** The recency effect lives in this regime only: outside falling agitated it is absent or reversed (t −0.72 at 1 day with 5461 cases, −1.96 at 5 days with 1057).
- **F6:** The effect is uneven across years and coins: by year, the 1-day recency t is +3.73 in 2021 (184 cases) but −0.39 to −0.29 in 2018–2020; by coin, it is positive on all four coins at 1 day (LTC +1.97, ZEC +1.46, BTC +0.59, XRP +0.47), and over 3 days XRP has t +2.57.
- **F7:** In size, the near-low 1-day excess (+1.2 %) and 2-day excess (+2.4 %) are 4 to 8 times the 0.29 % cost of a trade, whereas the tested book's whole-regime unusual move was +0.55 % over 5 days with t 0.90.

## Ideas
- `102-01.c1_fresh-low-bounces-short` (from F1, F2, F3, F5, F7): In a falling, agitated market, the fewer days have passed since the coin's low last set a new 30-day low, the more its price rises over the next 2 days.
- `102-01.c2_fresh-low-weekly-rebound` (from F2, F3, F4, F6): In a falling, agitated market, the fewer days have passed since the coin's low last set a new 30-day low, the more its price rises over the next 5 days.

Explorations: `exploration/` (each round's function and its result). Ideas: `ideas/`.
