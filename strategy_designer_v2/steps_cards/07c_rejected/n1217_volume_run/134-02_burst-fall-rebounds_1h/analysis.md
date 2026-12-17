---
line: 7.c no effect
backtest: 134-02_burst-fall-rebounds_1h
idea tested: 134-02_burst-fall-rebounds
step 5: no effect
step 6: not profitable enough
mode: one call
explorations: 2
cost: 0.4335 USD
---
## Findings
- **F1:** The tested rebound is not there: a 24-hour fall with its volume packed into its busiest hours earns an unusual move of -0.12 % per case over 48 hours (t -0.73, 2094 days, 5007 cases), and on my own grid of falls in the top third of top-2 volume share it earns -0.245 % (t -0.64, 464 days). Even the largest falls with a high share give only +0.22 % (t 0.34), and this effect is far below the 0.34 % a trade costs.
- **F2:** The market does the reverse of the theory. On large 24-hour moves (each coin's top third of |24h return|), the more the volume sits in the two busiest hours, the more the move continues rather than reverses. Over 12 hours the continuation is higher by 1.03 % for falls (Welch t 3.28) and 1.06 % for rises (t 2.26), in the high-share third against the low-share third. For falls the gap is +0.40 % over 6 hours (t 2.36) and +1.65 % over 24 hours (t 2.60), and it fades by 48 hours (+0.96 %, t 0.87).
- **F3:** It is the evenly spread large falls that rebound. A large fall in the low-share third moves -1.01 % against its own direction over 12 hours (t -2.16, 406 days) and -2.32 % over 24 hours (t -2.31, 248 days); the 24-hour figure is about seven times the 0.34 % cost of a trade. In the same lowest-share group, a large fall followed by 48 hours moves -1.75 % (t -1.60).
- **F4:** The volume shape adds something beyond the day's total volume. In a regression of the excess forward return on the standardised 24h return, top-2 share, relative 24h volume and their products, the term "24h return × top-2 share" has t 11.29 over 12 hours, 2.16 over 24 hours and 0.75 over 48 hours, alongside "24h return × relative volume" (t 7.11, 3.88, 1.20). The 24h return alone points to reversal (t -6.44 over 24 hours, -3.92 over 48 hours).
- **F5:** Large rises made in bursts keep rising. In the high-share third they continue +0.90 % over 12 hours (t 2.13, 463 days) and +0.26 % over 6 hours (t 1.96), while large falls made in bursts do nothing over 12 hours (+0.03 %, t 0.10).
- **F6:** The burst-continuation is spread across coins and periods, not one case. Over 12 hours, high-share large moves continue in 8 of 10 coins and in 4 of 5 years (2017 to 2021), and are positive in window groups w1–9 (+0.62 %, t 1.65), w10–13 (+0.18 %) and w14–16 (+1.23 %), but not in w17–18 (-0.04 %). In w17–18 the low-share reversal is strongest (-1.31 %, t -2.29).

## Ideas
- `134-02.c1_evenly-spread-fall-rebounds` (from F3, F2, F4): When a coin's 24-hour fall is made on volume spread evenly across the day's hours, the price rebounds over the next day, and it rebounds more the larger the fall and the smaller the share of the day's volume held by its one or two busiest hours.
- `134-02.c2_burst-rise-keeps-rising` (from F5, F2, F6): When a coin's 24-hour rise is made with most of the day's volume packed into its one or two busiest hours, the price keeps rising over the next 12 hours, and it rises more the larger the rise and the larger the share of the day's volume those busiest hours hold.
- `134-02.c3_burst-moves-continue-intraday` (from F2, F4, F6): After a coin's large 24-hour move, the price follows that move over the next 12 hours more strongly, the larger the move and the larger the share of the day's volume held by its one or two busiest hours: a rise is followed by further rise, a fall by further fall.

Explorations: `exploration/` (each round's function and its result). Ideas: `ideas/`.
