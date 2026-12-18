---
line: 7.d confirmed, not profitable
backtest: 133-06.b2.b1.b3_crash-day-laggard-next-day-bounce_1d
idea tested: 133-06.b2.b1.b3_crash-day-laggard-next-day-bounce
step 5: confirmed
step 6: not profitable enough
mode: one call
explorations: 2
cost: 0.6214 USD
---
## Findings
- **F1:** The book's gain comes almost entirely from the deepest market falls. Forecast ≥ 15 cases earn +2.44 % excess next day (t 2.74, 625 cases, 289 days) and +145 bps per position-day. Cases with 0 < forecast < 10 earn −0.26 % excess (t −1.0, 1339 cases, 574 days) and only 4 to 9 bps per position-day before a 0.34 % trade cost, so these trades pay fees for nothing.
- **F2:** The effect lives in agitated markets. On deep cases (forecast ≥ 10) the excess next-day move is +3.07 % in an agitated market (t 4.29, 198 cases, 135 days) against +0.14 % in a calm one (t 0.28, 218 cases, 164 days). Agitation alone is not the effect: without the signal, agitated bars earn −0.07 % (t −0.27, 1930 cases) and calm bars −0.37 % (t −2.37). This fits the idea's own theory, since liquidity providers are repaid for absorbing forced selling, and that selling is large only when the market swings widely.
- **F3:** Calm and rising-calm markets carry the losses that hurt Calmar and the gain against holding. Active cases in rising calm lose −1.04 % excess (t −1.46, 127 cases) and −5.7 bps per position-day. Fully calm cells earn at most +0.19 % (falling calm, t 0.63).
- **F4:** Removing calm bars repairs the two failed measures in a simulation at the recorded cost (0.34 % per unit traded).
- **F5:** On the deepest falls the bounce is not over in one day. Forecast ≥ 15 cases keep an excess of +2.31 % over 2 days (t 1.99) and +2.12 % over 3 days (t 2.38, 621 cases, 287 days). Milder cases (10 to 15) fade from +0.99 % at 1 day to +0.09 % at 3 days. A 3-day hold captures about the same move with one trade instead of up to three, so fees fall against the gain.
- **F6:** The recorded book is +15.6 % a year with a −21.1 % deepest fall. Its weak windows were window 2 (−0.13 summed, fall −21 %) and window 12 (−0.07, fall −16 %); in window 12 the deep (forecast ≥ 10) positions lost −0.30 in sum. The book also trails holding in windows 4 to 6 and 16, where the coins rose 140 to 220 bps a day and the book sat out 66 % of days.

## Ideas
- `133-06.b2.b1.b3.d1_agitated-crash-day-laggard-bounce` (from F2, F3, F4, F1): In an agitated market, a coin whose one-day return drops further below the average one-day return of the other coins in its market, on a day when those other coins themselves fell sharply, rises over the next day; the rise grows steeply with the size of the other coins' fall.
- `133-06.b2.b1.b3.d2_crash-laggard-three-day-bounce` (from F5, F1, F6): A coin whose one-day return drops further below the average one-day return of the other coins in its market, on a day when those other coins themselves fell sharply, rises over the next three days; the rise grows steeply with the size of the other coins' fall, and the deepest falls carry most of it.
- `133-06.b2.b1.b3.d3_agitated-crash-laggard-hold` (from F2, F4, F5): In an agitated market, a coin whose one-day return drops further below the average one-day return of the other coins in its market, on a day when those other coins themselves fell sharply, rises over the next three days; the rise grows steeply with the size of the other coins' fall.

Explorations: `exploration/` (each round's function and its result). Ideas: `ideas/`.
