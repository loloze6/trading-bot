---
line: 7.g patterns
backtest: 133-01.c1.d1_rising-market-lag-rebounds-next-day_1d
idea tested: 133-01.c1.d1_rising-market-lag-rebounds-next-day
step 5: inconclusive
step 6: not profitable enough
mode: one call
explorations: 3
cost: 0.5933 USD
---
## Findings
- **F1:** The lag's rebound lives in agitated markets only: in the agitated regime the coins in the most-lagging fifth of the day's gap to the market (gap scaled by its usual size) beat their mean next-day return by +1.15 % (t 2.92, 394 cases), against -0.23 % (t -0.85, 461 cases) for the same fifth in calm markets, and +0.42 % (t 1.81) over all regimes together.
- **F2:** Inside the agitated regime the rebound grows with the lag: next-day excess is -0.23 % (t -0.77, 525 cases) for a lag of 0 to 0.5 usual gaps, then +0.46 % (0.5 to 1), +0.70 % (1 to 1.5), +1.40 % (1.5 to 2, t 2.67, 90 cases) and +1.93 % (2 to 3, t 1.84, 50 cases). Each step above 0.5 usual gaps pays more than a trade's 0.34 % cost.
- **F3:** The agitated lag effect holds across trends and years but not everywhere. The most-lagging fifth earns +1.59 % next day in choppy markets (t 2.21, 121 cases), +1.03 % in rising (t 1.98, 241 cases) and only +0.13 % in falling (t 0.24, 86 cases). It is positive in 2017, 2020 and 2021 (t 1.81, 1.85, 2.18) and negative in 2018 (-2.98 %, t -1.74, 19 cases). Over two days the same fifth earns +1.58 % (t 2.13, 224 non-overlapping cases).
- **F4:** In agitated markets a lag of at least one usual gap rebounds more when the market itself fell that day: +1.88 % next day (t 2.47, 148 cases) against +0.57 % (t 1.28, 221 cases) when the market rose. The coins with their own fall of at least one usual move also rebound more: +1.80 % (t 2.23) with a large lag, and +1.59 % (t 2.43) with a lag under one usual gap.
- **F5:** The tested idea's rising regime mixes calm days that dilute the effect. In calm markets a lag of at least one usual gap earns nothing the next day in any trend (rising +0.08 % t 0.13, choppy -0.05 %, falling -0.27 %). This is why the book's per-case move (+0.24 % total, 0.7 times the cost) did not pay.
- **F6:** The shared part of the move is not reliably given back either. Regressing next-day excess return on the day's gap and the market's return, with day-clustered errors, gives a gap slope of +0.02 (t 0.43) and a market slope of -0.09 (t -1.78) over 6687 cases on 1794 days. Linearly, neither part reverses beyond noise: the reversal sits only in the tail of large lags in agitated markets (F1, F2).

## Ideas
- `133-01.c1.d1.g1_agitated-market-lag-rebounds` (from F1, F2, F3, F5): In an agitated market, when a coin's one-day return falls short of the crypto market's average one-day move, the coin rises over the next day, and the further it fell behind the market that day, relative to its usual gap from the market, the larger the rise.
- `133-01.c1.d1.g2_agitated-down-day-overshoot-rebounds` (from F4, F1, F2): In an agitated market, on a day the crypto market falls, a coin that falls further than the market rises over the next day, and the larger its shortfall against the market that day, relative to its usual gap from the market, the larger the rise.

Explorations: `exploration/` (each round's function and its result). Ideas: `ideas/`.
