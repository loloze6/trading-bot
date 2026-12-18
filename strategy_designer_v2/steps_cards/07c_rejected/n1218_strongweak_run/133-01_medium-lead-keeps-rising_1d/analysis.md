---
line: 7.c no effect
backtest: 133-01_medium-lead-keeps-rising_1d
idea tested: 133-01_medium-lead-keeps-rising
step 5: no effect
step 6: not profitable enough
mode: one call
explorations: 2
cost: 0.4182 USD
---
## Findings
- **F1:** The tested lead does not carry on. On the 14-day lead and the 14-day horizon, the sign of the lead times the coin's excess return averages +0.60 % (t 0.36, 511 non-overlapping cases). Its sign flips across the other lead lengths and horizons tested (3, 7, 14 and 28 days, each against 3, 7, 14 and 28 days): -2.8 % to +0.6 %, with no t above 1.2 in the idea's direction.
- **F2:** Across the 14-day lead quintiles, the next 14 days are U-shaped, not rising. The furthest laggards (lead -19.7 %) beat their drift by +5.35 % (t 0.85, 103 cases). The middle quintile does worst at -4.84 %. The top leaders (lead +22.3 %) gain only +0.96 % (t 0.19, 102 cases). So the market rewarded the extremes on both sides, and the laggards more.
- **F3:** The clearest pattern is a 7-day fade, measured on the coin's return against the other coins' average over the next 7 days. The sign of the 7-day lead times that relative return averages -0.83 % (t -2.06, 1168 cases). The furthest 7-day laggards then outrun the others by +2.12 % (t 1.83, 234 cases, 144 dates). The furthest 7-day leaders trail them by -1.72 % (t -1.89, 234 cases, 165 dates).
- **F4:** Among laggards, a wider gap is followed by a larger rebound in the coin's own excess return. The slope of the next-14-day excess return on the size of the 14-day gap is +0.73 (273 cases, 98 dates). On the 7-day gap it is +1.21 (281 cases), and the relative-return slopes are +0.21 and +0.16.
- **F5:** The tested idea holds in no regime, year or coin at t ≥ 2. On the 14-day lead and horizon, its signed excess is positive in falling markets: calm +5.4 % (t 1.56, 67 cases) and agitated +4.6 % (t 1.18, 30 cases). It is negative in rising agitated markets, -5.0 % (t -1.12, 87 cases). By coin it runs from ATOM -8.5 % (t -1.93) to XMR +3.3 % (t 1.52).
- **F6:** The book's gain comes from the coins' drift, not from the lead. Per case, the total move is +1.74 %, 5.1 times the 0.34 % cost of a trade. The unusual move is -0.46 % (t -0.63, 947 days, strength -0.026). This matches a Sharpe only 0.09 above holding's.

## Ideas
- `133-01.c1_one-week-lead-fades-back` (from F3, F2, F1): A coin whose 7-day return has run further from the average 7-day return of the other coins in its market moves back toward them over the next 7 days: a leader falls behind them and a laggard catches up, more for a wider gap.
- `133-01.c2_two-week-laggard-catches-up` (from F2, F4, F1): A coin whose 14-day return has fallen further below the average 14-day return of the other coins in its market rises over the next 7 days, and the wider its lag, the larger the rise.

Explorations: `exploration/` (each round's function and its result). Ideas: `ideas/`.
