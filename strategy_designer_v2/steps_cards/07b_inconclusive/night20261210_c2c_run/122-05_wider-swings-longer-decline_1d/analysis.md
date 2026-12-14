---
line: 7.b inconclusive
backtest: 122-05_wider-swings-longer-decline_1d
idea tested: 122-05_wider-swings-longer-decline
step 5: inconclusive
step 6: not profitable enough
mode: one call
explorations: 2
cost: 0.3851 USD
---
## Findings
- **F1:** The test's own result runs against the idea's side. The 7-bar slope on |forecast| is negative, but only at t -1.39 over 365 grid cases. The |forecast|-weighted mean excess is +0.58 %, and the size per case is -0.54 % in the short's direction (t -0.48, 109 days). So the coin ends above its normal drift after the idea's short signals, rather than below it.
- **F2:** In the explore half, the falling agitated regime is followed by rises at every horizon, not by a spreading decline. The mean excess return is +0.43 % at 1 day (t 1.96, 363 cases), +1.29 % at 3 days (t 2.30, 120), +3.63 % at 7 days (t 2.29, 53) and +7.83 % at 14 days (t 1.99, 24). Only 32 % of the 7-day cases end lower. This matches the brief's own falsifier ("ends higher") and the regime table's +4.3 % 20-day mean for falling agitated.
- **F3:** The negative slope comes from the narrowest-swing cases rising most, not from the widest ones falling.
- **F4:** The ranking is not steady across measures, coins or periods:
- **F5:** The only pocket with a decline is too thin to call an effect. It is wide swings after a falling 5-day return: 7-day excess -3.9 %, total -2.4 %, 10 cases. Its mirror, wide swings after a rising 5 days, gives +2.9 % (16 cases). Wide swings after a down last day give -1.0 % (14 cases).
- **F6:** A short here cannot pay. The total move per case is -1.36 % against a 0.31 % trade cost, which is -4.4 times the cost in the wrong direction. The book's Sharpe is -0.76, and its Sharpe minus holding's is -1.59.

## Ideas
- No ideas: The theme's effect is not in the data. In falling agitated markets the coins rise over the following 1 to 14 days (F2), and wider swings only shrink that rebound to about zero rather than turning it into a decline (F3, F4). The one declining pocket rests on 10 cases (F5), and a short loses to both the drift and the cost (F1, F6).

Explorations: `exploration/` (each round's function and its result). Ideas: `ideas/`.
