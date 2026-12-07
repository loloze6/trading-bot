---
line: 7.b inconclusive
backtest: 087-02.b2.e1_scaled-push-next-day-continuation_1d
idea tested: 087-02.b2.e1_scaled-push-next-day-continuation
step 5: inconclusive
step 6: not profitable enough
mode: one call
explorations: 1
cost: 0.3844 USD
---
## Findings
- **F1:** The tested result is on the side the idea predicts but just short of the bar. The forecast-weighted mean next-day excess return is +0.41 % with a day-clustered t of 1.90 over 2132 cases on 1055 days, and the slope is positive (+0.000246). In the explore half alone it is +0.38 % (t 1.30, 1005 cases, 625 days). Only 6 of the 19 coins with data ran in the record (ATOM, BCH, BTC, DOGE, ETH, ZEC).
- **F2:** In the regime, the push carries information. Bars with a positive forecast are followed by a mean next-day excess of +0.41 % (762 cases), against -0.26 % after a flat or falling 3-day stretch (593 cases). Over 3 days the gap is +1.08 % against -0.63 %.
- **F3:** The grading shows on the raw push but is noisy on the forecast.
- **F4:** The effect is uneven across years and coins, which is why it is mixed.
- **F5:** The move grows with the horizon roughly in step with time, so the 1-day plan is not measuring the idea somewhere wrong. The forecast-weighted excess is +0.38 % at 1 day (t 1.30), +0.92 % at 2 days (t 1.82, 488 cases), +1.05 % at 3 days (t 1.17) and +1.91 % at 5 days (t 1.18).
- **F6:** The size is small against the cost. The unusual move is +0.24 % per case (strength 0.052, t 1.08 over 548 days) and the total move is +0.37 %, against a 0.33 % trade cost. That is 1.1 times the cost for the total move and 0.7 times for the unusual move. A clearer reading needs more cases, not a narrower subset.

## Ideas
- `087-02.b2.e1.b1_scaled-push-more-coins` (from F1, F2, F4, F6): In a rising, agitated market, a coin's 3-day return measured against its 30-day daily swing is followed by a rise over the next day, and the larger that scaled 3-day rise, the larger the next day's rise.

Explorations: `exploration/` (each round's function and its result). Ideas: `ideas/`.
