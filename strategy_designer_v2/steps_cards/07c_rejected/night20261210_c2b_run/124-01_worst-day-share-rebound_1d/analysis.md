---
line: 7.c no effect
backtest: 124-01_worst-day-share-rebound_1d
idea tested: 124-01_worst-day-share-rebound
step 5: no effect
step 6: not profitable enough
mode: one call
explorations: 2
cost: 0.3900 USD
---
## Findings
- **F1:** The tested grading has no slope in the falling agitated days where the 10-day close fell. On the 5-day grid, the share of the fall taken by the worst session gives a slope t of -0.09 (34 cases, mean excess +0.18 %). At 10 days the slope points the other way, t -2.03 (18 cases). Step 5 found t -1.15 on 279 cases.
- **F2:** The share of the fall is a poor measure of concentration. Its denominator, the net 10-day fall, can be close to zero, so the share runs from 0.26 to 12.5. Its 5-day excess by quartile does not follow the share (+1.2 %, -2.3 %, +2.9 %, -1.0 %), so it ranks how small the net fall is rather than how violent the session was.
- **F3:** What the market does reward is the violence of the worst session measured against the coin's 20-day daily swing. Over all falling agitated days on the 5-day grid, the quartiles from the most violent to the least give 5-day excess returns of +5.4 %, +1.2 %, +0.8 % and +0.3 % (17 to 18 cases each; 67 %, 53 %, 59 % and 53 % positive).
- **F4:** The same violence grading points in the idea's direction on every one of the five 5-day grid offsets, with slope t of -1.47, -1.01, -0.79, -0.09 and -0.96 (64 to 69 cases each). It is consistent but not sure on its own.
- **F5:** Among days whose 10-day close fell, the most violent quartile of the worst session rose +8.0 % above holding over 5 days, with 86 % of cases positive (7 cases). The other three quartiles gave +0.6 %, -3.8 % and -1.7 %.
- **F6:** Sessions worse than 1.5 times the 20-day daily swing were followed by a positive 5-day excess on all four coins: ATOM +11.4 %, XMR +7.6 %, LTC +4.7 % and ETH +0.4 % (5 to 6 cases each). By window the result is mixed: w17 +11.1 % (11 cases) and w10 +3.7 % (7 cases), against w13 -4.1 % (2 cases) and w9 -2.3 % (3 cases).
- **F7:** How long ago the burst happened matters less than its size. A violent session 0 to 1 days ago gave +7.9 % (7 cases), and one 5 to 9 days ago gave +5.9 % (12 cases).
- **F8:** The depth of the fall is not a stable alternative. Its 10-day slope was t -4.02 on the 15 falling cases, but on all falling agitated days its slopes change sign across grid offsets, from -0.96 to +1.37.
- **F9:** The book's total move per case is +0.81 %, against a cost of 0.34 % per trade. A grading that sorts the cases better (+5.4 % in F3's top quartile) would clear that cost easily.

## Ideas
- `124-01.c1_violent-session-size-rebound` (from F3, F4, F5, F6, F7, F2, F1): In a falling, agitated market, the larger the coin's worst daily loss of the last 10 days, measured in units of its usual daily swing over the last 20 days, the more the coin rises over the next 5 days.

Explorations: `exploration/` (each round's function and its result). Ideas: `ideas/`.
