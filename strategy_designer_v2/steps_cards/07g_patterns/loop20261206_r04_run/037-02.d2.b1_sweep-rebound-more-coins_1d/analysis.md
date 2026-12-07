---
line: 7.g patterns
backtest: 037-02.d2.b1_sweep-rebound-more-coins_1d
idea tested: 037-02.d2.b1_sweep-rebound-more-coins
step 5: inconclusive
step 6: profitable enough
mode: one call
explorations: 2
cost: 0.4101 USD
---
## Findings
- **F1:** In falling agitated bars of the explore windows, next-day excess return rises with the tested forecast. The two lowest positive-forecast quintiles give +0.73 % (t 1.10, 46 cases) and −0.21 % (t −0.26, 45). The two highest give +1.72 % (t 2.68, 45) and +1.84 % (t 2.57, 45). The idea's gradient is present, but only in its upper two fifths.
- **F2:** Over 3 days, on non-overlapping cases, the same forecast quintiles grade the move monotonically and far more steeply: −3.47 % (t −3.29, 15 cases), −1.74 % (t −1.35, 14), +0.73 % (t 0.32, 14), +1.30 % (t 0.82, 14), +6.53 % (t 2.00, 14). The top-minus-bottom spread is about 10 points. This is the only gradient in about 110 cuts that is both monotone and has a |t| above 3 at one end.
- **F3:** The 1-day move the idea captures is small against cost: +0.51 % total per case against a 0.29 % round trip. The 3-day move of the top forecast quintile in F2 (+6.5 %) is more than 20 times that cost.
- **F4:** Fall size alone carries much of the next-day rebound. The largest-fall quintile of all regime days (mean −4.75 %) is followed by +1.46 % (t 2.48, 104 cases). Among falls, big-and-wide days give +1.40 % (t 1.89, 76) and big-and-narrow days give +1.22 % (t 1.05, 19), so the brief's claim that narrow falls do not rebound is not supported.
- **F5:** No other angle stands out once the number of cuts is counted. Each of these is one extreme among many cuts:
- **F6:** All regime days together give +0.25 % next day (t 0.98, 522 cases, 249 days). Days the book held give +0.57 % (t 1.37, 193 cases) against +0.07 % on flat days (t 0.24, 329), so the book's edge sits on its selected days, not in the regime.

## Ideas
- `037-02.d2.b1.g1_sweep-rebound-three-days` (from F2, F3, F1): In a falling, agitated market, the larger a coin's one-day fall and the further that day's high-to-low range stretches beyond the closing loss, taken together, the larger the rise over the next three days.

Explorations: `exploration/` (each round's function and its result). Ideas: `ideas/`.
