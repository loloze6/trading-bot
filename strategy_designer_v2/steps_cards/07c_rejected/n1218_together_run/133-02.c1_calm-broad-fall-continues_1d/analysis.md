---
line: 7.c no effect
backtest: 133-02.c1_calm-broad-fall-continues_1d
idea tested: 133-02.c1_calm-broad-fall-continues
step 5: no effect
step 6: not profitable enough
mode: one call
explorations: 2
cost: 0.4117 USD
---
## Findings
- **F1:** On the explore half (w1 to w18), coins that fell over 3 days in a calm market while more than half of the other coins fell had a long-signed unusual move of -2.55 % over 5 days (145 cases, 65 days, day-clustered t -2.01). Over 10 days it was -6.20 % (75 cases, 32 days, t -2.79). This is the idea's direction, while the full-data verdict reads +0.12 % short-signed (t 0.18, 813 cases); the effect is in the explore half and gone across all windows.
- **F2:** The continuation is graded and grows with horizon. In calm markets, 5-day unusual moves by share of other coins down were -3.25 % for share ≥ 0.9 (115 cases, 55 days, t -2.13) and +0.12 % for share < 0.9 (30 cases, t 0.08). They were +0.56 % for 0.5 to 0.75 and -0.75 % for 0.75 to 0.9. The 1-, 3-, 5- and 10-day means of the calm broad fall were -0.22 %, -1.24 %, -2.55 % and -6.20 %.
- **F3:** The effect sits in the falling trend. Calm broad falls with trend falling gave -3.58 % over 5 days (79 cases, 38 days, t -1.97) and -6.69 % over 10 days (39 cases, 20 days, t -2.14). With share ≥ 0.9 that reached -7.67 % over 10 days (34 cases, 17 days, t -2.18). Choppy gave -0.55 % over 5 days (41 cases, t -0.29).
- **F4:** The explore-half effect rests on early windows and few counted coins, which explains why the full verdict loses it.
- **F5:** The other side of the theory does not hold either. In calm markets, lone falls had +0.64 % over 5 days (44 cases, t 0.50) and +5.21 % over 10 days (21 cases, t 1.93). In calm falling markets, lone falls rebounded +13.4 % over 10 days (8 cases, t 4.8). That is a reversal where the brief expected continuation.
- **F6:** The idea's measured size covers a trade's cost only in its unusual part. The unusual move was +0.44 % per case (t 0.87, 416 days) against a trade cost of 0.33 %. The total move was -0.05 % per case, because the coins' own -0.49 % drift works against a short. The book's Sharpe was -0.22 and its yearly return -19.9 %.

## Ideas
- `133-02.c1.c1_falling-calm-broad-fall-continues` (from F1, F2, F3, F4): In a falling, calm market, when a coin has fallen over the last 3 days while most of the run's other coins fell with it, it keeps falling over the next 10 days. The further fall is larger the larger the share of other coins that fell alongside it.
- `133-02.c1.c2_falling-calm-lone-fall-rebounds` (from F5, F3): In a falling, calm market, when a coin has fallen over the last 3 days while most of the run's other coins rose or stayed split, it rebounds over the next 10 days. The rebound is larger the smaller the share of other coins that fell alongside it.

Explorations: `exploration/` (each round's function and its result). Ideas: `ideas/`.
