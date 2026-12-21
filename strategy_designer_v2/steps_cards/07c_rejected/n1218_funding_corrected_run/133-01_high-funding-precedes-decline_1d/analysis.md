---
line: 7.c no effect
backtest: 133-01_high-funding-precedes-decline_1d
idea tested: 133-01_high-funding-precedes-decline
step 5: no effect
step 6: not profitable enough
mode: one call
explorations: 2
cost: 0.3620 USD
---
## Findings
- **F1:** The market went the other way from the idea. On the 5-day non-overlapping grid, days with funding above its 90-day usual level were followed by a 5-day excess return of +1.36 % (t 1.58, 194 cases). Days with funding below usual were followed by -1.39 % (t -1.65, 189 cases). Step 5's check also failed in the same direction: when the forecast was at or below -10, the mean excess return was +0.91 %, with a slope t of -1.34 in the idea's direction over 352 days.
- **F2:** The effect grows with the size of the funding gap, again in the persistence direction. The top fifth of the standardised gap was followed by +1.82 % over 5 days and the bottom fifth by -1.12 %. Over 10 days the split widens to +4.74 % against -4.34 % (Welch t 2.06). Measured on funding's own spread, the 5-day top-fifth minus bottom-fifth gap is +3.48 % against -0.64 % (Welch t 2.00). The day-clustered slopes stay positive but weak: t 0.81 at 5 days, 0.91 on the spread measure and 0.72 at 10 days.
- **F3:** The persistence is broad rather than coming from one coin or regime. The 5-day slope is positive on 7 of 9 coins: ADA t 1.59, DOGE t 1.51, TRX, ATOM, ZEC, FIL and ALGO. Only XMR (t -1.33) and LTC (t -0.01) do not show it. It is also positive in every trend (rising t 0.54, falling t 0.21, choppy t 0.94) and in 3 of 4 windows (w17 t -0.62).
- **F4:** Funding's rise above usual moves with the coin's recent rise. The gap correlates 0.37 with the past 5-day return and 0.33 with the past 20-day return. The persistence is concentrated after rises: the 5-day slope is t 1.60 when the past 5 days were up (high-gap excess +2.35 %) and t -0.08 when they were down. By terciles of the past 5-day return, the clustered t is 1.12 for up, 1.14 for middle and -0.44 for down.
- **F5:** The book lost because it was short on the side that kept rising. Its Sharpe was -1.01, its yearly return -30 % and it lost -12.59 bps per day in a position. The total move per case was -0.87 % against a trade cost of 0.32 %, so the idea's own side cost about 2.8 times a trade's cost per case.

## Ideas
- `133-01.c1_crowded-funding-positioning-persists` (from F1, F2, F3, F5): The further a coin's perpetual funding over the last day rises above its own usual level over the past 90 days, the more the coin's price rises over the next 5 days; the further it falls below that level, the more the price falls.
- `133-01.c2_funding-backed-rally-keeps-going` (from F4, F1, F2): After a coin's rise over the last 5 days, the further its perpetual funding over the last day rises above its own usual level over the past 90 days, the more the coin's price keeps rising over the next 5 days.

Explorations: `exploration/` (each round's function and its result). Ideas: `ideas/`.
