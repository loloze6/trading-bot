---
line: 7.c no effect
backtest: 099-01_depth-below-recent-high-continues_1d
idea tested: 099-01_depth-below-recent-high-continues
step 5: no effect
step 6: not profitable enough
mode: one call
explorations: 2
cost: 0.4142 USD
---
## Findings
- **F1:** In choppy calm markets the coin falls whatever its depth below the 30-day high. On the 5-day grid the mean excess return over the coin's holding drift is -2.46 % (t -2.69, 97 cases, 4 coins visible). It is negative at every horizon: -0.47 % over 1 day (t -2.41, 487 cases), -1.14 % over 3 days (t -2.08), -4.87 % over 10 days (t -2.98, 48 cases) and -12.0 % over 20 days (t -3.39, 26 cases). The fall is in the regime, not in the depth.
- **F2:** Measured on the raw depth in percent rather than the standardised, capped forecast the plan regressed, depth does grade the 5-day move, without significance. By depth quintile the excess 5-day return is -4.5 %, -4.5 %, -1.3 %, -1.3 % and -0.7 % from deepest to shallowest (about 19 to 20 cases each). The deepest third minus the shallowest third is -4.28 % against -0.55 % (Welch t -1.62, 97 cases). The verdict's slope on the forecast was flat (t -0.04, 494 cases).
- **F3:** The depth gradient widens over a longer horizon. Over 10 days the deepest third's excess is -8.22 % against -3.37 % for the shallowest (Welch t -1.36, 48 cases; Spearman 0.19). Over 3 days it is -2.40 % against +0.12 % (t -1.91, 164 cases). It fades over 20 days (t +0.13, 26 cases).
- **F4:** The grading points the same way on every coin visible here. The deepest third trails the shallowest third on BTC (-2.38 % vs +0.05 %), LTC (-3.44 % vs -1.40 %) and XMR (-3.77 % vs +0.05 %). Each coin's mean excess is between -2.10 % and -2.25 %, but no coin's difference reaches |t| 1.3.
- **F5:** The grading does not hold in every year. In 2016 it is inverted: the deepest third gained +1.43 % against -3.74 % for the shallowest (t +4.61, 10 cases). In 2019 it is also inverted (+0.18 % vs -1.61 %, 15 cases). It is strongest in 2020 (-9.61 % vs +2.04 %, t -1.70, 23 cases) and 2021 (-3.29 % vs +0.04 %, 41 cases).
- **F6:** The calm state carries the fall and the agitated state reverses it. In choppy agitated markets the 5-day excess is +1.26 % (77 cases) and depth does not grade it (deep -0.15 % vs shallow +0.92 %, t -0.35). In falling calm markets the excess is -1.94 % (t -2.61, 148 cases) with no depth grading (t +0.02).
- **F7:** The past 5-day fall grades the next 10 days in choppy calm. The third with the largest past 5-day fall has an excess of -9.27 % over the next 10 days, against -2.09 % for the smallest (Welch t -1.87, 45 cases; Spearman 0.29). Over the next 5 days the same comparison is weaker (-3.56 % vs -1.32 %, t -0.86, 94 cases).
- **F8:** The size cannot pay the plan's book. Per case the verdict's total move is -0.36 % against a trade cost of 0.34 %, and the unusual move is -0.03 % (t -0.04). The deep-quintile excess of about -4.5 % over 5 days (F2), and -8.2 % over 10 days for the deepest third (F3), are an order of magnitude above that cost.
- **F9:** These t's are not clustered by day, and my exploration saw only 4 of the 12 coins (BTC, LTC, XMR, ADA). The verdict's 494 cases on 12 coins are the reference. Every gradient above is under |t| 2.

## Ideas
- `099-01.c1_depth-below-high-10-days` (from F2, F3, F4, F8): In a choppy calm market, the further a coin's close sits below its highest close of the past 30 days, as a percentage, the larger its fall over the next 10 days.
- `099-01.c2_recent-slide-keeps-sliding` (from F1, F7, F6): In a choppy calm market, the larger a coin's fall over the past 5 days, as a percentage, the larger its further fall over the next 10 days.

Explorations: `exploration/` (each round's function and its result). Ideas: `ideas/`.
