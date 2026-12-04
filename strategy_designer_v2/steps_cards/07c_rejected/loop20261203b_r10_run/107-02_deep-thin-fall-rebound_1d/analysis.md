---
line: 7.c no effect
backtest: 107-02_deep-thin-fall-rebound_1d
idea tested: 107-02_deep-thin-fall-rebound
step 5: no effect
step 6: not profitable enough
mode: one call
explorations: 2
cost: 0.3853 USD
---
## Findings
- **F1:** In the explore half, choppy calm cases are few and come from only 4 coins (BTC 25, LTC 31, ZEC 7, ADA 4 grid cases at 5 days; ADA has one window). On these cases, 3-day falls do not rebound. Their 5-day return beats the coin's drift by -1.8 % (t -0.97, 31 cases), and the brief's graded reading (the fall in usual 3-day moves divided by the volume ratio) has a 5-day slope with t 0.23.
- **F2:** In choppy calm the falls go on falling, and more so over longer horizons. Their excess return is -6.3 % over 10 days (t -2.34, 12 cases) and -20.2 % over 20 days (t -3.58, 6 cases). The deepest third of falls lose -4.1 % over 5 days (t -2.53, 10 cases).
- **F3:** Choppy calm is one of the weakest regimes for holding a coin. Its 5-day excess return is -1.8 % over 86 cases, against +0.6 % in choppy agitated, +0.8 % in rising agitated and +1.8 % in falling agitated.
- **F4:** Over 5 days, light volume leans the way the brief says, but the effect cannot be told from noise and is gone by 10 days. Falls on volume below the median ratio gain +1.5 % (t 0.64, 16 cases) and falls on heavier volume lose -5.4 % (t -1.98, 15 cases). Over 10 days both lose: light -6.9 %, heavy -5.7 %.
- **F5:** What separates the falls that recover from those that keep sliding is the coin's 20-day return before the fall, not its volume.
- **F6:** The tested book has no edge to pay for its costs. The unusual move is +0.16 % per case (t 0.25, 268 days) against a cost of 0.32 % per trade. The book's Sharpe is -0.57 and its yearly return is -35.1 %.

## Ideas
- `107-02.c1_dip-within-recent-advance` (from F2, F5, F3): In a choppy, calm market, after a 3-day fall, the higher the coin's 20-day return before the fall, the larger its rise over the next 10 days.

Explorations: `exploration/` (each round's function and its result). Ideas: `ideas/`.
