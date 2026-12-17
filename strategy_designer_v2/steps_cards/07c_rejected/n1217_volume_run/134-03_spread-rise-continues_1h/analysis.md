---
line: 7.c no effect
backtest: 134-03_spread-rise-continues_1h
idea tested: 134-03_spread-rise-continues
step 5: no effect
step 6: not profitable enough
mode: one call
explorations: 2
cost: 0.4248 USD
---
## Findings
- **F1:** The tested situation shows no continuation: 24h rises in the most even third of volume concentration earn -0.024 % against the coin's drift over 48h (t -0.03, 727 cases). The verdict's own measure is +0.03 % (t 0.16, 5846 grid cases), and the size reading is -0.17 % per case (t -1.24).
- **F2:** The large rises the brief cares about show the same: in the top third of rise size, even-volume rises earn +0.77 % (t 0.50, 242 cases) over 48h and burst-made rises -1.09 % (t -1.37, 198 cases). The direction matches the brief, but neither side can be told from zero.
- **F3:** The tested idea does not hold in any part of the data. Even-volume rises earn -0.91 % (t -1.67) over 48h in a choppy trend and +0.34 % (t 0.67) in a falling one. By coin they range from -1.74 % (DOGE) to +0.59 % (ZEC), all with |t| < 1.4. By year they are negative in 2018 to 2021 (-1.02 % to -0.01 %), positive only in 2017 (+6.28 %, 77 cases).
- **F4:** What the market did instead is take back large 24h falls, graded by the fall's size. Excess returns run from -1.42 % (t -2.73) over 48h after the smallest fifth of falls to +1.46 % (t 2.02) after the largest fifth, and +1.72 % (t 3.06) over 24h. In a regression of the 48h return on standardised fall size and evenness, fall size carries +0.79 % (t 2.51) and evenness +0.03 % (t 0.11).
- **F5:** Among large falls (top 40 %), the rebound comes on even and mid-concentrated volume and not on bursts, the opposite of the brief's reasoning. Over 24h these earn +1.26 % (t 2.18) and +1.29 % (t 2.44) against +0.39 % (t 0.83) for bursts; over 48h, +1.52 % (t 1.97) and +1.31 % (t 1.96) against +0.37 % (t 0.63). Falls with the top two hours under half the day's volume rebound +1.08 % over 24h (t 2.75, 664 cases).
- **F6:** The large-fall rebound comes on heavy days: in the top size third, the highest third of 24h volume relative to its month earns +2.01 % over 24h (t 3.62) and +2.16 % over 48h (t 2.96). The lowest third earns -0.62 % (t -0.88) and -0.10 %.
- **F7:** The rebound is missing in calm markets. Large falls earn +0.03 % (t 0.07) over 24h when the agitation is calm, against +1.46 % (t 1.84) when agitated and +1.37 % (t 2.98) when unknown.
- **F8:** The large-fall rebound shows in every year, with 24h means from +0.50 % to +4.76 %. It is positive over 24h on 9 of 10 coins, with ZEC +1.52 % (t 2.68) and XRP +1.07 % (t 1.97) the steadiest.
- **F9:** The 48h rebound after the largest falls (+1.46 % in F4) is about 4 times the 0.34 % a trade cost this backtest. The tested idea's total move was +0.14 % per case, 0.4 times that cost.

## Ideas
- `134-03.c1_spread-fall-rebounds-next-day` (from F4, F5, F8, F9): When a coin's 24-hour fall is made on volume spread evenly across many of the day's hours, the price rises back over the next day, and it rises back more the larger the 24-hour fall was against the coin's usual daily swing.
- `134-03.c2_agitated-spread-fall-rebounds` (from F4, F5, F7): In an agitated market, when a coin's 24-hour fall is made on volume spread evenly across many of the day's hours, the price rises back over the next day, and it rises back more the larger the 24-hour fall was against the coin's usual daily swing.

Explorations: `exploration/` (each round's function and its result). Ideas: `ideas/`.
