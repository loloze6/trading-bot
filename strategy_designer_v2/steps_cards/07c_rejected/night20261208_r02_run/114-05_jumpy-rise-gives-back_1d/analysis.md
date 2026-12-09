---
line: 7.c no effect
backtest: 114-05_jumpy-rise-gives-back_1d
idea tested: 114-05_jumpy-rise-gives-back
step 5: no effect
step 6: not profitable enough
mode: one call
explorations: 2
cost: 0.4150 USD
---
## Findings
- **F1:** The test found no give-back after jumpy rises: the weighted mean unusual 14-day give-back was -1.07 % (t -0.72, 222 days). The unweighted split also points the other way. After a 28-day rise, the jumpiest third of rises ran +3.7 % above drift over 14 days (t 0.96, 110 cases) and the smoothest third only +0.7 % (t 0.23, 93 cases). Smooth rises did not continue more than jumpy ones.
- **F2:** Across all days, the outcome after a 28-day rise depends on the agitation regime. In agitated markets the coin ran +6.9 % above drift over 14 days (t 1.49, 52 days). In calm markets it fell -6.6 % below drift (t -1.80, 43 days). At 28 days the calm figure was -9.6 % (t -1.33) and the agitated +13.3 % (t 1.68).
- **F3:** Inside calm markets, the 14-day give-back after a rise is graded by how jumpy the rise was. The smoothest third gave back -3.3 % (t -0.63, 19 days), the middle third -7.4 % (t -1.46, 23 days) and the jumpiest third -8.9 % (t -1.99, 22 days). The Spearman correlation between share and move is only -0.07 over 122 cases.
- **F4:** The calm-market weakness is not specific to jumpy rises. In calm markets the 14-day unusual move is negative in every quintile of the 28-day return, from -3.9 % to -5.8 %. It is also stronger in windows w1–w9 (-13.7 %, t -2.31, 17 days) than in w10–w18 (-4.3 %, t -1.00, 26 days). Part of the give-back in calm markets is the regime itself.
- **F5:** On the falling side, jumpy falls keep falling rather than bouncing. After a 28-day fall, the jumpiest third ran -1.69 % below drift over the next 5 days (t -2.75, 288 cases), against -0.06 % for the smoothest third (t -0.07). In calm markets, the middle and jumpy thirds fell -3.1 % (t -2.90, 70 days) and -3.0 % (t -2.79, 66 days), against -1.6 % for the smooth third (t -0.81).
- **F6:** The edge is small next to its noise. The idea's unusual move was -1.19 % per case against a usual 14-day swing of 20.3 % (strength -0.045). A trade costs 0.30 %, so the follow-up ideas must find a larger move to pay.

## Ideas
- `114-05.c1_calm-jumpy-rise-gives-back` (from F2, F3, F4): In a calm market, the more of a coin's 28-day gain came from its few largest up days, the rest of the period adding little or giving back, the more of that gain it gives back over the next 14 days.
- `114-05.c2_calm-jumpy-fall-continues` (from F5, F1): In a calm market, the more of a coin's 28-day fall came from its few largest down days, the further the coin keeps falling over the next 5 days.

Explorations: `exploration/` (each round's function and its result). Ideas: `ideas/`.
