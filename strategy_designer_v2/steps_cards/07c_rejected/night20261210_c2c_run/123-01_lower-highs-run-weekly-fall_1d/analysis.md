---
line: 7.c no effect
backtest: 123-01_lower-highs-run-weekly-fall_1d
idea tested: 123-01_lower-highs-run-weekly-fall
step 5: no effect
step 6: not profitable enough
mode: one call
explorations: 2
cost: 0.4134 USD
---
## Findings
- **F1:** In the falling agitated regime the market rebounded instead of declining: the coins' excess return over holding was +3.63 % over 7 days (t 2.29, 53 non-overlapping cases), +1.29 % over 3 days (t 2.30, 120 cases) and +7.83 % over 14 days (t 1.99, 24 cases), against -0.24 % over 7 days outside the regime (t -0.44, 814 cases).
- **F2:** The run of consecutive lower highs did not grade the 7-day move: the slope of the excess return on run length was -0.016 per day of run (t -1.09, 53 cases), with run 0 at +4.82 % (t 2.06, 32 cases) and run 2 at +5.83 % (t 2.28, 7 cases). The slope was also flat at 1 day (+0.0015, t 0.79) and 3 days (-0.0009, t -0.20), so no horizon shows the tested decline.
- **F3:** The number of lower highs among the last 10 days (lower highs not necessarily consecutive) graded the 7-day excess return downward. The slope was -0.0163 per lower high (t -1.84, 51 cases). By tercile, few lower highs were followed by +8.21 % (t 2.70, 18 cases), the middle by +4.23 % (t 1.38, 13 cases) and many by +0.17 % (t 0.08, 20 cases). Even the strongest tercile only lost the regime's rebound; it did not fall below holding.
- **F4:** The F3 gradient appeared in every coin with enough cases. Many lower highs against few were +0.18 % against +4.33 % on BTC, +0.55 % against +8.82 % on XMR and +0.68 % against +6.97 % on ZEC over 7 days. It did not carry to 5 days (slope -0.0057, t -0.79), 10 days (-0.0003, t -0.02) or 14 days (-0.0249, t -1.03).
- **F5:** The rebound in the regime was led by coins that had already risen: after a 5-day rise in the top tercile, the 7-day excess was +9.40 % (t 3.44, 16 cases) and the 14-day excess +19.87 % (t 3.42, 8 cases). After a 5-day fall in the bottom tercile, the 7-day excess was -1.87 % (t -0.74, 17 cases), so the short side earned nothing even there.
- **F6:** The tested book's step-5 size was an unusual move of -0.59 % per case (t -0.76, 225 days), against a trade cost of 0.31 %. The best short situation found, the top tercile of F3, has an unusual move of +0.17 %. That is about zero, so no short situation on this theme yet carries a move larger than a trade's cost.

## Ideas
- `123-01.c1_count-of-lower-highs` (from F3, F4, F1, F6): In a falling, agitated market, the more of the last 10 days on which a coin's daily high was lower than the day before, the lower its return over the next 7 days.

Explorations: `exploration/` (each round's function and its result). Ideas: `ideas/`.
