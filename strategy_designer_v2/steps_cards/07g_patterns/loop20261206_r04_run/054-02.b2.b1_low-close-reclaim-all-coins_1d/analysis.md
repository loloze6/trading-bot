---
line: 7.g patterns
backtest: 054-02.b2.b1_low-close-reclaim-all-coins_1d
idea tested: 054-02.b2.b1_low-close-reclaim-all-coins
step 5: no effect
step 6: not profitable enough
mode: one call
explorations: 2
cost: 0.4258 USD
---
## Findings
- **F1:** In falling agitated markets, the bottom fifth of days by one-day return scaled by the coin's 20-day volatility (z1) was followed by a next-day unusual move of +1.40 % (t 2.07, 90 cases on 51 days; strength 0.25), while the top fifth was followed by −0.07 % (t −0.15, 90 cases on 54 days).
- **F2:** That pattern is graded across all falling agitated days: z1 against the next-day unusual move gives Spearman rho −0.104 (p 0.028, n 447), and the binned means fall as z1 rises: +4.10 % (z1 ≤ −2, n 4), +1.34 % (−2 to −1, n 40, t 2.09), +1.16 % (−1 to −0.5, n 41), +0.76 % (−0.5 to 0, n 106), and −0.03 % to −1.05 % above 0.
- **F3:** Over 2 days, the bottom z1 fifth gives +2.66 % unusual (t 2.12, 45 cases on 26 days); over 3 days +3.70 % (t 1.75, 30 cases); over 5 days +2.44 % (t 0.72, 18 cases on 9 days), so the edge fades beyond 2 to 3 days.
- **F4:** The brief's own situation is almost absent from the explore half: only 4 falling-agitated reclaimed 30-day-low pierce days (next-day mean +5.7 %), and 2 on the 5-day grid (+17.1 % unusual), far too few to read.
- **F5:** The tested grading by close location does not hold. On the 5-day grid, the lowest-close fifth gives +0.68 % (t 0.42, 21 cases) against +4.04 % for the highest-close fifth (t 1.50, 21 cases), the opposite of the idea. Over 1 day, among falling-agitated down days, the close-location terciles all give about +1.2 % to +1.5 %, flat.
- **F6:** All falling agitated 5-day grid cases together give +1.59 % unusual (t 1.74 plain, 1.14 clustered by day, 103 cases on 49 days), carried by 4 coins (BTC, LTC, XRP, ZEC) and 7 windows. The 5-day results by window (w11 −7.3 %, w14 −2.0 %, w13 +3.6 %) and by weekday (−4.2 % to +7.9 %) are too thin to separate from noise.

## Ideas
- No ideas: The one pattern that stands out (F1–F3, a volatility-scaled down day in a falling agitated market rebounding over the next 1 to 2 days) is not a new discovery. It is only about t 2 after the many angles I looked at (returns over 1, 5 and 20 days, close location, range, distance to the low, drawdown, volatility, weekday, coin, window). The regime map already holds it in this cell (047-01.b1 "scaled fall rebound more coins", 034-01.b2.b1 "falling agitated fall three day rebound", 041-03 "agitated fall drop vs range rebound"). The brief's reclaimed-low situation is too rare here (F4), and its close-location grading points the wrong way (F5).

Explorations: `exploration/` (each round's function and its result). Ideas: `ideas/`.
