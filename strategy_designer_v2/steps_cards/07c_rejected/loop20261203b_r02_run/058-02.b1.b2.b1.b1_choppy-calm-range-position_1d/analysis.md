---
line: 7.c no effect
backtest: 058-02.b1.b2.b1.b1_choppy-calm-range-position_1d
idea tested: 058-02.b1.b2.b1.b1_choppy-calm-range-position
step 5: no effect
step 6: not profitable enough
mode: one call
explorations: 2
cost: 0.4060 USD
---
## Findings
- **F1:** In the explore half, choppy calm 5-day cases show almost no slope of the excess return on the 20-day range position (slope 0.025, t 1.36, 88 grid cases), and the bucket means are not graded. Bottom is +3.5 %, lower −5.8 %, middle −1.3 %, upper −1.4 % and top +2.0 %. This matches step 5's t of +0.27 over 537 cases, and its total move of +0.25 % per case against a 0.35 % trade cost.
- **F2:** Where the close sits in the 20-day range does not order the 5-day return in choppy calm. The forecast correlates 0.99 with the raw position. Its buckets give +1.1 %, −6.7 %, +1.0 %, −0.6 % and +0.9 % from most negative to most positive, so neither a momentum nor a reversion reading appears.
- **F3:** Closes at the top of the range are not followed by the fall the brief expects. The top bucket's mean excess over 5 days stays near zero on all five grid offsets (+2.0 %, −0.2 %, +1.5 %, +1.1 %, −0.7 %). The upper-but-not-top bucket is below zero on all five (−1.4 % to −6.8 %).
- **F4:** The bottom-edge rebound at 5 days depends on the grid offset, so it is not reliable. On offset 0 the bottom bucket gains +3.5 % (n 10, t 2.72; Welch t 3.12 against the rest). Pooled over all five offsets it is −0.04 % (59 cases, 38 days, day-clustered t −0.03), with means from −4.6 % to +6.2 %. By coin it is negative on BCH, ETH and XMR and positive on XRP and ZEC.
- **F5:** The rebound from the bottom shows best on a shorter range and horizon. In choppy calm, for closes in the lower half of their 10-day range, depth below the middle has a slope of +0.081 on the 3-day excess return (t 1.68, 74 cases). The bottom fifth gains +4.4 % against −1.3 % for the rest (Welch t 1.38). Agitated choppy markets show a similar but weaker slope (t 1.19, 73 cases).
- **F6:** The weak positive slope of return on range position is not specific to choppy calm. At 5 days it is about as large in rising agitated (t 1.75), falling calm (t 1.70) and rising calm (t 1.65) markets as in choppy calm (t 1.36). The brief's claim that calm choppy markets carry the effect is not supported.

## Ideas
- `058-02.b1.b2.b1.b1.c1_calm-chop-short-range-bottom-rebound` (from F5, F4, F3): In a choppy, calm market, the nearer a coin's close sits to the bottom of its 10-day high-low range, the larger its rise over the next 3 days.

Explorations: `exploration/` (each round's function and its result). Ideas: `ideas/`.
