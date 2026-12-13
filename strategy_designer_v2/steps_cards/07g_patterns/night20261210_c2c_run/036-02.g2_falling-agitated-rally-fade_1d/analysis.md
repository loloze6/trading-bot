---
line: 7.g patterns
backtest: 036-02.g2_falling-agitated-rally-fade_1d
idea tested: 036-02.g2_falling-agitated-rally-fade
step 5: no effect
step 6: not profitable enough
mode: one call
explorations: 2
cost: 0.3896 USD
---
## Findings
- **F1:** In falling agitated markets the coin rose more than its normal drift instead of falling. On the 3-day grid the unusual short gain was -1.29 % per case (t -2.30, 120 cases), and it was negative at every horizon: 1 day -0.43 % (t -1.96, 363 cases), 5 days -2.25 % (t -2.03, 72 cases) and 10 days -4.51 % (t -1.65, 37 cases). The t-values here treat cases as independent, not summed by day.
- **F2:** The size of the scaled 3-day rally did not grade the outcome. The Spearman correlation of the scaled 3-day return with the short gain was -0.035, and the largest quintile of scaled rallies gave -0.45 % (t -0.31, 21 cases), against -3.77 % for the fourth quintile (t -3.29).
- **F3:** The book lost more where its forecast was strongest. Its 89 trades averaged -4.52 % net (median -2.22 %), and from the smallest to the largest tercile of entry forecast they averaged -2.89 %, -5.00 % and -5.69 %.
- **F4:** The rebound grew with how long the coin had been in the regime. Over 5 days the short gain by quartile of regime age was +0.67 % at 1 to 9 days (t 0.39), -0.50 % at 9 to 19 days, -4.09 % at 20 to 32 days (t -1.86) and -5.09 % at 33 to 57 days (t -2.33), with a Spearman correlation of -0.22 over 72 cases.
- **F5:** The rebound was concentrated in coins with a shallow 60-day fall. Over 5 days, by quartile of the range-scaled 60-day return, the short gain went from +2.29 % for the deepest falls (t 0.88, 12 cases) to -6.71 % (t -3.39) and -7.31 % (t -3.27) for the shallowest, with a Spearman correlation of -0.42 over 48 cases.
- **F6:** The rebound also grew after runs of consecutive up days. Over 5 days the short gain was -5.43 % in the quartile with the longest up-day streaks (2 to 10 days, t -2.58), against -0.57 % with no streak, and the Spearman correlation was -0.23.

## Ideas
- No ideas: Every angle I looked at (rally size, 1/10/20/60-day returns, close location, day width, volume, distance from 20- and 60-day highs and lows, regime age, up-day streaks, weekday, year, coin, window, horizon, and the trades by forecast size) shows coins in falling agitated markets rebounding more than their drift. That rebound is a long pattern the regime map already holds five times, e.g. "stretch age ten day rebound" and "agitated falling selloffs rebound". No slice gave a short gain I could tell from chance: the best were +2.3 % (t 0.88) after the deepest 60-day falls and +0.7 % (t 0.39) in the regime's first days, so there is no short idea in this box to propose.

Explorations: `exploration/` (each round's function and its result). Ideas: `ideas/`.
