---
line: 7.c no effect
backtest: 103-04_wide-day-low-close-rise_1d
idea tested: 103-04_wide-day-low-close-rise
step 5: no effect
step 6: not profitable enough
mode: one call
explorations: 2
cost: 0.3869 USD
---
## Findings
- **F1:** The tested situation shows no graded effect: among days closing in the lower half of their range in rising agitated markets, the rank correlation between the range multiple and the unusual move is about zero at every horizon (rho 0.09, 0.11, 0.02 and -0.02 at 2, 3, 4 and 5 days), and the widest quartile of low-close days lost 1.79 % against drift over 5 days (t -0.51, 16 cases), in line with step 5's -0.77 % (t -0.81, 258 cases, 173 days).
- **F2:** The market instead carried on after wide days that closed high. Over 3 days, wider-than-median days closing in the upper half rose 2.86 % above drift (t 1.97, 50 cases, 37 days; strength 0.30). Wide days closing up rose 2.79 % (t 1.86, 45 cases; strength 0.28). Wide days closing low rose only 0.17 % (t 0.06, 35 cases).
- **F3:** The grading by width that the brief claims shows only on up days. On days that closed up, the range multiple ranks with the unusual move at rho 0.24 (p 0.021) over 3 days and rho 0.22 over 5 days. Over 5 days, the widest quartile of up days rose 9.27 % above drift (t 2.31, 7 cases). On low-close days there is no grading (F1).
- **F4:** Low-close and down days rose modestly whatever their width, which is a mild rebound, not a width effect. Narrow low-close days gained 1.05 %, 1.48 % and 2.38 % over 2, 3 and 4 days (t up to 1.52). Narrow down days gained 2.57 % over 5 days (t 1.14), while wide down days lost 2.26 % (t -0.77, 30 cases).
- **F5:** The effect lives at 3 days, not at the plan's 5. Wide days beat narrow days by 1.75 % against 0.41 % over 3 days, against 1.28 % and 1.37 % over 5 days.
- **F6:** The up-side continuation is concentrated, so it may not hold in the check windows:

## Ideas
- `103-04.c1_wide-up-day-continues` (from F2, F3, F5, F6): In a rising, agitated market, on a day that closes up, the wider that day's high-to-low range is against the coin's average daily range over the past 20 days, the larger the coin's rise over the next 3 days.
- `103-04.c2_wide-high-close-day-continues` (from F1, F2, F5, F6): In a rising, agitated market, on a day that closes in the upper half of its high-to-low range, the wider that range is against the coin's average daily range over the past 20 days, the larger the coin's rise over the next 3 days.

Explorations: `exploration/` (each round's function and its result). Ideas: `ideas/`.
