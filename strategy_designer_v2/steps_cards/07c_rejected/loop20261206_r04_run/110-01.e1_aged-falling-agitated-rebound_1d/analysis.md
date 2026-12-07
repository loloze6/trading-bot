---
line: 7.c no effect
backtest: 110-01.e1_aged-falling-agitated-rebound_1d
idea tested: 110-01.e1_aged-falling-agitated-rebound
step 5: no effect
step 6: profitable enough
mode: one call
explorations: 2
cost: 0.4088 USD
---
## Findings
- **F1:** The test missed the effect because its forecast stops growing early, not because the effect is absent: the forecast reaches its cap of 20 by about day 20 of a stretch (mean forecast 15.8 at ages 1–10, 19.6 at ages 11–20, exactly 20.0 at every age beyond). Its slope is therefore flat (5-day t 0.71, 79 cases; 1-day t 0.90, 406 cases), while the raw age of the stretch carries a positive slope on the same cases (5-day t 2.62, 79 cases; 1-day t 3.22, 406 cases; correlation of forecast and age only 0.40).
- **F2:** Inside falling agitated, the 5-day rise above drift grows with the stretch's age. At ages 1–20 it is −0.67 % (t −0.50, 41 cases). At ages 21–60 it is +5.58 % (t 3.31, 38 cases), with a total move of +6.51 %, about 22 times the 0.29 % cost of a trade, against a total move of +0.43 % for ages 1–20.
- **F3:** The grading is steady across age bands at the next-day horizon: the 1-day excess return is −0.44 % (ages 1–10, 105 cases), −0.07 % (11–20, 99), +0.48 % (21–30, 87), +0.84 % (31–40, 64) and +1.84 % (41–60, t 3.16, 50). At the 10-day horizon the age slope is t 2.42 (39 cases), with −3.6 % above drift at ages 1–20 against +12.5 % (t 3.43) at ages 21–60.
- **F4:** The age effect points the same way everywhere the data allows. The 1-day age slope is positive on every coin explored: BTC t 1.54 (168 cases), LTC t 1.84 (172), XRP t 2.38 (19), ZEC t 2.70 (47). It is positive in all 5 windows with in-regime bars (t 2.48 in w10, 2.87 in w17, 0.10 to 0.58 in w7, w13 and w14). It survives dropping the stretches cut at a window's start (5-day t 2.41, 70 cases).
- **F5:** The brief's own situation, the long lower shadow, shows no graded effect in this regime:

## Ideas
- `110-01.e1.c1_aged-falling-agitated-uncapped` (from F1, F2, F4): In a falling, agitated market, the more days in a row the coin has stayed falling and agitated, the larger its rise over the next 5 days, with the rise still growing through the stretch's first two months: its first weeks are followed by no rise above the usual, and each further week in the stretch by a larger one.
- `110-01.e1.c2_aged-stretch-next-day-rebound` (from F1, F3, F4): In a falling, agitated market, the more days in a row the coin has stayed falling and agitated, the larger its rise over the next day, with the next-day rise still growing through the stretch's first two months.

Explorations: `exploration/` (each round's function and its result). Ideas: `ideas/`.
