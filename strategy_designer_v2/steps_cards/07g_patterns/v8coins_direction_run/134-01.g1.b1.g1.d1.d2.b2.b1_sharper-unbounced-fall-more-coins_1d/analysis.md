---
line: 7.g patterns
backtest: 134-01.g1.b1.g1.d1.d2.b2.b1_sharper-unbounced-fall-more-coins_1d
idea tested: 134-01.g1.b1.g1.d1.d2.b2.b1_sharper-unbounced-fall-more-coins
step 5: inconclusive
step 6: not profitable enough
mode: one call
explorations: 2
cost: 0.4377 USD
---
## Findings
- **F1:** In calm bars, a sharp one-day fall (at most -2 usual daily moves) followed two days later by a close below the fall day's close was followed by an excess 20-day return of -15.2 % (t -3.25 with a day's cases summed, 25 cases on 17 days). That is Welch t -2.56 against all calm grid cases, which averaged -4.97 % (t -1.79, 130 cases, 62 days).
- **F2:** The two comparison situations in calm bars did not separate from the calm baseline. A sharp fall that bounced gave -8.3 % (t -2.16, 30 cases, 20 days; Welch t -0.94 against calm overall), and a two-day slide of at least 1.5 usual moves with no sharp fall before it gave -7.8 % (t -2.66, 71 cases, 49 days; Welch t -0.93).
- **F3:** Among calm sharp-fall cases (46), the excess 20-day return rose with the two-day slide's size in usual moves (slope +0.024, t 1.77), so a deeper slide below the fall day's close brought a lower return. Grading by the fall's own depth was weaker (slope +0.036, t 1.57), echoing step 5's slope t of 1.88 on the fall's depth.
- **F4:** By trend inside calm, the failed rebound was strongest in falling calm: -17.9 % excess over 20 days (t -2.22, 14 cases, 10 days), against -2.7 % (t -0.70, 14 cases) for bounced falls in the same regime. Choppy and rising calm showed no such gap (choppy slid -6.6 % against bounced -10.6 %; rising -16.2 % against -16.5 %).
- **F5:** The book's per-bar gain in a position was concentrated in falling-trend bars: mean +0.574 % (t 2.46, 312 position bars, overlapping holds), against +0.248 % (t 0.62, 103 bars) in choppy and +0.219 % (t 0.63, 102 bars) in rising.
- **F6:** The calm weakness was not even across years or coins. 2018 gave -15.2 % (t -3.10) and 2020 gave +6.0 % (t 0.75). LTC carried 47 of the 130 calm grid cases at -8.6 % (t -3.19), while XRP gave -0.4 % (t -0.10).
- **F7:** Several other angles showed nothing beyond chance: sharp one-day rises in calm, whether they kept rising or gave back (-0.95 % and -0.12 %, |t| ≤ 0.10); the short-to-long volatility ratio (calm slope t 0.06); and the next-day return by weekday (every |t| < 1.7).

## Ideas
- `134-01.g1.b1.g1.d1.d2.b2.b1.g1_deeper-slide-after-calm-drop` (from F1, F2, F3): In a calm market, after a one-day fall that is sharp against the coin's usual daily move, the further the coin's close two days later sits below that fall day's close (in usual daily moves), the larger the coin's fall over the next twenty days.
- `134-01.g1.b1.g1.d1.d2.b2.b1.g2_falling-calm-unbounced-slide` (from F1, F3, F4, F5): In a falling, calm market, after a one-day fall that is sharp against the coin's usual daily move, the further the coin's close two days later sits below that fall day's close (in usual daily moves), the larger the coin's fall over the next twenty days.

Explorations: `exploration/` (each round's function and its result). Ideas: `ideas/`.
