---
line: 7.c no effect
backtest: 135-01_choppy-calm-swing-widening-falls_1d
idea tested: 135-01_choppy-calm-swing-widening-falls
step 5: no effect
step 6: not profitable enough
mode: one call
explorations: 2
cost: 0.3830 USD
---
## Findings
- **F1:** The tested effect is absent and, on all windows, reversed. Step 5's slope of the 10-day excess return on the forecast has t -2.63 over 299 choppy-calm grid cases. The 119 cases with forecast ≤ -2 end +2.22 % above the coin's drift, against the predicted fall. The unusual move per case is -0.04 % (t -0.03, 157 days), a strength of -0.006 of a usual 16.70 % move.
- **F2:** No horizon rescues it on the explore half (choppy calm, excess return regressed on the widening). The t is +0.21 at 3 days (n 298), -1.08 at 5 days (n 177), -0.53 at 10 days (n 89) and -0.31 at 20 days (n 45). So the slight lean in the idea's direction here is reversed by the windows not shown, and nowhere is it far from 0.
- **F3:** Choppy calm itself drifts down, whatever the swing does. At 10 days, cases with no widening end -2.71 % (n 53) and the strongest widenings (forecast below -6) end -3.48 % (n 23). At 20 days the figures are -5.53 % (n 28) against -6.45 % (n 10). The regime's overall excess is -2.23 % (t -1.68, n 89) at 10 days and -5.45 % (t -1.91, n 45) at 20 days. The fall the book needed comes from the regime, not from the widening, so the short book lost (Sharpe -0.63, -12.1 bps a day in a position).
- **F4:** Within choppy calm, what follows a widening depends on the coin's last 10 days. Widening after a 10-day fall is followed by -6.75 % excess over 10 days (n 12). Widening after a 10-day rise is followed by +1.54 % (n 19), and the difference has Welch t ≈ -1.65. The regression of the excess on widening × minus the sign of the past 10-day return has slope -0.0023, t -1.13 (n 81) at 10 days, and t -0.83 (n 37) at 20 days. Widening continues a slide and does not break a rising range down, but the evidence is weak.
- **F5:** The widening's lack of effect is not special to choppy calm. At 5 days the slopes are t -0.86 in falling agitated, +0.72 in falling calm, -1.74 in rising agitated and +1.40 in rising calm, against -0.20 in choppy calm. The case counts by coin and window are too thin to show where the theme's effect could live: 10 of the 39 widening cases at 10 days fall in w18, and LTC alone holds 10.

## Ideas
- `135-01.c1_widening-slide-keeps-falling` (from F4, F1, F2): In a choppy, calm market, the more a coin's day-to-day swing over the last 10 days has widened against its swing over the past 90 days while its 10-day return is falling, the larger its further fall over the next 10 days, graded by the widening times the depth of that 10-day fall.

Explorations: `exploration/` (each round's function and its result). Ideas: `ideas/`.
