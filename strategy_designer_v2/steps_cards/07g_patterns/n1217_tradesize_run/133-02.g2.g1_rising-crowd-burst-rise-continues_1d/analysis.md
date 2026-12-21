---
line: 7.g patterns
backtest: 133-02.g2.g1_rising-crowd-burst-rise-continues_1d
idea tested: 133-02.g2.g1_rising-crowd-burst-rise-continues
step 5: confirmed
step 6: profitable enough
mode: one call
explorations: 2
cost: 0.4846 USD
---
## Findings
- **F1:** The record shown to this step held no data: `data["bars"]` had 0 coins with any window (round 2: "coins with bars 0", no bar columns, no trade-count column), and round 1 failed on the first coin because the list of coins was empty. No pattern about the forecast, the positions, the trades, the regimes or the bars could be measured.
- **F2:** The only numbers available come from earlier steps, not from this step's exploration. Step 5 measured an unusual move of +6.40 % per case over 10 days (t 2.49, 232 days, 291 cases; strength 0.281). That move is 18.9 times the 0.34 % cost of a trade, so cost is not what limits this book. These numbers do not show any pattern the idea leaves unexplained.

## Ideas
- No ideas: The backtest record passed to this step was empty (0 coins, 0 windows, no columns), so no pattern could be measured on any angle. No idea can rest on a finding. The exploration should be rerun once the record's bars, days and trades are loaded.

Explorations: `exploration/` (each round's function and its result). Ideas: `ideas/`.
