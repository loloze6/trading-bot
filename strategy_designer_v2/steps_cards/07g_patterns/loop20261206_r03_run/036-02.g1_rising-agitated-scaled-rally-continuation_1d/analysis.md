---
line: 7.g patterns
backtest: 036-02.g1_rising-agitated-scaled-rally-continuation_1d
idea tested: 036-02.g1_rising-agitated-scaled-rally-continuation
step 5: no effect
step 6: not profitable enough
mode: one call
explorations: 2
cost: 0.4227 USD
---
## Findings
- **F1:** Across all rising agitated grid cases (603 over 3 days), the excess 3-day return is +0.22 % with t 0.49; cases with a positive forecast earn +0.74 % (t 1.25, 323 cases) and those without −0.39 % (t −0.59, 280 cases), so the scaled-rally signal barely separates outcomes.
- **F2:** Only the top fifth of the 3-day scaled rise (s3 ≥ 0.88) shows a gain, +2.07 % excess over 3 days (t 1.70 with cases of one day together, 75 days; Welch against the rest 2.04). The middle fifths are flat to negative, so the rank correlation is weak (Spearman 0.087, p 0.047, 529 cases).
- **F3:** The top fifth of the 1-day scaled rise (s1 ≥ 0.45) earns +2.49 % over the next 3 days (t 2.18 day-clustered, 75 days), but this rests on 2017 (+5.3 %, 35 cases) and 2021 (+2.1 %, 49 cases), and ATOM goes the other way (−3.5 %, 15 cases); at 1, 5 and 10 days it fades (t 0.69, 0.76, 0.57).
- **F4:** Closing within about 4 % of the 20-day high gives +1.89 % excess over 3 days (t 1.85 day-clustered, 86 days; Spearman 0.10, p 0.016). Cases with both a top-half scaled rally and a top-half nearness to the high give +1.69 % (t 2.25, 184 cases), against −1.02 % when both are low. This is the nearness-to-high continuation the map already holds in rising markets (034-01, 034-01.e1, 034-02).
- **F5:** The other angles stand out from nothing with any consistency across horizons or years: 20-day return, close location, day width, short/long range ratio, volume ratio, weekday, coin. The weekday reading (Tuesday +3.4 % with t 2.29, Thursday −1.8 % with t −2.39) does not hold over 9 groups and 7 days.
- **F6:** The book's gain is concentrated in a few days: of 1,135 days in a position, the 10 best days carry 52 % of the summed gain and the 10 worst take away 37 %, with a mean of +0.23 % a day; that concentration fits the Calmar failure (0.66).

## Ideas
- No ideas: I looked at about 50 angles: scaled 1-, 3-, 5- and 10-day rises, 20-day return, nearness to the 20- and 60-day high, close location, day width, the short/long range ratio, volume, weekday, coin and year, over horizons of 1, 3, 5 and 10 days. No pattern clears what that many looks demand: the best readings have t around 2 (F3, F4), rest on two years, and the strongest one repeats the nearness-to-high continuation the map already holds in rising markets.

Explorations: `exploration/` (each round's function and its result). Ideas: `ideas/`.
