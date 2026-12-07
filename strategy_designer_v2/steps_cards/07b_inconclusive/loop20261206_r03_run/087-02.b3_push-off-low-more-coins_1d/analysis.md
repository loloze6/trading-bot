---
line: 7.b inconclusive
backtest: 087-02.b3_push-off-low-more-coins_1d
idea tested: 087-02.b3_push-off-low-more-coins
step 5: inconclusive
step 6: not profitable enough
mode: one call
explorations: 2
cost: 0.3907 USD
---
## Findings
- **F1:** Step 5's result is on the side the idea predicts but well short of the bar: the mean excess 3-day return is +0.89 % with t 1.01 over 132 days (209 cases), the slope on the forecast is -0.47, and the size is +0.46 % unusual move per case (t 0.69, strength 0.060); the plan already used all 19 coins and all four folds, so no more data is available.
- **F2:** The grading holds only for moderate pushes. On the 3-day grid in rising agitated bars, the excess 3-day return climbs from -0.56 % (push 0 to 1 usual moves, t -0.72) to +1.38 % (1 to 2, t 1.33) to +3.12 % (2 to 3, t 1.79). It then falls back to +0.57 % (3 to 4, 14 cases) and -3.12 % (above 4, 11 cases, t -0.88).
- **F3:** Because the largest pushes give back, the slope of excess return on the push is flat over all rising agitated grid bars (t -0.85, correlation -0.04). The same slope on pushes between 0 and 3 usual moves is positive with t 2.39, so the test's gate and forecast put the largest weight on the cases that undo the effect.
- **F4:** Across horizons, the moderate 1-to-3 push buckets are positive at every horizon read (t between 0.71 and 2.23 over 1, 2, 3 and 5 days), and pushes above 3 are near zero or negative from 2 days on (t 0.47, -0.50, -0.08). The plan's 3-day horizon is not the problem; the extreme cases are.
- **F5:** The effect is mixed by coin. Pushes of at least 2 usual moves give +2.80 % over 3 days on BTC (t 2.37, 32 cases), while ETH gives -3.27 % (t -1.58, 14 cases) and ATOM -3.61 % (t -1.07, 9 cases). Holding all rising agitated bars at every horizon is flat (t 0.34 to 0.73), so the regime alone carries no edge.

## Ideas
- `087-02.b3.b1_moderate-push-off-low-continues` (from F1, F2, F3, F4): In a rising, agitated market, a coin whose close stands above its lowest close of the last 3 days by no more than its usual 3-day move, measured in units of its 30-day daily swing, keeps rising over the next 3 days, and the farther above that low it stands within that range, the larger the further rise.
- `087-02.b3.b2_btc-push-off-low-continues` (from F5, F1): In a rising, agitated market, BTC's close standing far above its lowest close of the last 3 days, measured in units of its 30-day daily swing, is followed by a further rise over the next 3 days, larger the farther above that low it stands.

Explorations: `exploration/` (each round's function and its result). Ideas: `ideas/`.
