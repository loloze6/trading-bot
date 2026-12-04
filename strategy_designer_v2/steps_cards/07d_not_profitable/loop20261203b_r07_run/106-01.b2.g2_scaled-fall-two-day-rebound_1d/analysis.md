---
line: 7.d confirmed, not profitable
backtest: 106-01.b2.g2_scaled-fall-two-day-rebound_1d
idea tested: 106-01.b2.g2_scaled-fall-two-day-rebound
step 5: confirmed
step 6: not profitable enough
mode: one call
explorations: 3
cost: 0.6028 USD
---
## Findings
- **F1:** The book fails only on Sharpe minus holding's Sharpe (-0.068). On the regime's coin-days, holding the coins earned 77.4 bps a day against the book's 25.8 bps. When the book was in a position (398 coin-days, mean allocation 0.33), holding earned 112 bps a day. On the 261 coin-days it was out, holding still earned 24 bps a day. So the book loses to the coin's own strong drift in choppy agitated markets on the days it sits out, not to bad timing.
- **F2:** Fees do not explain the failure. The 350 trades earned +3.09 % gross and +2.99 % net per trade, 68 % won, and the median hold was 2 days. Net of the 0.30 % cost, the total move per case is still 3.3 times the cost of a trade.
- **F3:** The two-day horizon is where the grading lives. On the non-overlapping grid of regime down days, the slope of the excess return on the scaled fall has a t of 2.38 at 2 days (123 cases), 1.32 at 3 days, 1.77 at 5 days and -0.22 at 7 days. In the simulated books, holding the graded signal longer lowered Sharpe minus holding's from +0.009 (2 days) to -0.05 (3 to 5 days) and -0.12 (7 days).
- **F4:** Trading only the large falls makes the book worse. Keeping only falls beyond 0.75 usual moves cut Sharpe minus holding's to between -0.55 and -1.09. So the information is spread over small falls too, and being in more often matters more than a sharper cut.
- **F5:** The effect is stronger when the down day extends a fall of the past 10 days, measured as 2-day excess returns on the grid:
- **F6:** Grading the day's fall by the depth of the coin's 10-day fall and holding 5 days brought the simulated book closest to holding. Its Sharpe minus holding's was -0.019, it earned 58 bps a day against 31 bps for the 2-day fall book, and its deepest fall was -41 % against holding's -47 %. Large falls rebounded in every year (2-day mean +2.6 % to +7.6 %) and on every coin (+3.3 % to +6.2 %).

## Ideas
- `106-01.b2.g2.d1_scaled-fall-extending-slide` (from F1, F3, F5): In a choppy, agitated market, on a down day that extends a fall of the coin over the past 10 days, the larger the day's fall relative to the coin's usual daily move over the past 20 days, the larger the rise over the next 2 days.
- `106-01.b2.g2.d2_day-and-slide-depth-rebound` (from F1, F2, F4, F5, F6): In a choppy, agitated market, on a down day, the larger the day's fall relative to the coin's usual daily move over the past 20 days and the deeper the coin's fall over the past 10 days in usual moves, the larger the rise over the next 5 days.

Explorations: `exploration/` (each round's function and its result). Ideas: `ideas/`.
