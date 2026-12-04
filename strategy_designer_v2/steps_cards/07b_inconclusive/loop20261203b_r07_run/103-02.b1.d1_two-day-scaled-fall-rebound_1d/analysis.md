---
line: 7.b inconclusive
backtest: 103-02.b1.d1_two-day-scaled-fall-rebound_1d
idea tested: 103-02.b1.d1_two-day-scaled-fall-rebound
step 5: inconclusive
step 6: not profitable enough
mode: one call
explorations: 2
cost: 0.5392 USD
---
## Findings
- **F1:** The tested slope is on the predicted side but short of the bar: it is +0.00064 per forecast unit with a day-clustered t of 1.74, on 953 positive-forecast bars over 650 days; the top-quintile check passed at +0.86%, and the idea's size is an unusual move of +0.66% per case (t 1.83 over 280 days, 375 cases, strength 0.139).
- **F2:** In the explore half, the next-day rebound sits only in the deepest two-day scaled falls. On the non-overlapping grid, the deepest quintile of the regime's two-day scaled return earns +1.77% excess (t 2.64, 103 cases on 77 days), while the other four quintiles range from -0.73% to +0.16% (all |t| ≤ 0.81). Among positive forecasts, the two lowest quintiles lose (-1.07%, -1.10%) and the two highest gain (+1.48% with t 2.70, +2.80% with t 1.73). So the pooled linear slope is diluted by many shallow cases.
- **F3:** The plan's one-day horizon is where the effect shows. On falls only, non-overlapping, the slope of next-day excess on fall depth is +1.91% per unit of scaled fall (t 2.23, 240 cases). At 2 days it is t 0.89 (125 cases), at 3 days t -0.53 (77 cases) and at 5 days t 0.72 (49 cases).
- **F4:** The rebound belongs to the choppy agitated regime. Outside it, the deepest decile of two-day scaled falls earns only +0.23% next day (t 0.49, 376 cases). Inside it, the two deepest deciles earn +1.92% (t 1.63) and +1.66% (t 2.46).
- **F5:** The data is the limit, not the direction.
- **F6:** The move is large enough to trade. The total move per case of +0.84% is 2.8 times the 0.30% cost of a trade, and the unusual move of +0.66% is 2.2 times it.

## Ideas
- `103-02.b1.d1.b1_two-day-scaled-fall-more-coins` (from F1, F3, F5, F6): In a choppy, agitated market, the larger a coin's fall over the last two days, measured against its own usual daily swing over the past 90 days, the larger its rise over the next day.

Explorations: `exploration/` (each round's function and its result). Ideas: `ideas/`.
