---
line: 7.c no effect
backtest: 133-01.b1_positive-autocorrelation-day-reverses_1d
idea tested: 133-01.b1_positive-autocorrelation-day-reverses
step 5: no effect
step 6: not profitable enough
mode: one call
explorations: 2
cost: 0.3855 USD
---
## Findings
- **F1:** The data runs against the brief's sign. Taken across every bar, the next day's excess return regressed on the 60-day lag-one coefficient times the last day's move in usual moves has a negative slope: -0.0115, t -2.03, 3109 cases. On all non-overlapping bars, the next day reverses the last move by -15.9 bps, t -2.14, 6229 cases.
- **F2:** Where the coefficient is highest, the move reverses rather than continues. In the top fifth of the coefficient, continuation is -69 bps, t -2.50, 622 cases. That top fifth's continuation is negative in 13 of 16 windows.
- **F3:** Inside the positive-coefficient days the reversal is graded. Continuation regressed on the coefficient times the absolute move in usual moves has slope -0.021, t -2.05, 817 cases. Across all ac+ days, continuation is -41 bps, t -1.72. It is about the same after up days (-32 bps) and after down days (-51 bps).
- **F4:** The tested fade failed on its small forecasts and held only on its largest. By quartile of |forecast|, the fade earned -7, +20, +17 and +99 bps, the last with t 2.40 over 332 days. The plan's linear measure therefore read t 0.62, and its total move of +0.05 % per case was 0.2 times the 0.28 % cost of a trade.
- **F5:** In a rising market with a negative coefficient, the coin follows its last day instead of reversing. Continuation there is +50 bps, t 2.84, 946 cases, and +55 bps, t 2.06, in rising agitated alone. In falling markets the same days reverse at -33 bps, t -2.25.
- **F6:** The largest fade sits where the agitation regime is unsettled, an "unknown" label no idea can name. There the ac+ days reverse at -215 bps, t -3.37, 150 cases, and the book's fade earned +96 bps, t 2.61, over 287 days.

## Ideas
- `133-01.b1.c1_fitted-dependence-predicts-reversal` (from F1, F2, F3, F4): The next day's return has the sign of minus the coin's last one-day return times its rolling 60-day lag-one autocorrelation coefficient. It is larger the larger that coefficient times the last day's move in usual moves, so the strongest reversals follow big moves when the coefficient is high.
- `133-01.b1.c2_rising-market-negative-correlation-follow-through` (from F5): In a rising market, while the coin's rolling 60-day lag-one autocorrelation is negative, the next day's return has the sign of the coin's last one-day return. The move is larger the larger that last move.

Explorations: `exploration/` (each round's function and its result). Ideas: `ideas/`.
