---
line: 7.b inconclusive
backtest: 133-01.c1.c1.g1.b1.b1_laggards-follow-broad-market-moves_1d
idea tested: 133-01.c1.c1.g1.b1.b1_laggards-follow-broad-market-moves
step 5: inconclusive
step 6: not profitable enough
mode: one call
explorations: 2
cost: 0.6117 USD
---
## Findings
- **F1:** On the predicted side but short of the bar: step 5 measured a signed unusual 3-day move of +0.40 % with t 1.50 (2385 cases, 1250 days); on my own non-overlapping 3-day grid of lagging coins in the rising regime, the same move is +1.55 % with t 2.50 and +1.79 % over 5 days with t 2.33 (873 cases, 447 days), so the sign holds across horizons and the strength is too weak for the test.
- **F2:** The coin moves the market's way mainly because the market keeps moving, not because the coin catches up: the other coins' later 3-day move in the same direction is +1.40 % (t 2.47), the lagging coin's move beyond the market is only +0.29 % (t 0.71), and leading coins also gain +0.75 % (t 0.87) with a relative move of -0.17 % (t -0.31).
- **F3:** The effect is mixed across the size of the market's move and does not grow with it: by quartile of the move against its usual swing the lagger's move is +1.78 % (t 0.88), -0.18 % (t -0.20), +2.87 % (t 2.70) and +2.21 % (t 2.00), and step 5's slope on |forecast| is -0.0003, so it fails the plan's supporting check.
- **F4:** The effect sits in agitated and unsettled markets and is absent in calm ones: laggers gain +1.52 % (t 2.03, 388 cases) when agitated and +2.58 % (t 1.74) when unknown, against +0.29 % (t 0.55, 215 cases) when calm.
- **F5:** It is spread unevenly over coins and years: BTC shows -0.02 % (t -0.05, 301 cases) while BCH shows +3.11 % (t 2.61), ZEC +2.24 % (t 1.87) and TRX +3.56 % (t 1.75); 2021 gives +3.89 % (t 2.36) against negative years in 2016 (-0.42 %), 2018 (-0.94 %) and 2020 (-0.48 %).
- **F6:** The size is small against costs: the unusual move of +0.40 % per case is 1.2 times the 0.32 % cost of a trade and the total move of +0.44 % is 1.4 times it, a strength of 0.053 of the coin's usual 9.04 % 3-day move; this is consistent with the book's Sharpe of 0.18, which is 0.87 below holding's.

## Ideas
- `133-01.c1.c1.g1.b1.b1.b1_laggards-follow-more-coins` (from F1, F5, F6): In a rising market, when a coin's own 3-day move has fallen short of the run's coins' average 3-day move in that move's direction, the larger that average move is against its usual 3-day swing, the further the coin moves the market's way over the next 3 days: up after broad rises, down after broad falls.

Explorations: `exploration/` (each round's function and its result). Ideas: `ideas/`.
