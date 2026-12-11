---
line: 7.c no effect
backtest: 099-01.b1.b1_high-close-fade-all-coins_1d
idea tested: 099-01.b1.b1_high-close-fade-all-coins
step 5: no effect
step 6: not profitable enough
mode: one call
explorations: 2
cost: 0.4218 USD
---
## Findings
- **F1:** In rising calm bars, the raw close location (0 at the day's low, 1 at its high) does predict the 2-day excess return in the idea's direction: slope -0.0285 with day-clustered t -2.10 (721 cases on a 2-day grid, 395 days), Spearman -0.119 (p 0.001), and a negative Spearman in 8 of the 9 windows with at least 15 cases (share 0.89).
- **F2:** The test measured a transformed signal rather than the close location itself. Standardised against its own last 60 values, the close location's 2-day slope weakens to t -1.72 (597 cases), and the plan then negates it and clips it at 0, so every close below its recent average gets a forecast of exactly 0. That leaves the step-5 slope at t +0.92 in the idea's direction while the raw location reads t -2.10.
- **F3:** The effect lives at 2 to 3 days only. The raw close location's day-clustered t is +0.33 at 1 day, -2.10 at 2 days, -1.69 at 3 days and -0.65 at 4 days. At 5 and 10 days the top-minus-bottom quintile difference is +5.56 % and +0.91 %, with Spearman +0.043 and -0.092, so there is no order.
- **F4:** The effect is a step in the upper part of the range, not an even grade. The 2-day excess returns by close-location quintile are +0.38 %, +0.77 %, +1.09 %, -1.78 % and -0.76 %. In other regimes the same quintiles span only -0.02 % to -0.20 % (+0.55 % in the second, -0.44 % in the fourth).
- **F5:** What the market did instead was keep drifting up, so a short gains almost nothing before costs. The raw 2-day return after rising calm bars averages +0.55 %. By close-location tercile it is +1.18 %, +0.84 % and +0.08 %, so the top tercile's short earns about -0.08 % against a 0.29 % trade cost. Step 5's size agrees: unusual move +0.33 % (t 1.38), total move -0.01 %.
- **F6:** A large up day relative to the coin's recent daily swings is followed by a 2-day shortfall whatever the close location: -1.82 %, -1.11 % and -0.91 % across the close-location terciles. On middle days, the top close-location tercile trails the others: +0.20 % against +0.84 % and +0.83 %. Even so, the one-day return alone is a weaker predictor than the close location (2-day t -1.03 for the swing-scaled return, -1.10 for the raw return).
- **F7:** The pattern is not concentrated in one coin. The 2-day excess return of the fourth or fifth close-location quintile is below that of the lowest quintile in 7 of 8 coins (BCH -3.78/-3.44 vs -0.32; ETH -2.86 vs +1.63; XRP -5.50 vs -0.87; TRX -3.14 vs +0.65), BTC being nearly flat (+1.12 vs +0.43/-0.24).

## Ideas
- `099-01.b1.b1.c1_raw-high-close-fades-briefly` (from F1, F2, F3, F4, F5, F7): In a rising, calm market, the nearer a coin's daily close sits to the top of that day's own high-low range, whatever its usual place in recent weeks, the weaker the coin does against its normal drift over the next two to three days, the shortfall concentrated in closes in the upper part of the range.

Explorations: `exploration/` (each round's function and its result). Ideas: `ideas/`.
