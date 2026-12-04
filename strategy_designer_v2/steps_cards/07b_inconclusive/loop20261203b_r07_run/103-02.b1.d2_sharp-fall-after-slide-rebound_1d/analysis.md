---
line: 7.b inconclusive
backtest: 103-02.b1.d2_sharp-fall-after-slide-rebound_1d
idea tested: 103-02.b1.d2_sharp-fall-after-slide-rebound
step 5: inconclusive
step 6: not profitable enough
mode: one call
explorations: 1
cost: 0.2385 USD
---
## Findings
- **F1:** The test's result points the way the idea predicts but is too weak for this data to show: the forecast-weighted mean excess next-day return is +0.544 % with t 1.09 over 353 case days. The size is +0.44 % unusual move per case (t 0.96, 254 days, strength 0.103), and only 5 of the 12 named coins have explore-half bars in the record (ETH, LTC, XMR, XRP, ZEC).
- **F2:** The rebound is concentrated in the deepest scaled falls. On regime down days, the next-day excess return by scaled-fall quintile runs +2.78 % (t 1.83, mean z -2.01), +1.54 % (t 2.10), +0.37 %, -0.00 %, +0.16 % from the deepest to the shallowest. The correlation of scaled fall with next-day excess return is -0.33, and the top forecast third earns +3.54 % against +1.68 % for the bottom third.
- **F3:** The effect is mixed across coins and periods, which drowns the t.
- **F4:** The move keeps building past the plan's one-day horizon. For the explore-half cases, the excess return over 1, 2, 3 and 5 days is +1.77 % (t 1.56), +2.39 % (t 1.94), +2.98 % (t 1.90) and +4.92 % (t 2.41), with 87 to 91 case days.
- **F5:** The 10-day prior-fall gate adds little. Regime down days with a negative prior 10-day return earn +1.72 % next day (t 1.41, 109 cases) against +0.53 % (t 1.27, 195 cases) without it, and all regime down days together earn +0.96 % (t 1.83, 304 cases).
- **F6:** The move covers a trade's cost but thinly: the total move per case (+0.60 %) is 2.0 times the 0.30 % cost of a trade, and the unusual move is 1.5 times it. A test that only adds cases leaves the move per case as thin as it is now.

## Ideas
- `103-02.b1.d2.b1_sharp-fall-rebound-all-coins` (from F1, F2, F3): In a choppy, agitated market, on a day a coin falls after its 10-day return has already fallen, the larger that day's fall measured against the coin's own usual daily swing over the past 90 days, the larger its rise over the next day.

Explorations: `exploration/` (each round's function and its result). Ideas: `ideas/`.
