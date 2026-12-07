---
line: 7.b inconclusive
backtest: 104-01.b1.b1.e2_range-scaled-three-day-rise-continues_1d
idea tested: 104-01.b1.b1.e2_range-scaled-three-day-rise-continues
step 5: inconclusive
step 6: not profitable enough
mode: one call
explorations: 2
cost: 0.3724 USD
---
## Findings
- **F1:** The test's result points the way the idea predicts but falls short of the bar. The day-clustered slope t is 1.23 on 1373 regime grid cases (707 with forecast > 0, 27 windows, 591 days). The unusual move is +0.55 % per case with t 1.15 over 444 days, a strength of 0.075, close to the ~0.05 of real ideas. The size is plausible; the problem is too little evidence.
- **F2:** The effect points the same way at every horizon but is not significant at any of them. On the explore half, the forecast's slope t is 1.42 at 1 day (1822 cases), 1.26 at 3 days (603), 1.54 at 5 days (358) and 1.86 at 10 days (175). A horizon change would not make the answer clear.
- **F3:** The effect sits in the strongest cases, so the grading is uneven. At 3 days, the mean excess return is -0.39 % for forecast = 0 (280 cases), +0.35 % for 0 < forecast ≤ 15 (248 cases, t 0.51) and +2.03 % for forecast > 15 (75 cases, 60 days, t 1.53). By the raw scaled-rise quintile it is +0.89 %, -0.53 %, -0.06 %, -0.02 % and +2.62 %.
- **F4:** The effect is mixed across coins and years, which keeps its t low on the few coins this test had. At 3 days the slope t is 2.68 on BTC (245 cases), 1.05 on BCH, 0.61 on ZEC, 0.49 on DOGE, -0.28 on ETH and -1.11 on ATOM (73). The yearly slopes are all positive (t 0.13 to 1.71) but none reaches 2.
- **F5:** The test used little of the data available. Only 6 of its 12 coins (ATOM, BCH, BTC, DOGE, ETH, ZEC) ran in the explore half; the others (LDO, FIL, CRV, GRT, BCH, ATOM) are not among the 19 coins with data. Rising agitated days are only 16 % of the coins' days. The 13 coins with data that the test did not use (LTC, XMR, XRP, ADA, LINK, TRX, UNI, AAVE, SOL, INJ, SUI, TAO, ONDO) would add regime cases where a positive t of 1.2 needs more of them.
- **F6:** The size is large enough to pay once confirmed. The total move of +0.96 % per case is 3.0 times the 0.33 % trade cost, and the unusual move is 1.7 times it. The book already has a Sharpe of 0.90 (0.47 above holding) and fails only on Calmar (0.67 against 0.75).

## Ideas
- `104-01.b1.b1.e2.b1_range-scaled-rise-all-coins` (from F1, F2, F4, F5, F6): In a rising, agitated market, the larger a coin's 3-day rise measured against its average daily high-to-low range over the past 20 days, the larger its rise over the next 3 days.

Explorations: `exploration/` (each round's function and its result). Ideas: `ideas/`.
