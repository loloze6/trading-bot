---
line: 7.e profitable but not proven
backtest: 110-03_steady-climb-peak-breakout_1d
idea tested: 110-03_steady-climb-peak-breakout
step 5: not observable
step 6: profitable enough
mode: one call
explorations: 2
cost: 0.6451 USD
---
## Findings
- **F1:** The book's gain comes from a few trades: 19 trades made +354 % in total (net, summed), the top 3 made +212 % and the top 5 +280 % (79 %), 89 % of the trades were positive, and XRP's 2 trades alone made +104 %.
- **F2:** The gain is concentrated in coins and in one period. On rising-calm days the book's summed daily returns were BTC 1.03, ETH 0.88 and XRP 0.79, with 0 for BCH, LTC and ZEC. Window w15 gave 1.00 of 2.70, and 2020 gave 1.41 of 2.70.
- **F3:** The market's own rise explains little of the book. Its mean daily return on regime days (744 days) is 0.240 %, of which 0.057 % is drift and 0.184 % is timing. Holding the same coins on those days earns 0.546 % a day, so rising calm alone is a strong market.
- **F4:** The test's narrow break (an old peak, with no 60-day high in the prior 20 bars) leaves too few cases, but any close above the prior 60 closes in rising calm carries the same effect:
- **F5:** Contrary to the brief, a new high right after another new high did at least as well as one after a longer gap, though these cases are few:
- **F6:** Among new 60-day closing highs in rising calm, the smaller the coin's 20-day rise into the high, the larger the 20-day unusual move that followed: lowest tercile of the 20-day return +28.9 % (t 1.70, 6 cases), middle +19.0 % (t 2.52), highest +7.8 % (t 0.53).
- **F7:** Most of the effect sits in a few coins: XRP +83.1 % (2 cases), ETH +20.9 % (t 1.96, 5 cases), ZEC +17.0 % (3 cases), BTC only +1.5 % (t 0.27, 8 cases).

## Ideas
- `110-03.e1_shallow-climb-new-high` (from F4, F6, F3): In a rising, calm market, when a coin closes above the highest close of its prior 60 days, it rises over the next 10 days, and the smaller its 20-day gain on the way to that close, the larger the rise.
- `110-03.e2_clustered-new-highs-continue` (from F4, F5, F3): In a rising, calm market, the more of its last 20 days a coin has closed at a new 60-day closing high, the larger its rise over the next 10 days.

Explorations: `exploration/` (each round's function and its result). Ideas: `ideas/`.
