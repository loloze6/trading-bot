---
line: 7.g patterns
backtest: 134-01.g1.b1.b2_falling-calm-failed-rebound-slide_1d
idea tested: 134-01.g1.b1.b2_falling-calm-failed-rebound-slide
step 5: inconclusive
step 6: not profitable enough
mode: one call
explorations: 2
cost: 0.4241 USD
---
## Findings
- **F1:** In a calm market, a sharp one-day fall (at least 2 usual daily moves down) is followed by a 20-day unusual move of -9.98 % (t -2.92, 42 cases on 28 days); after the same fall in an agitated market the unusual move is +24.1 % (t 1.26, 15 cases on 11 days), so the decline belongs to calm markets.
- **F2:** Two days after a sharp fall in a calm market, the decline appears in every trend, not only in falling calm: choppy calm -11.9 % (t -2.70, 10 cases on 7 days), falling calm -11.8 % (t -2.29, 22 cases on 16 days), rising calm -23.0 % (t -1.89, 8 cases on 6 days).
- **F3:** In a calm market, the weaker the two-day recovery after the sharp fall, the weaker the next 20 days. The Spearman correlation between the 2-day return in usual daily moves and the 20-day unusual move is +0.274 (p 0.088, 40 cases). By recovery band: a further slide below -1 move gives -8.4 % (t -3.03), -1 to 0 gives -22.1 % (t -3.42), 0 to 1 gives -22.6 % (t -1.53), and above +1 gives -5.7 % (t -1.39).
- **F4:** The calm-market decline two days after a sharp fall holds coin by coin on the three coins with enough cases: LTC -14.9 % (t -2.86, 15 cases), XMR -13.9 % (t -2.18, 14 cases), XRP -9.9 % (t -1.97, 6 cases).
- **F5:** A two-day slide with no sharp fall before it carries a smaller decline in a calm market, -4.75 % (t -1.58, 95 cases on 63 days), against about -10 % to -12 % after a sharp fall. This matches the brief's control condition.
- **F6:** The size of the fall day itself does not grade the calm decline: falls of 2 to 2.5 moves give -11.6 % (t -2.79, 25 cases), 2.5 to 3 moves give -6.9 % (t -1.63, 11 cases), and beyond 3 moves give -8.8 % (t -0.72, 6 cases). The grading comes from the recovery that follows, not from the fall.
- **F7:** Other angles stood out from nothing after this many looks. These were the 20-day and 5-day momentum quintiles, weekday next-day returns, and the 10-day horizon (calm -4.6 %, t -1.88). The agitated two-day slide rebound (+15.4 %, t 2.19, 76 cases) is marginal, so I propose no idea from it.

## Ideas
- `134-01.g1.b1.b2.g1_calm-failed-rebound-any-trend` (from F1, F2, F3, F4, F5, F6): In a calm market, after a one-day fall that is sharp against the coin's usual daily move, the less the coin has recovered two days later (its close then against the fall day's close, in usual daily moves), the larger its fall over the next twenty days.

Explorations: `exploration/` (each round's function and its result). Ideas: `ideas/`.
