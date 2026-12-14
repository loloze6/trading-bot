---
line: 7.b inconclusive
backtest: 039-02.d3_choppy-market-high-close-giveback_1d
idea tested: 039-02.d3_choppy-market-high-close-giveback
step 5: inconclusive
step 6: not profitable enough
mode: one call
explorations: 2
cost: 0.3751 USD
---
## Findings
- **F1:** The idea's own result points the predicted way but falls short of the bar: the slope is +0.00024 with a day-clustered t of 1.71 over 1,043 distinct regime days. Its size is an unusual move of +0.38 % per case (t 2.09 over 801 days), which is 0.074 of the coin's usual daily move of 5.20 %. The explore half holds only 417 distinct choppy-agitated days, on 7 coins.
- **F2:** The effect sits at the two ends of the range, not along it. In choppy agitated bars, the next-day excess return is -1.01 % (t -2.23, n 121) after the top fifth of closes and +1.16 % (t 2.26, n 118) after the bottom fifth. The middle three fifths are flat at +0.55 % to +0.61 % (all t under 1). A linear slope over all forecasts therefore dilutes the effect.
- **F3:** The short side is drowned by the market's own moves when split by coin or year. After upper-half closes the next-day excess is:
- **F4:** Inside the upper half, the grading appears on wide-range days. There the slope of the next-day excess on the close location is -0.049 (t -2.63, n 156), against -0.022 (t -1.67, n 328) over the whole upper half. High closes on wide up days are followed by -0.79 % (t -1.50, n 131), against +0.03 % on narrow up days (n 132).
- **F5:** The plan's one-day horizon is where the effect shows. Over non-overlapping 2-day and 3-day stretches, the top fifth of closes is followed by -0.87 % (t -1.02, n 63) and +0.18 % (t 0.13, n 46).
- **F6:** High closes give back in other regimes too, so the effect is not specific to agitation. The top fifth of closes is followed by:
- **F7:** Each case moves only 1.2 times what a trade costs: a total move of +0.38 % against a cost of 0.31 %. Even if the effect is confirmed, the book earns little per trade, which is consistent with its Sharpe of -0.06.

## Ideas
- `039-02.d3.b1_choppy-high-close-giveback-more-coins` (from F1, F2, F3): In a choppy, agitated market, the higher a coin closes within its day's high-low range, the larger its fall over the next day.

Explorations: `exploration/` (each round's function and its result). Ideas: `ideas/`.
