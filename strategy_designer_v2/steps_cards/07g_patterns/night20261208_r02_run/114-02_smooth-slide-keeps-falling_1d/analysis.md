---
line: 7.g patterns
backtest: 114-02_smooth-slide-keeps-falling_1d
idea tested: 114-02_smooth-slide-keeps-falling
step 5: inconclusive
step 6: not profitable enough
mode: one call
explorations: 3
cost: 0.6140 USD
---
## Findings
- **F1:** The tested lean does not hold across ordinary days: on the 14-day grid, falls in the smoothest third had a drift-removed excess of -2.60 % (t -0.64, 101 cases, 32 days) against +1.61 % for the jumpiest third (t 0.55, 57 days), and the rank correlation of the 28-day return times efficiency with the next 14-day excess on falls is only 0.12, so the smoothness grading is not distinguishable from chance.
- **F2:** Where a fall lands decides its sign: falls in falling agitated bars rebounded (excess +5.76 %, t 1.12, 29 cases), while falls in choppy bars continued in all three agitation states (choppy agitated -5.52 %, choppy calm -4.53 %, choppy unknown -5.56 %, each t about -1.2 to -1.3); after rises in choppy bars the excess was +0.00 % (t 0.00, 57 cases).
- **F3:** The choppy-fall continuation is the steadiest pattern seen: on grid offset 0 the short-side excess is +6.40 % per 14 days (t 1.98, 81 cases on 41 days); it is positive on all 14 grid offsets (+2.5 % to +10.7 %, t above 2 on 5 of them); it is positive in 11 of 14 windows and on 10 of 12 coins. It is not graded by the size of the fall (small, mid and large thirds: +7.5 %, +1.0 %, +10.8 %). It is weakly graded by size times smoothness (rank correlation 0.17, p 0.12, on choppy falls). The total move after these falls is near 0 (about -0.6 % to +0.8 % across the choppy agitation states), so a short covers the 0.30 % trade cost only through the unusual move.
- **F4:** The book lost where the coins rose most: in falling agitated bars it gained -11.9 bps a day while 80 % in a position, with the coin up +78.5 bps a day. In falling calm, the one cell where it earned (+6.6 bps), the coin fell -8.0 bps a day.
- **F5:** Next-day returns rise in step with the size of a down day (excess +110 bps after a fall beyond 2 of its own daily swings, +54 bps after 1 to 2, +24 bps after 0.5 to 1, -17 bps on ordinary days; rank correlation 0.086, p 6e-9). The day-summed graded t is only 0.94 (1,078 days), and its strongest cell, falling agitated (+197 bps, t 1.99), repeats the falling agitated long rebounds the map already holds (5 strategies).
- **F6:** Other angles showed nothing that stood out from chance: the weekday next-day means ranged from +18 to +70 bps with no day apart, the next 14 days after rises by smoothness or size had every t under 1.4, and the cut by volatility tercile had every t under 0.9.

## Ideas
- `114-02.g1_choppy-market-slide-continues` (from F2, F3, F1): In a choppy market, the larger and smoother a coin's fall over the past 28 days (its net loss a larger share of its summed absolute daily moves), the more it keeps falling over the next 14 days.

Explorations: `exploration/` (each round's function and its result). Ideas: `ideas/`.
