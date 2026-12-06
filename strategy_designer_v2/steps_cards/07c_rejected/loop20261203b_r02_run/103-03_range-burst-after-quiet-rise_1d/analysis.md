---
line: 7.c no effect
backtest: 103-03_range-burst-after-quiet-rise_1d
idea tested: 103-03_range-burst-after-quiet-rise
step 5: no effect
step 6: not profitable enough
mode: one call
explorations: 3
cost: 0.6025 USD
---
## Findings
- **F1:** Inside choppy calm, the next days' weakness comes from narrow days rather than from any rise after wide ones. On the first 5-day grid, the narrowest fifth of days by range against the prior 5-day average was followed by an excess return of -4.28 % over 5 days (t -2.31, 21 cases) and -10.15 % over 10 days (t -3.40, 11 cases). The widest fifth was followed by +2.01 % (t 1.91) over 5 days and -2.09 % (t -0.70) over 10 days.
- **F2:** The raw range ratio does rank the next 5 days. The day-clustered slope of the 5-day excess return on the log of the ratio is +3.83 % per unit (t 2.28, 104 cases, 70 days), and its Spearman rho is 0.376 (p 0.0003, 88 cases). The plan's forecast, which is floored at 0 so every narrower-than-usual day gets the same zero, gives only t 1.40 on the same grid, and the verdict's main measure gave t 0.97.
- **F3:** The ranking comes from the narrow half, not the wide half. At 2 days, the slope on log ratio is +4.53 % with t 2.54 (148 cases) on below-usual days, against -0.50 % with t -0.30 (115 cases) on above-usual days. At 1 day it is +1.31 % (t 1.59) below usual against -0.63 % (t -0.56) above usual.
- **F4:** Pooling all five 5-day grid offsets, the excess return by quintile of the log ratio runs from -3.58 % (narrowest) through -1.63 %, -1.90 % and +0.81 % to -0.41 % (widest), with total moves of -2.20 % to +2.19 %. So wide days only match the coin's normal drift rather than beating it.
- **F5:** The slope depends on where the grid starts. Over 5 days its t falls from 2.28 at offset 0 to 1.89, 1.35, 0.62 and 0.25 at offsets 1 to 4; over 2 days it is t 2.95 at offset 0 and 0.49 at offset 1. Measured against the prior 20-day average range, the 5-day slope is t 2.79 at offset 0 and between 0.03 and 1.06 elsewhere.
- **F6:** The day's direction does not carry the effect in the brief's sense. Wide days that closed down were followed by +0.14 % over 5 days (t 0.12, 29 cases) and wide days that closed up by -2.42 % (t -0.91, 13 cases), while narrow days that closed down fell -4.47 % (t -2.58, 33 cases). The one-day return itself does not rank the next days (Spearman rho between -0.06 and +0.01 at every horizon).
- **F7:** The 5-day slope varies by coin and year, though most groups are positive:
- **F8:** The tested book's total move per case is +0.26 % over 5 days against a cost of 0.35 % per trade, so capturing wide days alone cannot pay. Any edge has to come from the spread between narrow and wide days (about 4 to 6 points over 5 days, F1 and F4), not from the wide days' own excess.

## Ideas
- `103-03.c1_range-ratio-full-gradient` (from F1, F2, F3, F4, F8): In a choppy, calm market, the wider a day's high-to-low range against the coin's average daily range of the previous 5 days, the larger the coin's return over the next 5 days, graded across the whole span from the narrowest days, which are followed by the weakest returns, to the widest.
- `103-03.c2_range-against-month-gradient` (from F1, F4, F5, F8): In a choppy, calm market, the wider a day's high-to-low range against the coin's average daily range of the previous 20 days, the larger the coin's return over the next 5 days, the narrowest days against the month being followed by the weakest returns.

Explorations: `exploration/` (each round's function and its result). Ideas: `ideas/`.
