---
line: 7.g patterns
backtest: 114-03.c1_steady-slide-keeps-falling_1d
idea tested: 114-03.c1_steady-slide-keeps-falling
step 5: no effect
step 6: not profitable enough
mode: one call
explorations: 2
cost: 0.4073 USD
---
## Findings
- **F1:** Inside the agitated regime, steadier falls were not followed by further falls: on the 14-day grid, the down-side smoothness terciles went from least to most steady at -1.9 % (t -0.78, 25 cases), +0.6 % (t 0.14, 27 cases) and +2.7 % (t 0.72, 29 cases) unusual move. That is flat to the wrong way, which agrees with the verdict's slope t of +0.03 on 310 cases.
- **F2:** The book lost most where the coin was already falling: per in-position coin-day in the agitated regime, the gross gain was -0.22 % in falling (t -2.42, 219 days), -0.36 % in choppy (t -1.89, 367 days) and -0.06 % in rising (t -0.63, 721 days). This matches the 14-day grid, where falling-agitated 28-day falls were followed by +7.3 % unusual moves (t 1.81, 25 cases). That is the falling-agitated rebound, and the regime map already holds 5 long strategies for it.
- **F3:** In agitated bars, the 3-day unusual move after a one-day return scaled by the coin's own 60-day volatility rose steadily as the fall got larger:
- **F4:** Weekday effects did not hold once cases of the same day were taken together. The next-day unusual move after each weekday's close had |t| at most 1.55, the best being Friday's close at +0.35 % (1,273 cases, 311 days). Thursday and Friday closes together reached t 2.0 in only one year of six (2019).
- **F5:** The 14-day unusual move by agitation level alone was not distinguishable from zero: +1.4 % in agitated (t 0.54, 233 cases, 96 days) and -2.2 % in calm (t -0.98, 263 cases, 95 days). Its sign also changed from year to year in both regimes. For example, agitated was +10.8 % in 2017 and -9.6 % in 2018.

## Ideas
- No ideas: About fifty cells were examined across five angles: smoothness by side and regime, 28-day and 7-day return quintiles, one-day shocks by volatility, weekday, and the book by trend. The best cells reached t 2 to 3 on 19 to 37 cases. The only graded pattern, the rebound after large falls in agitated markets (F2, F3), repeats the falling-agitated and choppy-agitated rebound ideas the regime map already holds. Nothing else stands out above what that many looks produce by chance, and the brief's smooth-slide effect is absent (F1).

Explorations: `exploration/` (each round's function and its result). Ideas: `ideas/`.
