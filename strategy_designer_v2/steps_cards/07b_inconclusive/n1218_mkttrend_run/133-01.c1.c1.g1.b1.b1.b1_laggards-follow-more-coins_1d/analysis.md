---
line: 7.b inconclusive
backtest: 133-01.c1.c1.g1.b1.b1.b1_laggards-follow-more-coins_1d
idea tested: 133-01.c1.c1.g1.b1.b1.b1_laggards-follow-more-coins
step 5: inconclusive
step 6: not profitable enough
mode: one call
explorations: 2
cost: 0.4222 USD
---
## Findings
- **F1:** The test's result is on the side the idea predicts but short of the bar: the main mean is +0.675 % per case with t 1.86 (1937 cases, 843 days). The size is thin against the cost: an unusual move of +0.40 % (t 1.50) and a total move of +0.44 % per case, against a trade cost of 0.32 %. All 19 coins and all four folds were already used, so no more data is available to run the same idea on.
- **F2:** The effect lives in agitated markets and is absent in calm ones. On the explore half, lagging coins in a rising market moved the market's way over 3 days by +1.52 % beyond drift in an agitated market (t 2.06, 378 cases, 250 days), against +0.29 % in a calm market (t 0.55, 210 cases, 162 days). Leaders in a calm market showed -0.31 % (t -0.50).
- **F3:** The effect is graded by the size of the market's move against its usual swing, but only in its upper half. Lagging coins in the two highest quartiles of that ratio moved +2.26 % (t 2.40, 194 cases) and +2.85 % (t 2.66, 197 cases) over 3 days, against +2.00 % (t 0.86) and -0.65 % (t -0.74) in the two lowest.
- **F4:** The coin closes most of the gap by riding the market's continuation, not by outrunning it. For lagging coins the run's average moved +1.07 % the same way over the next 3 days (t 2.08), while the coin's move beyond the market was only +0.33 % (t 1.17). This is the same thin supporting margin step 5 found: +0.07 %.
- **F5:** The move builds over several days rather than on the next one. On the forecast's own grid the signed move beyond drift was +0.04 % at 1 day (t 0.12), +1.47 % at 3 days (t 2.18), +1.99 % at 5 days (t 2.38) and +3.06 % at 10 days (t 1.77, 768 cases).
- **F6:** The effect varies across periods and is not driven by one side.

## Ideas
- `133-01.c1.c1.g1.b1.b1.b1.b1_laggards-follow-in-agitation` (from F1, F2, F3, F6): In a rising, agitated market, when a coin's own 3-day move has fallen short of the run's coins' average 3-day move in that move's direction, the larger that average move is against its usual 3-day swing, the further the coin moves the market's way over the next 3 days: up after broad rises, down after broad falls.
- `133-01.c1.c1.g1.b1.b1.b1.b2_laggards-catch-up-slowly` (from F1, F3, F5): In a rising market, when a coin's own 3-day move has fallen short of the run's coins' average 3-day move in that move's direction, the larger that average move is against its usual 3-day swing, the further the coin moves the market's way over the next 5 days: up after broad rises, down after broad falls.

Explorations: `exploration/` (each round's function and its result). Ideas: `ideas/`.
