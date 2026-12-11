---
line: 7.g patterns
backtest: 062-01_falling-agitated-wide-high-close-fade_1d
idea tested: 062-01_falling-agitated-wide-high-close-fade
step 5: no effect
step 6: not profitable enough
mode: one call
explorations: 1
cost: 0.2122 USD
---
## Findings
- **F1:** In the explore half, falling agitated bars are followed by a next-day return above the coin's mean, not below it (mean excess +0.43 % per bar, t 1.96, 363 coin-bars). Short positions in this regime work against the drift. Every year agrees except 2019 (−0.22 %, 93 bars), and every coin's mean is positive (+0.28 % BTC to +0.73 % ZEC).
- **F2:** The tested situation does not grade the next day in either direction. By close location, the top fifth minus the bottom fifth gives a Welch t of −0.01 (+0.50 % against +0.51 %). By width against the 20-day range, the widest fifth is +0.74 % against +1.83 % for the narrowest, Welch t −1.48. Every fifth of both has a positive mean excess.
- **F3:** None of the other bar features splits the next day enough to stand out from chance across the 11 graded features examined. These were the 1-day, 5-day and 20-day returns, distance to the 20-day high and low, candle body, 20-day volatility, the short-to-long volatility ratio and relative volume. Their top-minus-bottom-fifth Welch t ranged from −1.48 to +0.80, and no fifth had a negative mean excess below −0.6 %.
- **F4:** By weekday, Tuesday (+1.46 %, t 2.51, 52 bars) and Friday (+0.73 %, t 2.21, 51 bars) are positive. With 7 weekdays and 11 features tested, these are within what chance gives, and they point to the long side, outside this research's short side.

## Ideas
- No ideas: Across 11 graded bar features, weekday, year and coin, no pattern in falling agitated bars points to a next-day fall that stands out from chance (every |t| ≤ 1.5 on the short side). The regime's own next-day drift is upward (+0.43 %, t 1.96), so no short idea in this box is supported.

Explorations: `exploration/` (each round's function and its result). Ideas: `ideas/`.
