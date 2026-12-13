---
line: 7.e profitable but not proven
backtest: 036-01.g1_falling-agitated-scaled-fall-rebound_1d
idea tested: 036-01.g1_falling-agitated-scaled-fall-rebound
step 5: inconclusive
step 6: profitable enough
mode: one call
explorations: 2
cost: 0.5784 USD
---
## Findings
- **F1:** The book's gain is mostly the coins' own rise inside the regime. Holding the coins on the regime's days earned +60.8 bps a day. The book earned +23.7 bps a day net (+25.1 bps gross), of which +8.3 bps is the market's own rise and +16.9 bps is timing, while it was in a position on 73 % of those coin-days.
- **F2:** The tested one-day situation does not carry the gain. On the 3-day non-overlapping grid in the regime, the slope of the excess return on the scaled one-day fall has t 0.57 (99 cases). The top third of falls earned +162 bps excess against +176 bps for the bottom third. At 5 days the slope's t is -0.63.
- **F3:** A fall scaled by the usual daily swing does grade the rebound when it is read over three days. In the regime, the 3-day scaled fall predicts the next 3 days with slope t 1.39 (99 cases): the top third earned +341 bps excess against +11 bps for the bottom third. It predicts the next 5 days with t 1.63 (61 cases): +405 bps against -15 bps.
- **F4:** A deeper 30-day scaled fall grades the 10-day rise in the regime. The slope's t is 1.94 (31 cases); the top third earned +895 bps excess against -310 bps for the bottom third. The 20-day drawdown scaled by the swing gives a similar slope, t 1.81: +1275 bps against -65 bps.
- **F5:** The book earned only late in a falling agitated period, not at its start. In the first 10 days of a period it earned -6.3 bps a day (111 coin-days); in days 10 to 20 it earned +7.6 bps. In days 20 to 40 it earned +38.2 bps, and in days 40 to 80 +65.1 bps (63 coin-days), with positions growing from 0.16 to 0.36.
- **F6:** The gain is concentrated in one window and a few trades. Window w17 (2021) holds 0.57 of the 0.94 summed daily book return, and leaving it out drops the mean from 23.7 to 14.1 bps a day. The 10 best of 196 trades carry 224 of the 355 summed net trade percent.
- **F7:** The book's own signal days do better than the days it holds on. Days with a fresh signal earned +41.4 bps gross (185 coin-days), against +10.8 bps on held-on days without a signal (209). The coin itself rose +71.4 bps (t 2.11) on signal days and +51.4 bps (t 1.71) on the others.

## Ideas
- `036-01.g1.e1_scaled-three-day-fall-rebound` (from F2, F3, F7): In a falling, agitated market, the larger a coin's fall over the last three days against its 30-day daily swing, the larger its rise over the next five days.
- `036-01.g1.e2_deep-month-fall-ten-day-rebound` (from F4, F1, F6): In a falling, agitated market, the larger a coin's fall over the last 30 days against its 30-day daily swing, the larger its rise over the next ten days.
- `036-01.g1.e3_aged-agitated-decline-rebound` (from F5, F1): In a falling, agitated market, the longer the coin has stayed in that market, counted in days, the larger its rise over the next five days.

Explorations: `exploration/` (each round's function and its result). Ideas: `ideas/`.
