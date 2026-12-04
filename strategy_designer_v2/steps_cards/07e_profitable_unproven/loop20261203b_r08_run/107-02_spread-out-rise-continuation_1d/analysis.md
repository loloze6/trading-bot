---
line: 7.e profitable but not proven
backtest: 107-02_spread-out-rise-continuation_1d
idea tested: 107-02_spread-out-rise-continuation
step 5: inconclusive
step 6: profitable enough
mode: one call
explorations: 2
cost: 0.5499 USD
---
## Findings
- **F1:** Steadiness adds nothing once the size of the rise is held equal. On the rising calm 10-day grid (41 cases, 26 days), the standardised steadiness has a t of -0.70 given the volatility-scaled 20-day rise, and the volatility-scaled rise has a t of 2.63 given steadiness; at 5 days the same pair reads -0.59 against 2.57.
- **F2:** The recent 5-day rise is by far the strongest predictor on the same grid. Its slope t on the next 10-day excess return is 5.02 (41 cases, 26 days), with the top tercile beating the bottom by 20.0 %. At 20 days the t is 4.49 (19 cases), and at 5 days it is 2.79 (83 cases).
- **F3:** The tested idea's own measure, the raw steadiness (one minus the top-3 share of the rise), does not predict. Its 10-day slope t is 0.02 and its Spearman correlation with the excess return is -0.045. The forecast's t of 2.72 must therefore come from its standardisation against recent values and from co-moving with the rise.
- **F4:** The brief's literal footprint, the share of up days, predicts over the last 10 days but less over 20. On the 10-day grid the 10-day share has a slope t of 2.66 with a top-minus-bottom tercile spread of 26.1 %, while the 20-day share has a t of 1.47.
- **F5:** Most of the book's gain comes from timing rather than the market's rise. Of the 2.29 summed daily position gains, 0.64 comes from the coins' normal drift and 1.65 from timing. 223 of the 237 bars in a position are in rising calm, and the other 14 (agitation unknown) add 0.50.
- **F6:** The gain is concentrated in two coins, one year and a few trades.
- **F7:** Per case, the idea's unusual move is +0.10 % (t 0.05) against a trade cost of 0.31 %. Only the drift (+1.42 %) and the timing found in F2 and F4 can pay for the trade.

## Ideas
- `107-02.e1_calm-rise-five-day-continuation` (from F2, F1, F5): In a rising, calm market, the larger a coin's rise over the last 5 days, the more it rises over the next 10 days.
- `107-02.e2_recent-up-close-share-continuation` (from F4, F3): In a rising, calm market, the larger the share of up closes over a coin's last 10 days, the more the coin rises over the next 10 days.

Explorations: `exploration/` (each round's function and its result). Ideas: `ideas/`.
