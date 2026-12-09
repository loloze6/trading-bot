---
line: 7.e profitable but not proven
backtest: 114-01.b1.b1_smooth-rise-in-rising-markets_1d
idea tested: 114-01.b1.b1_smooth-rise-in-rising-markets
step 5: inconclusive
step 6: profitable enough
mode: one call
explorations: 2
cost: 0.4494 USD
---
## Findings
- **F1:** Most of the book's gain is the market's own rise, not the idea's timing: on the 1634 rising-regime days the book earned 23.9 bps a day, of which 16.0 bps came from the position held times the coins' mean daily return and only 7.9 bps from timing, with the mean position at 0.43.
- **F2:** The timing part cannot be told from zero in any agitation state: 6.2 bps a day in agitated (t 0.96, 2120 coin-days), 18.3 bps in calm (t 1.36, 1133) and 15.1 bps in unknown (t 1.50, 1556).
- **F3:** The gain sits in one coin and a few days: BTC carries 47 % of the gain and LTC 20 %, and the top 30 days carry 79 % of it.
- **F4:** The tested size of the 28-day rise does not grade the next move inside the rising regime. Its day-clustered slope on the coin's excess return is near zero at every horizon: t -0.36 at 3 days (1174 cases), -0.68 at 7 days, 0.01 at 14 days (234 cases, 80 days) and -0.32 at 28 days (117 cases). Up cases ranked by return show the same (Spearman 0.04 at 14 days).
- **F5:** What the book gets paid for is the sign of the rise, not its size. On the rising-regime 14-day grid, cases after a positive 28-day return beat the coin's drift by +5.7 % (t 2.01, 162 cases), while cases after a flat or negative 28-day return beat it by +0.0 % (t 0.00, 72 cases).
- **F6:** Smoothness alone, the 28-day efficiency ratio signed by the rise's direction, points the same way at every horizon inside the rising regime: slope t 1.61 at 3 days, 1.25 at 7, 1.35 at 14 and 1.70 at 28 (117 cases, 41 days). Its 28-day slope is the largest (0.39 per unit of efficiency), but no single t reaches 2.
- **F7:** Among positive rises, smoothness adds nothing beyond size: with both in one regression at 14 days, the efficiency coefficient is +0.098 (t 0.49) and the 28-day return coefficient is -0.033 (t -0.68). The tested product of the two therefore mixes a useless size term with a weak smoothness term.
- **F8:** The idea's grading splits by agitation inside the rising regime:

## Ideas
- `114-01.b1.b1.e1_smooth-path-four-week-continuation` (from F4, F6, F7, F5): In a rising market, the straighter a coin's past 28 days, measured as its net 28-day move as a share of the sum of its daily moves in either direction and signed by the move's direction, the more the coin moves the same way over the next 28 days, whatever the size of the move.

Explorations: `exploration/` (each round's function and its result). Ideas: `ideas/`.
