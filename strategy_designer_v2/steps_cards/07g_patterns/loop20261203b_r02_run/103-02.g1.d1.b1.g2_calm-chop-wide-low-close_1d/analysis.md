---
line: 7.g patterns
backtest: 103-02.g1.d1.b1.g2_calm-chop-wide-low-close_1d
idea tested: 103-02.g1.d1.b1.g2_calm-chop-wide-low-close
step 5: confirmed
step 6: profitable enough
mode: one call
explorations: 2
cost: 0.5725 USD
---
## Findings
- **F1:** In choppy calm bars, the next 2 days' return beyond the coin's drift grows with the day's range against its 20-day mean range (slope t 2.55, 223 non-overlapping cases; 5-day slope t 2.14, 88 cases), and nearly all of this comes from the narrowest fifth of days: −3.10 % (t −3.07, 45 cases), against −0.2 % to +1.7 % for the other four fifths, none with |t| above 1.6.
- **F2:** Volume against its 20-day mean shows the same shape: −3.44 % after the quietest fifth (t −3.53, 45 cases), +0.75 % to +1.19 % after the top two fifths (slope t 2.15; 3-day volume ratio slope t 2.26); the lowest volume third stays at −2.14 % with the cases of one day taken together (t −2.13, 74 cases).
- **F3:** Volume and range carry one signal, not two: they correlate 0.76 to 0.79. Put together in one regression, neither is significant at 2 days (t 1.39 for volume, 0.95 for range). Among wide days only (range ratio above 1, 108 cases), volume adds nothing (t 0.22).
- **F4:** The tested idea's grading by a low close does not show on the bars over 2 days. The slope of the excess return on the close's place in the day's range is t −1.31 (278 cases), with no clean low-close bin (the lowest fifth is −0.62 %). At 5 days the sign turns the other way, toward higher closes (slope t +2.04, 108 cases).
- **F5:** The book's edge comes from staying out of the weak days, not from a large rise: grid bars held long earned +0.98 % over 2 days against −1.76 % for choppy calm bars not held (153 against 125 cases). The idea's unusual move is only 0.9 times the 0.35 % cost of a trade (t 0.92).
- **F6:** The range and volume slopes are not stable. By year: 2019 t −1.04 and −1.09, 2020 t 1.12 and 1.57, 2021 t 2.65 and 2.59. By coin, XMR is negative (t −1.15 on volume). Weekday, the 5- and 20-day past return, the distance from the 20-day high, the 20-day volatility and the size of the day's move against volatility show nothing beyond chance (all slope |t| ≤ 0.7, bins at most |t| 2.4 among about 60 looked at).

## Ideas
- No ideas: The only patterns that stand out are already covered. The narrow-day and quiet-volume drift lower (F1, F2) is a short-side effect, outside this long-only box. Its long mirror, a rise graded by the day's range, is the brief's own idea and is already held (103-02.g1.d1.b1, "wide day lift more coins"). Volume duplicates range (F3). The rest, over about 60 angles (close place, past returns, distance from the high, volatility, weekday, year, coin), does not stand out from chance (F4, F6).

Explorations: `exploration/` (each round's function and its result). Ideas: `ideas/`.
