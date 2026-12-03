---
line: 7.e profitable but not proven
backtest: 063-01.d2.e1.e1.e1.e2.e2.e1_calm-big-day-five-days_1d
idea tested: 063-01.d2.e1.e1.e1.e2.e2.e1_calm-big-day-five-days
step 5: no effect
step 6: profitable enough
mode: one call
explorations: 2
cost: 0.4057 USD
---
## Findings
- **F1:** The book's mean daily gain on its 547 regime days is 44.6 bps (t 2.74), and 26.4 bps of it (t 36.2) is the market's own rise (the position held × the coin's mean daily return), so about 59 % comes from being long a rising coin; timing adds only 18.2 bps (t 1.12), and simply holding the same coins on the same days earns 40.0 bps (t 2.32).
- **F2:** The gain is concentrated: windows w14 and w15 carry 1.79 and 1.50 of the 4.1 summed position-day gain, while w13 loses 0.51 and w4 loses 0.25; the top 10 of 334 trades make 1,233 of the 2,749 summed net percent (45 %), with only 53 % of trades winning; ZEC earns 138 bps a day over just 57 days, against 44 bps for BTC over 365.
- **F3:** The continuation lives only in the largest swing-scaled up days, and over a week or more, not the next days: inside rising calm, days with a rise above one usual daily swing are followed by an unusual move of +0.32 % at 1 day (t 0.57) and −0.08 % at 3 days (t −0.08), but +10.1 % at 5 days (t 2.35, 22 cases) and +15.0 % at 10 days (t 2.11, 11 cases).
- **F4:** The response is convex rather than linear: at 5 days the up days split into terciles of their scaled rise give an unusual move of +0.87 % (low, t 0.60), −0.32 % (middle, t −0.24) and +7.45 % (high, t 1.85); at 10 days the same terciles give −0.30 %, +1.23 % and +15.0 % (t 1.74).
- **F5:** The plan's forecast, standardised against its own last 60 values, hides the effect: the 5-day slope of the unusual move on the forecast has a day-clustered t of only 1.08 (188 cases), whereas on the raw day move in usual swings it reaches t 1.86 (157 cases, 91 days; t 3.25 unclustered), and t 1.47 at 10 days; the lowest t with one window left out is still 1.51.
- **F6:** The 5-day slope on the raw scaled day move is positive on every coin, but it is near zero on BTC (+0.09 % per swing, t 0.17, 61 cases) and large on the smaller coins (ETH +2.1 %, XMR +2.8 %, XRP +11.9 %, ZEC +14.0 % per swing, t 1.25 to 1.80); it is positive in each year with cases: 2016 (+0.08 %), 2019 (+4.0 %, t 2.20), 2020 (+2.9 %) and 2021 (+3.8 %).

## Ideas
- `063-01.d2.e1.e1.e1.e2.e2.e1.e1_calm-rise-outsized-day-convexity` (from F3, F4, F5, F6): In a rising, calm market, a coin's one-day rise that is exceptionally large against its usual daily swing is followed by a rise beyond its normal drift over the next 10 days. That rise grows faster than the size of the day, so that ordinary up days carry almost nothing and the largest ones carry most of the move.

Explorations: `exploration/` (each round's function and its result). Ideas: `ideas/`.
