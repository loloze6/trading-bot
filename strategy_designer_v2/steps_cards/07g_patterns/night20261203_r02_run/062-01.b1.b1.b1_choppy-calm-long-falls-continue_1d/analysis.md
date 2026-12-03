---
line: 7.g patterns
backtest: 062-01.b1.b1.b1_choppy-calm-long-falls-continue_1d
idea tested: 062-01.b1.b1.b1_choppy-calm-long-falls-continue
step 5: inconclusive
step 6: not profitable enough
mode: one call
explorations: 2
cost: 0.4146 USD
---
## Findings
- **F1:** In choppy calm bars, the lower a coin closes in its 40-day high-low range, the more it falls over the next 10 days. The rank correlation of the 40-day range position with the 10-day excess short return averages -0.29 over the 10 grid offsets, it is negative on all 10, and there are about 33 cases per grid. The lower half earns +9.2 % excess short and the upper half +0.4 %. At 5 days the pattern holds as well: -0.23, negative on all 5 offsets, +4.1 % against -0.2 %.
- **F2:** The depth below the 20-day high in units of the 30-day daily swing is just as consistent. Its rank correlation at 10 days averages -0.23, negative on all 10 offsets. Its deeper half earns +7.3 % excess short and its shallower half +0.1 %. The tested swing-scaled 20-day return is weaker: -0.17, negative on 9 of 10 offsets, +7.1 % against +0.3 %.
- **F3:** Within choppy calm, 20-day falls are followed by further falls and 20-day rises are not. After a fall the 10-day excess short return is +7.5 % (t 3.23, 19 cases); after a rise it is +1.0 % (t 0.37, 22 cases).
- **F4:** The fall measures and the range measures carry the same information. Fitted together on 41 cases, neither the swing-scaled 20-day return (t -0.26) nor the 20-day range position (t -0.77) adds anything beyond the other. Their separate, all-offset consistency in F1 and F2 is what stands out.
- **F5:** Cost does not stop this book. Its move per case is +1.84 % unusual (t 1.73, 115 days), 5.4 times the 0.34 % cost of a trade. What fails is the shape of its gain: Calmar 0.21 against a Sharpe of 0.50. The explore-half gain sits in 2020 to 2021 (summed daily returns 0.31 and 0.42), against 0 in 2016 and 2017.
- **F6:** The evidence is thin. There are only 48 choppy calm grid cases in the explore half, 18 of them in w18 and 10 in w13. Other angles (weekday, volume, close location, days since the regime began, the earlier trend) showed nothing graded beyond chance.

## Ideas
- `062-01.b1.b1.b1.g1_choppy-calm-range-low-slide` (from F1, F3, F4, F6): In a choppy, calm market, a coin whose close sits lower in its 40-day high-low range falls further over the next 10 days; the nearer its close to the bottom of that range, the larger the further fall.
- `062-01.b1.b1.b1.g2_choppy-calm-depth-below-high` (from F2, F3, F5): In a choppy, calm market, a coin whose close lies further below its 20-day high, measured in its 30-day daily swing, falls further over the next 10 days; the deeper the fall from the high in swing units, the larger the further fall.

Explorations: `exploration/` (each round's function and its result). Ideas: `ideas/`.
