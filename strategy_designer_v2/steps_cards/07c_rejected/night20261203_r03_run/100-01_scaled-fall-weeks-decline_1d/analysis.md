---
line: 7.c no effect
backtest: 100-01_scaled-fall-weeks-decline_1d
idea tested: 100-01_scaled-fall-weeks-decline
step 5: no effect
step 6: not profitable enough
mode: one call
explorations: 2
cost: 0.4403 USD
---
## Findings
- **F1:** In rising calm markets the coin rebounds over the days after a down day instead of declining: over 3 days the short-side unusual move after the largest fall of each 3-day cell is -1.84 % (t -4.53, 222 cases), -2.71 % after falls beyond 1 usual daily move (t -3.52, 78 cases), and still -2.26 % over 5 days (t -3.62, 155 cases). The rising calm grid baseline is only -0.35 % over 3 days (t -0.85, 304 cases) and -0.96 % over 1 day (t -1.01, 924 cases); measured on the coin's return, down days are followed by +0.97 % over 3 days (111 cases) and up days by -0.01 % (193 cases).
- **F2:** The rebound starts on the next day and is larger after larger falls: over 1 day the short-side unusual move is -0.75 % after falls beyond 1 usual move (t -2.03, 87 cases) and -1.25 % after falls beyond 2 (t -2.26, 20 cases), against -0.06 % after smaller falls (t -0.28, 269 cases); the slope on the fall's size is -0.0041 (t -1.49). Over 3 days the rebound is not ordered by the fall's size (+2.35 %, +0.51 %, +4.25 %, +2.00 %, +0.81 % from the largest bucket of falls to the smallest).
- **F3:** The tested 20-day horizon mixes this rebound with what follows. Over 20 days from the fall, the short-side unusual move is -0.96 % for all falls (t -0.27, 45 cases) but +6.75 % after falls beyond 2 usual moves (t 1.50, 16 cases), with a positive slope on the fall's size of 0.052 (t 1.36). This fits the tested measure's -1.66 %, whose 171 cases are mostly small falls.
- **F4:** Measured from 5 days after the fall, so past the rebound, the decline appears and grows with the fall. Over the next 20 days the short-side unusual move is +5.31 % for all falls (t 1.18), +6.66 % beyond 1 usual move (t 1.41, 30 cases) and +16.15 % beyond 2 (day-clustered t 2.50, 15 cases), with a slope on the fall's size of 0.054 (t 1.10). Started 3 days after the fall, the move beyond 2 usual moves is +13.66 % (t 2.04, 15 cases).
- **F5:** The weeks-long decline after falls beyond 1 usual move depends on the window and the coin. The coin's 20-day unusual move is -28.6 % in w13, -13.0 % in w11 and -5.9 % in w18, but +8.4 % in w14, +18.2 % in w15 and +7.8 % in w3. It is -5.4 % on ETH (13 cases) but +1.7 % on BTC (13 cases).
- **F6:** Rising calm carries a strong upward drift that a short fights. Its 20-day non-overlapping return is +8.54 % (45 cases), against +4.48 % elsewhere (199 cases), and the short-side unusual move on its grid is -4.11 % (t -1.05). Only 5 of the 12 coins appear in the explore half.

## Ideas
- `100-01.c1_delayed-slide-after-large-fall` (from F1, F2, F3, F4): In a rising, calm market, the larger a one-day fall is against the coin's 30-day usual daily move, the larger the coin's decline over the 20 days that start 5 days after the fall, once the brief rebound that follows the fall has passed.

Explorations: `exploration/` (each round's function and its result). Ideas: `ideas/`.
