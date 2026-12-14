---
line: 7.g patterns
backtest: 132-01.b2.b1_covering-fade-wider-coin-set_1d
idea tested: 132-01.b2.b1_covering-fade-wider-coin-set
step 5: inconclusive
step 6: not profitable enough
mode: one call
explorations: 2
cost: 0.4063 USD
---
## Findings
- **F1:** In choppy agitated markets, sharp up days (one-day return at least 1.5 times the 20-day daily swing) were followed by a short-direction excess 5-day move of +2.92 % (t 2.04, 42 cases on 35 days), but none of the brief's grades showed. The day's volume against its 20-day average does not order the fade (Spearman rho −0.08), and neither does the rally's size in swings (rho −0.09). So the fade, if real, is not the graded covering effect the brief claims.
- **F2:** On the 5-day grid of all choppy agitated days (122 cases, 85 days), the mean short excess move is −1.07 % (t −0.82). Over 11 bar features (multi-day returns in swings, volume ratio, close location, upper wick, range, position in the 20-day range, distance to the 20-day high, swing change), no rank correlation with the following move reaches p < 0.2. The volume ratio's rho is −0.06 (p 0.55).
- **F3:** Close location in the day's range has the strongest single edge, but it is not stable. Its top-minus-bottom quintile gap is +7.95 % at 5 days (Welch t 2.38), yet its rank correlation is only 0.11 (p 0.22). Its sign flips between w1–w9 (rho −0.09, 27 cases) and w10–w18 (rho +0.17, 95 cases). Its tercile gap is t 2.08 at 1 day and t 0.68 to 1.31 at 3, 5 and 10 days. After this many angles, it does not stand apart from chance.
- **F4:** Weekday, year and coin groupings of the 5-day short excess move show no stable pattern. Weekday means run from −5.5 % to +6.1 % on 13 to 20 cases each, with standard deviations of 6 to 22 %. Year means change sign: 2017 −7.5 %, 2019 +2.4 %, 2020 −1.1 %, 2021 +0.3 %.
- **F5:** The book's short days in the regime earned a mean next-day short excess of +0.28 % (t 0.48, 89 position-days). Sharp down days in the regime were followed by rises, the opposite of the short side: −4.58 % short excess over 5 days (t −1.70, 24 cases).

## Ideas
- No ideas: The theme's fade of sharp rallies is borderline (F1, t 2.04 on 42 cases) but graded by neither volume nor rally size, and every other angle looked at (11 bar features, close location over four horizons, weekday, year, coin, sharp down days, the book's short days) gave nothing that stands out from chance after this many tests (F2 to F5).

Explorations: `exploration/` (each round's function and its result). Ideas: `ideas/`.
