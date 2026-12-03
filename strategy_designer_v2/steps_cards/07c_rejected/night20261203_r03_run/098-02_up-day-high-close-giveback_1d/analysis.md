---
line: 7.c no effect
backtest: 098-02_up-day-high-close-giveback_1d
idea tested: 098-02_up-day-high-close-giveback
step 5: no effect
step 6: not profitable enough
mode: one call
explorations: 2
cost: 0.4352 USD
---
## Findings
- **F1:** The data contains the tested gradient, but in the explore half the test did not measure it. On rising-calm up days on the 2-day grid, the drift-adjusted 2-day return falls as the close moves toward the high: slope -0.057, t -3.01, 251 cases. Taking the cases of one day together, t is -2.48 over 170 days. By third of close location the return is +1.32 % for low closes (t 1.89), -0.21 % for middle closes and -0.91 % for high closes (t -1.76). The full-period verdict read t -0.67 on 733 cases, its size +0.10 % unusual move (t 0.40).
- **F2:** Most of the gradient comes from the low end, as the brief warned. Up days closing low rebound +1.32 %, while within the upper half of close location the slope is only t -1.01 (125 cases). The plan standardises the close location over 60 bars, negates it and caps it at 0, so it keeps only closes above the coin's usual location. Its regression therefore sat mostly on the faint high end and dropped the low-close rebounds that carry the slope.
- **F3:** The gradient is not limited to up days.
- **F4:** The effect is short-lived, as the brief says. Over 1 day the slope t is -0.99. Over 3 days it is -2.68 on all days (304 cases) and -2.45 on up days (171 cases). Over 5 days it is +0.48 on all days. Sized by the rise against the recent daily swing, the gradient is weaker: t -2.07 at 2 days on all days, and t -1.29 for the close-location-times-rise "stretch" on up days.
- **F5:** The up-day gradient holds across coins and windows. With one coin left out, the slope t runs from -1.66 (without ETH) to -3.42 (without ADA). The correlation is negative in 75 % of the windows with cases (6 of 8), and every window's high-close third has a negative drift-adjusted return (-0.16 % to -12.0 %).
- **F6:** The high end is small against the cost. High-close up days lose 0.45 % raw over 2 days, against a 0.30 % trade cost. The full-period top third of the verdict's cases averaged only -0.12 %, and the book lost (Sharpe -1.42, -21.6 bps a day in a position).

## Ideas
- `098-02.c1_calm-uptrend-high-close-fade` (from F1, F2, F3, F5): In a rising, calm market, the nearer a day closes to its high within its range, the lower the coin's return over the next two days, whether the day rose or fell.
- `098-02.c2_high-close-give-back-three-days` (from F1, F4, F5): In a rising, calm market, the nearer an up day closes to its high within its range, the larger the fall over the next three days.

Explorations: `exploration/` (each round's function and its result). Ideas: `ideas/`.
