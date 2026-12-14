---
line: 7.g patterns
backtest: 076-01_choppy-agitated-high-close-fade_1d
idea tested: 076-01_choppy-agitated-high-close-fade
step 5: inconclusive
step 6: not profitable enough
mode: one call
explorations: 2
cost: 0.4208 USD
---
## Findings
- **F1:** In choppy agitated bars (600 coin-days, explore half), the next-day short excess gain against the coin's drift is positive only for the top fifth of close location: +102 bps with day-clustered t 1.84 for close location 0.68 to 1.00. The three middle fifths sit between -57 and -59 bps (t -0.7 to -0.9), so the effect is not graded across the upper half.
- **F2:** Inside the upper half, closes ranked by decile 6 and 7 (close location 0.35 to 0.68) are followed by strength of -96 and -20 bps. The book loses there (-48 and -31 bps per bar of position) and earns only on deciles 8 and 9 (+9 and +59 bps). The tested forecast therefore shorts a zone where the fade is absent.
- **F3:** Combining the close's height with the day's rise scaled by its 20-day swing gives a top quartile of +103 bps (t 1.71, 76 cases) against -91 bps (t -1.03) for the bottom quartile. This is no stronger than close location alone.
- **F4:** Upper-half closes with almost no upper wick earn +79 bps (t 1.21), against -20 and -42 bps for longer wicks. This cannot be told from noise.
- **F5:** The clearest patterns are on the long side, not the short side. After the lowest-fifth closes the next-day short excess is -115 bps (t -2.08), and after the largest swing-scaled falls it is -187 bps (t -2.36). These are low-close rebounds in choppy agitated markets that the regime map already holds four times (076-02.b1, 077-01, 077-01.b1, 077-03.d1).
- **F6:** None of the other measures single out a short-side subgroup with |t| above 2.0: the 3-, 5-, 10- and 20-day return, range width, relative volume, candle body, distance to the 20-day high or low, 20-day volatility, weekday and year. The one exception is a non-monotonic dip in one distance-to-high fifth (-144 bps, t -2.65, short-side loss). The top close-location decile is positive in 5 of 6 coins but negative in 2017 (-29 bps, 8 cases).

## Ideas
- No ideas: Across about fifteen angles on 600 choppy agitated coin-days, no short-side pattern stands out from chance (best t about 1.8, on the extreme high close, which only restates the tested idea's inconclusive effect), and the one clear effect, the low-close rebound, is a long bet the map already holds.

Explorations: `exploration/` (each round's function and its result). Ideas: `ideas/`.
