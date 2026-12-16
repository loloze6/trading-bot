---
line: 7.g patterns
backtest: 098-02.g2.g1_clean-full-body-close-fade_1d
idea tested: 098-02.g2.g1_clean-full-body-close-fade
step 5: no effect
step 6: not profitable enough
mode: one call
explorations: 2
cost: 0.4100 USD
---
## Findings
- **F1:** In rising calm days, the day after a Monday close (weekday 0) returned -1.15 % beyond the coin's drift (149 cases, t -2.83). The sign held in both halves of the explored windows: w1-12 at -1.31 % (n 52, t -2.14) and w13-18 at -1.07 % (n 97, t -2.00). It is weak on BTC (-0.10 %, 64 cases) and carried by the altcoins, for example ADA -2.68 % on 11 cases and XMR -1.65 % on 25.
- **F2:** Over the next 3 days, the top fifth of rising calm days by one-day rise scaled to the 20-day swing fell 1.62 % beyond drift. That is short of a sure effect: t 1.95, 60 cases on 47 days. The fall was larger when the close was not near the high (3.32 %, 20 cases) than when it was (0.77 %, 40 cases), the opposite of the tested idea's clean-close condition. Over 5 days the same days rose instead (-4.50 %, t -1.50, 37 cases).
- **F3:** Among rising-day cases, the size of the rise did not grade the fall at any horizon. The Spearman correlation between the scaled rise and the next fall was -0.017 at 1 day (p 0.71), 0.123 at 2 days (p 0.054), 0.087 at 3 days (p 0.26) and -0.061 at 5 days (p 0.56).
- **F4:** Of the 11 bar features screened in rising calm over 3 days, none graded a fall: body, close location, upper shadow, 3- and 10-day scaled returns, distance to the 20-day high, range, volume and distance to the 20-day mean. The one with a 3-day correlation below the 0.05 level pointed to continuation, not a give-back: the 20-day scaled return had rho +0.125 (p 0.038, 278 cases, top-minus-bottom fifth t 2.11).
- **F5:** The tested idea's own signal is too small and unsure to trade. Its size is +0.51 % unusual move per case (t 0.60, 43 cases on 40 days), its total move is +0.09 % against a 0.30 % trade cost, and its book's Sharpe is -0.58.

## Ideas
- No ideas: I looked at about 40 angles: 11 features at two horizons, the one-day rise at four horizons, weekdays, and splits by window, coin, year and close location. At that many tests, none of the patterns stands out from chance. The Monday fall (F1, t -2.83) is the strongest, but it is below a multiple-testing bar near |t| 3.2 and absent on BTC. It is also a fixed weekday condition that cannot be graded. The strong-rise give-back (F2, F3) is not graded and has t under 2.

Explorations: `exploration/` (each round's function and its result). Ideas: `ideas/`.
