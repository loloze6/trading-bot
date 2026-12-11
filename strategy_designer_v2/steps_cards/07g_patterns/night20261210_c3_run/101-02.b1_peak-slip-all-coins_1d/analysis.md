---
line: 7.g patterns
backtest: 101-02.b1_peak-slip-all-coins_1d
idea tested: 101-02.b1_peak-slip-all-coins
step 5: no effect
step 6: not profitable enough
mode: one call
explorations: 2
cost: 0.4289 USD
---
## Findings
- **F1:** In rising calm grid bars, the raw slip below the 20-day closing high, measured in 30-day usual daily moves and without the plan's standardising or squaring, predicts the next move in the idea's direction at every horizon. The slope of the excess return on the slip is +1.40 % per usual move over 5 days (t 2.39, 233 cases on 132 days), +2.66 % over 10 days (t 2.35, 115 cases on 64 days) and +5.52 % over 20 days (t 2.56, 56 cases on 31 days).
- **F2:** Over 10 days, the deepest third of slips (−6.65 to −2.09 usual moves) has a mean excess return of −5.41 % (t −2.30), and the third nearest the high (−0.86 to 0) has +7.18 % (t 1.96). Over 5 days the same split gives −2.43 % (t −2.39) against +3.93 % (t 2.12).
- **F3:** The 10-day slope keeps its sign in both halves of the explore windows. It is +3.66 % (t 0.90, 25 cases) in w1–w9 and +2.05 % (t 1.66, 90 cases) in w10–w18. In the same order, the deep tercile has −3.24 % and −5.59 %, and the near-high tercile +11.39 % and +5.31 %. Without BTC and ETH the slope is still positive (+2.63 %, t 1.26, 43 cases).
- **F4:** The move starts at the slip, not on day 5. In the 20-day cases, days 0–5 have a slope of +1.42 % (t 1.29) and days 5–20 a slope of +4.01 % (t 1.95). The plan's transformed forecast, measured on days 5–20, gave t 0.48, although it ranks almost the same as the raw slip (Spearman 0.943).
- **F5:** The book was short whatever the slip. Its mean allocation is −1.44 in the quintile at the high, where 92 % of forecasts are 0, against −0.93 in the deepest quintile, and −1.11 over all rising calm coin-days. Those coins rose 38.86 bps per coin-day there and the book lost 60.18 bps. So the loss comes from being short coins at their highs, which rise afterwards (F2), not from the slip signal.
- **F6:** Of the nine bar features tested at three horizons (27 readings), only the slip, and in one reading the rise from the 20-day low that moves with it, has a tercile t beyond 2. The one-day move, the 5- and 20-day returns, the volatility ratio, the day's range, the close's position in the day and volume all stay under |t| 2. The slip result therefore stands above a crowded search, though only modestly.

## Ideas
- `101-02.b1.g1_calm-uptrend-raw-slip-continuation` (from F1, F2, F3, F4, F5, F6): In a rising, calm market, the further a coin's close has slipped below its highest close of the past 20 days, measured in its 30-day usual daily moves, the larger its fall over the next 10 days, starting from the slip's own close.

Explorations: `exploration/` (each round's function and its result). Ideas: `ideas/`.
