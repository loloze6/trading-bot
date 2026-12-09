---
line: 7.g patterns
backtest: 114-02.g1.g1_wide-week-in-calm-decline_1d
idea tested: 114-02.g1.g1_wide-week-in-calm-decline
step 5: confirmed
step 6: not profitable enough
mode: one call
explorations: 2
cost: 0.4631 USD
---
## Findings
- **F1:** The width effect that confirmed the idea depends on where the 10-day grid starts. In falling calm, the high-minus-low width tercile difference has a Welch t of -2.42 and -2.64 at grid offsets 0 and 2, but -0.67 at offset 8 and +1.95 at offset 4 (high +0.19 %, low -5.96 %). Averaged over offsets the t is -1.02 and the Spearman rho -0.078 (about 136 cases each). At 5 days the averages are t -0.18 and rho -0.001 (about 287 cases).
- **F2:** The idea's size is far below what the book needs. The unusual move per case is +0.29 %, against the bet, with t 0.33 over 412 days; its strength is 0.020 of a usual 16.47 % move. The total move is -0.67 % against a 0.30 % trade cost, and the book loses: Sharpe -0.18, Sharpe minus holding's -0.29, yearly return -20.1 % over 5.1 years.
- **F3:** Against the brief, young falling states do not fall more. At an age of 0 to 40 days, the drift-adjusted 10-day return is between -0.23 % and +2.50 % across five grid offsets (about 150 cases, 63 days, day-clustered t -0.13 to +1.21). States aged 40 to 80 days are weaker, at -3.3 % to -4.5 %, but their day-clustered t of -1.25 to -1.75 (about 76 cases, 30 days) cannot be told from 0.
- **F4:** The width-versus-return correlations in other regimes do not hold across grid offsets, so none counts as a finding:
- **F5:** Saturday is the one calendar pattern that stands out among the seven weekdays. The mean coin daily return across coins is +0.715 % on Saturdays (day-level t 3.22, 311 days), against -0.13 % to +0.51 % on other weekdays (t under 2). Saturday beats the other days in each of the six years 2016 to 2021.

## Ideas
- No ideas: The idea's width effect depends on the grid's phase (F1) and is far too small to pay (F2), and the brief's young-decline effect is absent (F3). The one robust pattern, the Saturday rise (F5), is a fixed calendar effect: I found no grading of it, and it sits next to the already-held late-week gain idea (045-01), so it supports no graded idea of its own.

Explorations: `exploration/` (each round's function and its result). Ideas: `ideas/`.
