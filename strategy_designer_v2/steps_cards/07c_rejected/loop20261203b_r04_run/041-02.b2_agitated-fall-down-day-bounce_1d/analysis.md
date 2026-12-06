---
line: 7.c no effect
backtest: 041-02.b2_agitated-fall-down-day-bounce_1d
idea tested: 041-02.b2_agitated-fall-down-day-bounce
step 5: no effect
step 6: not profitable enough
mode: one call
explorations: 2
cost: 0.3850 USD
---
## Findings
- **F1:** The rebound is real but takes longer than the plan's one day. On falling agitated down-days, the excess return after the largest third of falls (scaled by the 30-day average range) is +1.81 % over 1 day (t 1.94), +3.06 % over 2 days (t 3.24) and +4.28 % over 3 days (t 3.25). The t-statistics cluster cases by day: 54 cases on 30 days. The mid and small thirds give +0.02 % and -0.11 % over 2 days, and -0.18 % and -0.51 % over 3 days.
- **F2:** On non-overlapping grids the effect sits in the largest falls only and builds past day one. The biggest-fall sixth earns +1.80 % excess over 1 day (t 3.27, n 62), +3.48 % over 2 days (t 2.50, n 27) and +7.96 % over 3 days (t 3.11, n 15). The other five sixths range from -0.21 % to +0.72 % over 1 day. A linear one-day slope therefore dilutes the effect: the slope on fall size is t 1.78 on 165 down days, and the verdict reported t 0.89.
- **F3:** The biggest-third falls rebound on every coin and in every year, though each subgroup alone has a t below 2. Next-day excess by coin: BCH +1.63 %, LTC +1.47 %, XMR +2.28 %, XRP +1.72 %, ZEC +2.81 %. By year: 2020 +1.95 % and 2021 +1.86 %. Earlier and later windows give +1.86 % and +1.76 %.
- **F4:** Scaling the fall by the 30-day standard deviation of daily returns grades the next day better than the average range does. The next-day slope on the return-scaled fall is t 2.35 (correlation 0.156), against t 1.78 (correlation 0.138) for the range-scaled fall.
- **F5:** Mostly the long side reverses, which differs from the brief's symmetric claim. The largest up-days are followed by -0.75 % excess the next day (t -1.74, n 64). That is weaker than the +1.80 % after the largest falls, and over 2 to 5 days the largest up-days are followed by gains of +0.61 % to +5.28 %, not give-backs.
- **F6:** The move caught after big falls is far larger than a trade's cost of 0.33 %. The total next-day move is +2.15 % (t 2.31), and the excess move is +3.06 % over 2 days and +4.28 % over 3 days. The one-day size of +0.06 % per case in the verdict comes from averaging in the many small falls, where nothing happens.

## Ideas
- `041-02.b2.c1_agitated-fall-three-day-bounce` (from F1, F2, F3, F6): In a falling, agitated market, the larger a one-day fall against the coin's 30-day average daily range, the larger the rise over the next three days.
- `041-02.b2.c2_return-scaled-fall-two-day-bounce` (from F1, F4, F6): In a falling, agitated market, the larger a one-day fall against the coin's 30-day standard deviation of daily returns, the larger the rise over the next two days.

Explorations: `exploration/` (each round's function and its result). Ideas: `ideas/`.
