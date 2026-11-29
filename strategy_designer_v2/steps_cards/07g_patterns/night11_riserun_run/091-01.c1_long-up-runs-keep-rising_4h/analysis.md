---
line: 7.g patterns
backtest: 091-01.c1_long-up-runs-keep-rising_4h
idea tested: 091-01.c1_long-up-runs-keep-rising
step 5: mismatch
step 6: not profitable enough
mode: one call
explorations: 2
cost: 0.4150 USD
---
## Findings
- **F1:** In a falling market, a down bar that ends a short up run is followed by a fall over the next 18 bars (three days). After a 1-bar run, the unusual move is -1.89 % (283 cases, 155 days, t -2.56, strength -0.18). After a 2-bar run, it is -1.55 % (206 cases, 127 days, t -2.13). After runs of 4 bars or more, it is +1.79 %. Longer minus shorter runs has a Welch t of 3.39, so the grading is the reverse of the brief's: shorter runs fade more.
- **F2:** The fade after short (1–2 bar) runs in a falling market lives in calm markets. In calm markets it is -2.22 % (384 cases, 188 days, t -3.75). In agitated markets it is -0.05 % (105 cases, 51 days, t -0.03).
- **F3:** Part of the fade is the falling market's own continuation. All falling-market grid bars have an unusual move of -0.76 % (716 cases, t -1.30), against -1.75 % after short runs. Short-run ends minus the grid has a Welch t of -1.90. In calm markets, the grid bars move -1.06 % (554 cases, t -1.67).
- **F4:** The short-run fade is negative on all 8 coins, from TRX at -0.92 % to DOGE at -5.25 % (t -3.32). By year it is significant in 2018, 2019 and 2021 (-2.68 %, -2.70 %, -2.33 %; t -2.06, -3.10, -2.62). It is positive in 2017 (+2.22 %, 19 cases) and 2020 (+1.28 %, 64 cases, t 0.80).
- **F5:** Within short runs, the fade is not graded by the size of the move:
- **F6:** The tested book never held a position. The forecast was non-zero on 0 % of bars, because the long forecast was capped at 0 by the short-only rule. So the backtest says nothing about the idea, and its Sharpe of 0 carries no information.

## Ideas
- `091-01.c1.g1_brief-relief-run-fades` (from F1, F2, F3, F4): In a falling, calm market, the shorter the unbroken run of rising 4-hour bars that has just ended (measured in hours), the larger the coin's fall over the next three days.

Explorations: `exploration/` (each round's function and its result). Ideas: `ideas/`.
