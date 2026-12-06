---
line: 7.g patterns
backtest: 106-01.b2_deep-down-day-rebound_1d
idea tested: 106-01.b2_deep-down-day-rebound
step 5: confirmed
step 6: not profitable enough
mode: one call
explorations: 3
cost: 0.6150 USD
---
## Findings
- **F1:** In choppy agitated grid cases over 3 days, down days grade by their place in the 10-day high-to-low range: the excess return falls with the range position (OLS slope -0.089, t -2.15, 87 cases). By tercile it runs +2.9 %, +1.4 %, -1.4 % from the bottom tercile to the top. The low half beats the high half by a day-clustered t of 1.60 over 62 days.
- **F2:** The down-day range grading points the same way in each of the four explore years, low half against high half: 2017 +2.1 % vs -0.4 %, 2019 -0.1 % vs -4.1 %, 2020 +3.3 % vs +0.3 %, 2021 +3.2 % vs -4.2 %.
- **F3:** The same grading is weaker after up days than after down days. On the 3-day grid the slope t on range position is -1.13 after up days (122 cases) against -2.15 after down days. On the 1-day grid it is -0.56 against -1.66.
- **F4:** Range position carries most of the 3-day effect on down days, and the day's fall adds to it. Low-range and large-fall cases give +3.4 % excess (22 cases); high-range and small-fall cases give -2.9 % (22 cases). The two mixed cells sit between, at +1.8 % and +0.7 %. In a joint regression neither term is separately significant (range t -1.06, fall t 0.35, 80 cases).
- **F5:** The day's fall pays faster than the tested 3-day horizon. Next-day excess after down days is +96 bps (day-clustered t 1.82, 215 days) against +1.5 bps after up days (down minus up t 1.27, 420 days). The fall-size slope on the next day has an OLS t of 2.33 (day-clustered 1.40, 192 days). Over 2 days, the larger half of falls gives +282 bps excess against +2 bps for the smaller half (133 and 169 cases).
- **F6:** The tested idea's size is small against its cost. The unusual move is +0.25 % per 3-bar case (t 0.54, 372 days) against 0.30 % per trade. The book earned 29 bps a day against the coins' 53 bps on 664 regime days. It was long on 71 % of them, when the coin rose 100 bps a day; on the flat days the coin fell 66 bps a day.
- **F7:** The other angles showed nothing that stands out from chance after this many looks. Previous 3- and 10-day returns, relative volatility, day width, close location and 20-day range had all slope |t| < 1.9. Weekday cells reach |t| 2–3 (Monday +4.7 %, t 3.0; Friday -2.8 %, t -2.2), but each has only about 30 cases.

## Ideas
- `106-01.b2.g1_down-day-ten-day-range-floor` (from F1, F2, F3, F4): In a choppy, agitated market, on a down day, the lower the close sits in the coin's 10-day high-to-low range, the larger the rise over the next 3 days.
- `106-01.b2.g2_scaled-fall-two-day-rebound` (from F5, F6): In a choppy, agitated market, on a down day, the larger the day's fall relative to the coin's usual daily move over the past 20 days, the larger the rise over the next 2 days.

Explorations: `exploration/` (each round's function and its result). Ideas: `ideas/`.
