---
line: 7.g patterns
backtest: 104-03.b1_wide-three-day-rise-continues_1d
idea tested: 104-03.b1_wide-three-day-rise-continues
step 5: inconclusive
step 6: not profitable enough
mode: one call
explorations: 2
cost: 0.3720 USD
---
## Findings
- **F1:** The tested stretch did not predict the 5-day move in rising agitated markets. On 168 non-overlapping 5-day cases, the slope t of the 5-day excess return on the 3-day range against the 20-day mean range (span3) was 0.41. The bottom, middle and top thirds averaged +3.29 %, -0.32 % and +3.05 %, so there was no grading.
- **F2:** Splitting by the 3-day direction, as the tested idea does, adds nothing reliable. Among up-moves (89 cases) the span3 slope t was 0.74. Among down-moves (79 cases) it was -0.33. Neither can be told from 0.
- **F3:** The latest single day's range points the other way to the brief, though only weakly. Its slope t was -0.90, and the top third averaged -0.08 % against +3.41 % for the bottom third (168 cases). So the multi-day stretch does not add anything beyond the single day.
- **F4:** Momentum over the last 3 days was the strongest of 13 situation measures, but not significant. Its 5-day slope t was 1.92 (194 cases). Its quintiles were not monotonic: -2.9 %, -8.5 %, +7.9 %, +0.3 %, +3.4 %. Across the five grid offsets the t ranged from -0.35 to 2.47. Above the median it beat below the median on all 4 coins, but in only 5 of 10 comparable windows.
- **F5:** Nearness to the 10-day high carried a positive slope at every grid offset. The t-values were 0.94 to 2.27 at 5 days and 1.62 to 2.42 at 10 days. This is the "nearness to high 10 days" effect the regime map already holds in rising markets (034-01.b1, 034-01), so it is not a discovery.
- **F6:** The book's day-of-week returns in rising agitated markets (about 145 to 151 days each) ran from -0.28 % on Sunday to +0.56 % on Saturday. The grid's 5-day excess by weekday (25 to 35 cases each) ran from -4.2 % to +5.0 %. Nothing stands out against the number of angles examined.
- **F7:** The book earned on days it held a position: +0.198 % a day on 826 coin-days, against -0.007 % on 209 flat coin-days. The coin's own return was +0.65 % on held days and -0.60 % on flat days. That gain matches the regime's drift (normal drift +0.80 % per 5 days), not the stretch: the unusual move per case was -0.35 % (t -0.44, 357 days).

## Ideas
- No ideas: Across 13 situation measures, three horizons with five grid offsets, weekdays, windows, coins and the book's held and flat days, no pattern in rising agitated markets for long positions stood out from chance. The tested stretch showed no effect (F1, F2, F3), 3-day momentum stayed under t 2 and was not graded (F4), and the one consistent pattern, nearness to the 10-day high, is already held on the regime map (F5).

Explorations: `exploration/` (each round's function and its result). Ideas: `ideas/`.
