---
line: 7.g patterns
backtest: 076-01.b1_high-close-fade-all-coins_1d
idea tested: 076-01.b1_high-close-fade-all-coins
step 5: inconclusive
step 6: not profitable enough
mode: one call
explorations: 2
cost: 0.4512 USD
---
## Findings
- **F1:** In choppy agitated bars (600 coin-days), the next-day fade sits only in the very top of the day's range: the top close-location quintile (mean location +0.85) is followed by a short-direction excess move of +102 bps (t 1.84, 120 cases, 99 days). Quintiles 2 to 4 (location -0.29 to +0.52) are followed by rises of about -57 to -59 bps (t -0.7 to -0.9). The response is convex, not linear.
- **F2:** The book's losses come from the moderately high closes that the tested forecast also shorts. Short positions in the lowest close-location tercile (mean location 0.25) lost 33.5 bps a day, and the middle tercile (0.59) lost 29.8 bps. The top tercile (0.87) gained 35.3 bps, even though it held the largest positions (-0.59 against -0.18).
- **F3:** The top-quintile fade is about 1.0 % per case, roughly 3 times the 0.31 % trade cost. The whole case set moves only +0.29 % in total, 0.9 times the cost. It is positive in every one of the 9 explore windows that hold such cases, and in 4 of the 5 coins with enough cases: ZEC +163 bps (t 1.72, 40 cases), LTC +120 bps, BTC +81 bps, ETH -12 bps.
- **F4:** In choppy agitated bars, a 5-day return scaled by the coin's 20-day volatility predicts a next-day fall. The top quintile (+1.49 sd) is followed by +102 bps short-direction excess (t 2.09, 111 cases), with Spearman rho 0.092 (p 0.03, 555 cases). Among high closes (location > 0), the top 5-day-rise tercile gives +93 bps (t 1.99, 101 cases, 90 days). These are one cut among about 60 tested, so this stands out only weakly.
- **F5:** The fade at the top quintile of close location is no clearer here than in other regimes. Choppy calm shows +83 bps (t 1.56, 169 cases), while falling agitated shows -28 bps and rising calm -39 bps. So the effect is a choppy one, not an agitated one.
- **F6:** Low closes in choppy agitated bars were followed by rises. The bottom close-location quintile gave -115 bps short-direction (t -2.07), and the bottom one-day-move quintile (-1.23 sd) gave -183 bps (t -2.31). Both point long, outside this research's short box. Over 3 days the top close-location decile shows nothing (+11 bps, t 0.08), so the fade lasts one day.

## Ideas
- `076-01.b1.g1_pinned-high-close-steep-fade` (from F1, F2, F3): In a choppy, agitated market, a coin that closes in the very top of its day's range falls over the next day. The fall grows steeply as the close nears the day's high, and is small for closes only somewhat above mid-range.
- `076-01.b1.g2_choppy-agitated-five-day-fade` (from F4, F6): In a choppy, agitated market, a coin that has risen over the last five days by more than its usual swing falls over the next day. The larger its five-day rise relative to its recent daily volatility, the larger the fall.

Explorations: `exploration/` (each round's function and its result). Ideas: `ideas/`.
