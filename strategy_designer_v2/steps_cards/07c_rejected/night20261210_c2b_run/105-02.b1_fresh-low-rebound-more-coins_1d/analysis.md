---
line: 7.c no effect
backtest: 105-02.b1_fresh-low-rebound-more-coins_1d
idea tested: 105-02.b1_fresh-low-rebound-more-coins
step 5: no effect
step 6: not profitable enough
mode: one call
explorations: 2
cost: 0.3971 USD
---
## Findings
- **F1:** The recency grading points the idea's way but stays weak at every horizon: on non-overlapping in-regime grids, the slope t of the excess return on freshness is 0.90 at 1 day (302 cases), 0.99 at 3 days (99), 1.40 at 5 days (61), 1.43 at 10 days (31) and 0.75 at 20 days (14), and never reaches 2.
- **F2:** What the market did instead in falling agitated was rise more than the coin's usual drift almost regardless of the low's age, which is mostly market lift rather than a recency effect: the mean excess return is +0.58 % over 1 day (t 2.21, 302 cases; t 1.57 with the cases of one day taken together, 164 days), +1.72 % over 3 days (t 2.30, 99 cases) and +2.82 % over 5 days (t 2.07, 61 cases), with every 5-day recency bin positive (+0.9 % to +16.8 %).
- **F3:** The rise is largest when the low is fresh, but those cases are rare: excess over 5 days is +16.8 % (2 cases) for a low set that day, +6.3 % (2) for 1–2 days, +4.7 % (6) for 3–5 days, +4.1 % (8) for 6–10 days, against +0.9 % (22) and +2.1 % (21) for lows 11–29 days old; over 10 days the same order is +32.2 %, +12.6 %, +18.8 %, +6.3 %, +2.1 %, +4.7 %.
- **F4:** Freshness and staying close to the low together carry the largest rise: 1-day excess is +1.23 % on 48 bars with the low at most 5 days old and the close in the lower half of its bounce, against +0.43 % (151) and +0.50 % (103) for older lows; over 3 days the lowest fifth of the bounce off the 30-day low rose +3.58 % against +0.54 % for the highest fifth (about 20 cases each).
- **F5:** The other gradings the brief excludes are no stronger than recency: slope t on the depth below the 30-day high is −1.41 (1 day) and −1.52 (3 days), on the bounce off the low −1.17 and −0.78, and on the age of the regime spell −0.35, −0.38 and +0.47, with no order across age quartiles (+0.99 %, −0.41 %, +1.10 %, +0.67 % at 1 day).
- **F6:** Recency grades most clearly on XMR (correlation of 5-day excess with freshness 0.55, 13 cases) and LTC (0.23, 23 cases), and not on ETH (0.08, 15) or ATOM (−0.08, 10); it is positive in 2019 to 2021 (0.08, 0.34, 0.35).
- **F7:** The book could not express the grading: 99.7 % of its in-regime bars held a long position, because the standardised, clipped forecast is almost always positive, so the book was holding the coin in the regime (Sharpe 0.37 against holding's, minus 0.15).

## Ideas
- `105-02.b1.c1_fresh-low-ten-day-rebound` (from F1, F3): In a falling, agitated market, the fewer days since the coin's lowest close of the past 30 days, the larger its rise over the next 10 days.
- `105-02.b1.c2_fresh-low-still-pinned` (from F4, F3, F5): In a falling, agitated market, the more recent the coin's lowest close of the past 30 days and the closer its close still sits to that low, the larger its rise over the next 3 days.

Explorations: `exploration/` (each round's function and its result). Ideas: `ideas/`.
