---
line: 7.c no effect
backtest: 133-01.c1_feeble-rebound-catches-up_1d
idea tested: 133-01.c1_feeble-rebound-catches-up
step 5: no effect
step 6: not profitable enough
mode: one call
explorations: 2
cost: 0.3867 USD
---
## Findings
- **F1:** The recovered share does not grade the next ten days. In rising agitated bars after a fall of at least 1.5 usual daily moves, the slope of the 10-day return on the share of the fall recovered two days later is +0.0027 (t 0.05, 26 cases). The test's own slope is -0.0051 (t -1.50, 44 cases), and its feeble-rebound cases have an excess return of -0.34 %.
- **F2:** In this regime the market rose strongly whatever the rebound. The coin's 10-day return on the non-overlapping grid of rising agitated bars averages +5.8 % (t 2.12, 119 cases). Every recovery bucket after a fall has a positive mean 10-day return: no rebound +10.0 %, low +14.5 % (t 2.15), mid +17.0 %, high +10.5 %. So a feeble rebound is neither a better buy nor a sell signal.
- **F3:** The depth of the fall grades the 10-day rise more than the rebound does, though the evidence is thin and mixed:
- **F4:** The grid sample does not confirm F3. On it, bars within three days of a fall of at least 1.5 usual moves are followed by -3.6 % over 10 days, against +8.4 % for the other bars (Welch t -2.11). That rests on only 6 cases against 83. The slope of the 10-day return on the worst daily move of the last three days is +0.083 (t 1.40, 89 cases).
- **F5:** The one short-horizon trace is the opposite of the brief's mechanism. A strong recovery, not a feeble one, is followed by a give-back over the next 2 days:
- **F6:** The tested book cannot pay. Its total move per case is -2.28 % and its unusual move -2.83 % (t -1.00, 30 days), against a trade cost of 0.31 %. The book's Sharpe is -0.14, and -0.78 below holding the coins.

## Ideas
- `133-01.c1.c1_deep-fall-dip-buy` (from F2, F3, F4): In a rising, agitated market, the larger a sharp one-day fall measured in the coin's usual daily moves, the more the coin rises over the next ten days, most of all in coins whose usual swings are largest.

Explorations: `exploration/` (each round's function and its result). Ideas: `ideas/`.
