---
line: 7.g patterns
backtest: 133-06.b2.b1.b3.d1_agitated-crash-day-laggard-bounce_1d
idea tested: 133-06.b2.b1.b3.d1_agitated-crash-day-laggard-bounce
step 5: no effect
step 6: not profitable enough
mode: one call
explorations: 2
cost: 0.4637 USD
---
## Findings
- **F1:** The day after a sharp fall of the whole market, coins rise beyond their normal drift, and the rise grows with the fall. In the bottom decile of the market's one-day move (moves of about −5.5 % or worse), the coins' next day beats their normal drift by +1.34 % (day-clustered t 2.40, 602 cases on 213 days). The next decile (down to about −2.8 %) gives +0.79 % (t 1.95, 216 days). Every decile above gives between −0.56 % and −0.05 % (all |t| < 1.4).
- **F2:** The rebound comes from the market's fall, not from the coin's lag behind the others. On the bottom 20 % of market days, the coins that lagged most rise +1.62 % (t 3.22, 252 days), and those that led most also rise +1.39 % (t 2.94, 243 days). The middle third rises only +0.27 % (t 0.71). On all days, a regression of the next-day excess return on both moves gives the market's move a slope of −0.128 and the coin's own lag only −0.005.
- **F3:** The rebound after a market fall holds in every trend and in both agitation states on the bottom 20 % of market days:
- **F4:** Measured against each coin's recent market swings, the market's fall still predicts a rebound. In the lowest quintile of the market's move divided by its 20-day standard deviation, the next day is +0.92 % (t 2.71, 393 days), against −0.52 % to +0.05 % in the other quintiles.
- **F5:** The rebound after a market fall points the same way in 14 of 18 windows and in all six years:
- **F6:** In a falling market, a day on which the whole market rose strongly is followed by a fall. On the top 20 % of market days in a falling trend, the next day is −1.01 % below drift (t −3.07, 280 cases, 141 days); in a rising trend it is +0.05 % (t 0.12) and in a choppy trend +0.12 % (t 0.24). The same holds in falling calm alone: −1.04 % (t −3.14, 176 cases).
- **F7:** The tested book earned little and from a single window. It held a position on only 3.5 % of the coin-days, at a mean of +1.59 bps a day. The window w17 alone carries 6013 of the roughly 9600 bps summed over the windows, and w18 loses 391 bps.
- **F8:** The size of the market-fall rebound clears the cost of a trade. Per case, +1.34 % in the bottom decile is about 4 times the 0.34 % a trade costs, while the tested idea's own case move was +0.43 %, 1.2 times that cost.

## Ideas
- No ideas: every idea is a discovery

## Discoveries (off the brief's theme: each becomes a brief, `discoveries/`)
- `133-06.b2.b1.b3.d1.g1_market-selloff-next-day-rebound` (from F1, F2, F3, F4, F5, F8): A coin rises over the next day after a day on which the other coins of its market fell together; the deeper their average one-day fall, the larger the coin's next-day rise, whether the coin fell more or less than they did.
- `133-06.b2.b1.b3.d1.g2_falling-market-rally-fade` (from F6): In a falling market, a coin falls over the next day after a day on which the other coins of its market rose together; the larger their average one-day rise, the larger the coin's next-day fall.

Explorations: `exploration/` (each round's function and its result). Ideas: `ideas/`.
