---
line: 7.b inconclusive
backtest: 134-02_large-down-day-next-rise_1d
idea tested: 134-02_large-down-day-next-rise
step 5: inconclusive
step 6: not profitable enough
mode: one call
explorations: 2
cost: 0.3597 USD
---
## Findings
- **F1:** The test's measure is diluted by shallow falls, not short of cases. 76 % of the bars with a positive forecast are falls of less than one usual move, and those earn a position-weighted excess of only +0.022 % (t 0.61, 1225 days). Falls of 1–1.5, 1.5–2.5 and over 2.5 usual moves earn +0.41 %, +0.62 % and +0.97 % (t 1.58, 1.35, 0.91), because the sizing still gives the shallow falls a mean position of 0.26.
- **F2:** The effect is graded and on the idea's side. The next-day excess return after a fall rises with its depth: -0.02 % (0 to -0.5 usual moves, n 2173), +0.12 % (-0.5 to -1, n 1286), +0.71 % (-1 to -1.5, t 2.88, n 585), +1.52 % (-1.5 to -2.5, n 422) and +1.90 % (beyond -2.5, t 2.27, n 88). The rank correlation of depth with the next-day excess is +0.08, and the plan's top-minus-bottom third check passed (+0.48 %, Welch t 3.73).
- **F3:** Over the explore windows, falls beyond one usual move are followed by a mean next-day excess of +1.12 % (t 2.12, cases of one day together, 1095 cases on 389 days). The whole positive-forecast book earns +0.147 % (t 1.76, 4539 cases), against the full test's +0.055 % (t 1.05). The sign is the same in both halves of the windows: w1–9 +0.08 % (t 0.72), w10–18 +0.18 % (t 1.61).
- **F4:** The effect lives in agitated markets.
- **F5:** Per case the size is +0.05 % unusual and +0.22 % total, against a trade cost of 0.28 %. The falls deeper than one usual move carry an unusual move of about +0.7 % to +1.9 %, which is several times the cost. Only the deepest cases can pay.

## Ideas
- `134-02.b1_agitated-deep-fall-next-day-rise` (from F2, F3, F4, F5): In an agitated market, the deeper the last day's fall against the coin's 20-day standard deviation of daily returns, the larger the coin's rise over the next day.
- `134-02.b2_deep-fall-rise-more-coins` (from F1, F2, F3): The deeper the last day's fall against the coin's 20-day standard deviation of daily returns, the larger the coin's rise over the next day.

Explorations: `exploration/` (each round's function and its result). Ideas: `ideas/`.
