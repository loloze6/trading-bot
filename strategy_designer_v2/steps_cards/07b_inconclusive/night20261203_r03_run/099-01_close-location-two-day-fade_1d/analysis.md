---
line: 7.b inconclusive
backtest: 099-01_close-location-two-day-fade_1d
idea tested: 099-01_close-location-two-day-fade
step 5: inconclusive
step 6: not profitable enough
mode: one call
explorations: 2
cost: 0.3653 USD
---
## Findings
- **F1:** Over the explore windows the test's 2-day measure depends on where the non-overlapping grid starts, so the effect is too small to show. Starting at each window's first bar, upper third minus lower third is -2.46 % (Welch t -3.29, 458 cases). Starting one day later on the same bars it is +0.77 % (t +1.10, 457 cases). This is why step 5's pooled result, -0.40 % with t -1.20, lands between the two rules.
- **F2:** The 3-day horizon swings the same way across its three grid starts. The differences are -3.55 % (t -3.48), +2.95 % (t +2.78) and -3.62 % (t -3.78), on about 300 cases each, so no horizon gives a stable reading of this effect here.
- **F3:** Where the effect points the idea's way, it is not graded at the top of the range, which the idea claims. Mean 2-day excess returns by close position are:
- **F4:** The idea's size is nil against the cost of a trade. The unusual move is +0.02 % per case (t 0.08, 646 days, strength 0.020) and the total move is -0.26 %, against 0.30 % per trade. The book's timing gain on regime days is negative (-0.0037 %/day), with a Sharpe of -1.41.
- **F5:** The test ran on few coins and few regime days. Only BTC, ETH, XMR, ZEC and ADA ran, and the regime covers 13 % of their coin-days. ZEC alone carries a strong reading (-14.2 %, t -3.09, 28 cases), while BTC (-0.87 %, t -1.02, 182 cases) and ETH (-2.21 %, t -1.56, 157 cases) are on the idea's side but weak. More coins with full history are available: LTC and XRP in all four folds, and DOGE, LINK, TRX, AAVE, SOL and AVAX in folds A and D.

## Ideas
- `099-01.b1_high-close-fade-more-coins` (from F1, F5): In a rising, calm market, the nearer a coin's daily close sits to the top of that day's high-low range, on any day whether up or down, the larger the coin's fall over the next two days.

Explorations: `exploration/` (each round's function and its result). Ideas: `ideas/`.
