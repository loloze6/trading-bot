---
line: 7.e profitable but not proven
backtest: 138-01.e1_choppy-heavy-volume-fall-size-rebound_1d
idea tested: 138-01.e1_choppy-heavy-volume-fall-size-rebound
step 5: inconclusive
step 6: profitable enough
mode: one call
explorations: 2
cost: 0.6590 USD
---
## Findings
- **F1:** The book's gain is not the market's rise: on its 1,226 choppy days it earns 9.12 bps a day, of which the position times the coin's mean daily return accounts for only 3.15 bps, leaving about 6 bps of timing, with a Sharpe of 1.07 on those days.
- **F2:** The gain is spread out. Every coin with several windows adds: LTC +3.07, XRP +1.86, ZEC +1.69, ATOM +1.02, DOGE +0.91 and BTC +0.64 bps a day. 13 of 17 windows are positive. The top 20 of 290 trades carry 49 % of the summed trade result, and 68 % of trades win.
- **F3:** The heavy-volume down day carries the effect, not the quiet one. In choppy markets the 2-day excess return after a down day on volume of at least 1.5 times its 20-day mean is +2.67 % (t 2.98, 117 days). Mid volume gives +0.28 % (t 0.36). Quiet volume gives −0.07 % (t −0.14).
- **F4:** The volume ratio grades the choppy rebound in steps. By volume-ratio quintile the 2-day excess runs −0.37, −0.44, +0.67, +0.66 and +2.50 % (top quintile t 2.68, 110 days). The slope of the excess on the log volume ratio has a t of 2.85 at 2 days, 2.42 at 1 day and 2.23 at 3 days.
- **F5:** The fall's size alone, which is what the test graded, does not grade the rebound among heavy-volume choppy down days. Its slope has a t of 0.98 at 2 days and 1.03 at 3 days. The tested slope on the fall-only forecast had a t of 1.74.
- **F6:** The fall and the volume compound, as the brief claims, and most sharply over the next day. Large falls on volume above 2.5 times average rebound +4.14 % over 2 days (t 3.00, 32 days), while large falls on volume below average rebound +0.02 % (t 0.02). The excess regressed on the fall times the volume ratio has a t of 5.93 at 1 day and 3.01 at 2 days.
- **F7:** The volume grading lives in the choppy market only. The 2-day slope on the log volume ratio after down days has a t of 2.85 in choppy markets, against 0.97 in falling and 0.67 in rising markets. Heavy-volume falls rebound +0.61 % (t 0.96) in falling markets.
- **F8:** The heavy-volume choppy rebound is positive in every year from 2016 to 2021. The 2-day excess ranges from +0.34 % to +4.75 %, with 2021 at t 2.72 and 2018 at t 1.77. It is positive on every coin with enough cases, with XRP at +4.21 % (t 2.46) and ATOM at +5.62 % (t 1.99).

## Ideas
- `138-01.e1.e1_choppy-volume-graded-fall-rebound` (from F3, F4, F5, F7, F8, F1): In a choppy market, the rise over the next two days after a down day grows with the day's volume against its 20-day average: the heavier the volume, the larger the rebound.
- `138-01.e1.e2_choppy-fall-times-volume-rebound` (from F6, F3, F7, F2): In a choppy market, the rise over the next day after a down day grows with the product of the day's fall, measured in its 20-day swing, and its volume against its 20-day average: a large fall on heavy volume rebounds far more than either alone.

Explorations: `exploration/` (each round's function and its result). Ideas: `ideas/`.
