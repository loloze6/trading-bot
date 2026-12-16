---
line: 7.g patterns
backtest: 122-01.c1.b1.b1_repeated-floor-break-slides_1d
idea tested: 122-01.c1.b1.b1_repeated-floor-break-slides
step 5: inconclusive
step 6: not profitable enough
mode: one call
explorations: 2
cost: 0.4283 USD
---
## Findings
- **F1:** In rising calm coin-bars, the one-day log return scaled by its 20-day volatility predicts the short's unusual move. The largest falls (lowest quintile) give +1.18 % over 5 days, against −6.03 % for the largest rises (Welch t 2.03, 171 independent cases). The OLS slope is −0.028 per unit (t −3.42). At 10 days the slope is −0.041 (t −2.67, 84 cases, quintiles +4.50 % against −8.43 %).
- **F2:** The F1 pattern holds window by window. The low half beats the high half in 7 of 8 windows at 5 days and in 7 of 7 at 10 days. At 10 days it also holds in 5 of 6 coins with both halves (BTC +4.4 %, XMR +6.7 %, XRP +29 %, ZEC +28 %, ADA +2.8 %, TRX −6.8 %).
- **F3:** Distance below the 20-day high, scaled by volatility, sorts the same way. Coins far under their high fall more and coins at their high rise: +2.72 % against −5.27 % over 5 days (t 2.58, Spearman p 0.004, slope t −3.12, 171 cases), and +11.1 % against −16.7 % over 20 days. This is the short leg of nearness-to-high in a calm rise, which the map already holds (034-01, 034-01.b1, 035-01.b1, 058-03.b1.d2.e1, 058-02.b1.b2.b1.b2.b1 on both sides), so it is not a discovery.
- **F4:** The tested floor break is thin in the explore half: only 11 break bars in rising calm, falling only in w11, w13 and w18. Their short unusual move is +6.2 % over 10 days and +15.2 % over 20 days, against −0.85 % on non-break grid bars. The depth of the break (Spearman 0.06) and distance from the high (−0.05) do not grade it, so the on-theme effect can be neither confirmed nor graded here.
- **F5:** Over all rising calm bars, the short's unusual move is negative: −0.32 %, −0.67 % and −2.01 % over 5, 10 and 20 days. A calm rise keeps outrunning the coins' average drift, so an ungraded short in this regime loses. This matches the book's Sharpe of −0.35 and its −6.70 bps a day in a position.
- **F6:** The other angles gave nothing that stands out once about 27 feature and horizon pairs are counted. These were the 5- and 20-day returns, range width, close location, the 20-to-90-day volatility ratio and weekday. The exception is volume at 20 days (Spearman −0.37, p 0.017, 41 cases), which does not repeat at 5 or 10 days.

## Ideas
- No ideas: every idea is a discovery

## Discoveries (off the brief's theme: each becomes a brief, `discoveries/`)
- `122-01.c1.b1.b1.g1_calm-rise-sharp-day-fade` (from F1, F2, F5): In a rising, calm market, the larger a coin's one-day fall measured against its usual daily swing over the past 20 days, the more the coin falls over the next 10 days.

Explorations: `exploration/` (each round's function and its result). Ideas: `ideas/`.
