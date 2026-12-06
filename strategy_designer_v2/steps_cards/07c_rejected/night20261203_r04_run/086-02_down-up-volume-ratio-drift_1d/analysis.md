---
line: 7.c no effect
backtest: 086-02_down-up-volume-ratio-drift_1d
idea tested: 086-02_down-up-volume-ratio-drift
step 5: no effect
step 6: not profitable enough
mode: one call
explorations: 2
cost: 0.3731 USD
---
## Findings
- **F1:** In falling calm markets the tested idea is absent at its own horizon and window. On the 5-day grid, 20-day log down/up volume skew against the 5-day excess return gives Spearman 0.09 (p 0.24, 165 cases). The down-heavy tercile is less weak (-0.88 %) than the up-heavy tercile (-2.00 %), Welch t +0.72. The sign stays the same at 1, 3, 10 and 20 days (Spearman +0.03 to +0.13; high-minus-low t +0.48 to +1.71). So the market leans slightly the other way from the theory, as the verdict's t of -1.11 in the idea's direction says.
- **F2:** The heaviest down-day volume is followed by the least weakness. By quartile of the 20-day skew (42 cases each), the 5-day excess return is -1.61 %, -1.73 %, -1.46 % and -0.30 %, and the raw 5-day return is -0.02 %, -0.24 %, -0.17 % and +1.26 %. The top quartile of down-day volume (mean skew +0.41) is where the coin rose, which fits sellers running out rather than sellers still at work.
- **F3:** The weakness sits on the up-heavy side. With up days heavier than down days, the falling calm coin's 5-day excess return is -1.67 % (93 cases), against -0.78 % with down days heavier (75 cases).
- **F4:** The up-heavy weakness is graded, though not firmly. Weighted by how much up-day volume exceeds down-day volume, the 5-day excess return is -1.76 % at 20 days (t -1.65, 60 days of cases) and -2.67 % at 40 days (t -2.06, 58 days). Over 10 days it is -3.80 % (t -1.77) and -5.14 % (t -1.71). The raw 5-day move at 40 days is -0.91 %, about 2.8 times the 0.32 % cost of a trade, and the raw 10-day move is -1.86 %.
- **F5:** The up-heavy weakness is not spread evenly, so it is fragile. By coin, it is carried by LTC (-4.21 %, 44 cases) and is flat for BTC (-0.04 %, 27). It is positive for XMR (+0.65 %, 13) and XRP (+3.25 %, 8). By window, it holds in w8 (-4.19 %), w9 (-4.44 %) and w12 (-3.54 %), and reverses in w13 (+4.90 %, 14 cases).
- **F6:** The tested book's shorts earned almost nothing beyond the regime itself. Falling calm grid cells have a raw 5-day mean of +0.04 % against the coins' normal 5-day drift of +1.2 % to +1.9 % (ADA -2.8 %). Every skew tercile therefore shows a negative excess return, and the verdict's total move per case is -0.35 %, only 1.1 times the trade cost. Outside the regime the skew has no link to the 5-day excess return (Spearman -0.01).

## Ideas
- `086-02.c1_heavy-up-day-volume-fails` (from F3, F4, F1): In a falling, calm market, the more a coin's average volume per up day exceeds its average volume per down day over the last 40 days, the further the coin falls over the next 5 days.
- `086-02.c2_up-volume-skew-ten-day-fall` (from F4, F3, F5): In a falling, calm market, the more a coin's average volume per up day exceeds its average volume per down day over the last 40 days, the further the coin falls over the next 10 days.

Explorations: `exploration/` (each round's function and its result). Ideas: `ideas/`.
