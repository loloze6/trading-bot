---
line: 7.d confirmed, not profitable
backtest: 103-02.b1_scaled-sharp-fall-rebound_1d
idea tested: 103-02.b1_scaled-sharp-fall-rebound
step 5: confirmed
step 6: not profitable enough
mode: one call
explorations: 2
cost: 0.4578 USD
---
## Findings
- **F1:** The edge sits only in the deepest falls. Among the 358 signal bars in the explored windows, the top forecast quintile (mean forecast 16.7) is followed by a next-day excess return of +2.85 % (t 2.58, 72 cases). The four lower quintiles give +0.56 %, -0.06 %, +0.77 % and +0.93 %, all with t under 1.6. Yet the book trades all of them, changing its allocation by 0.216 on average per signal bar against a trade cost of 0.27 %.
- **F2:** The shallow signals are what weakens the book's gain against holding. The bottom 60 % of signals earned -0.35 % excess in 2020 (92 cases) and +0.13 % in 2019. The top 40 % earned between +0.84 % and +3.40 % excess in every year from 2017 to 2021, the largest group being 2020 at +1.76 % (49 cases).
- **F3:** A fall spread over two days carries the effect, graded. On down days in the regime, the 2-day return scaled by the 90-day swing gives next-day excess returns of +1.96 % (t 2.13) in its deepest quintile and +1.43 % (t 2.26) in the next. The three shallower quintiles give +0.18 %, -1.84 % and -0.79 %.
- **F4:** A fall on the day before strengthens the signal without being an effect of its own. Signal days that follow a down day earn +1.48 % excess (t 2.54, 154 cases), against +0.66 % (t 1.40, 202) when the day before was up. Regime days that follow a down day but carry no signal earn -0.34 % (t -0.86, 209). The deepest quartile of the previous day's return gives +2.36 % (t 3.00, 89) on signal days.
- **F5:** A falling 10-day return strengthens the rebound, and the condition alone loses. Signal days in the lowest quartile of the 10-day return (mean -28 %) earn +2.64 % excess (t 2.33, 83 cases), against +0.61 % to +0.92 % in the other quartiles. The same quartile without a signal earns -0.87 % (t -1.47, 98 cases). On held coin-days of that quartile the book earned +1.31 % a day, against +0.24 % to +0.38 % elsewhere.
- **F6:** The book's deepest fall gives the Calmar its numbers. Measured on the regime days of the explored windows, it fell 11.6 % over 12 days, from w12 to w13, losing 0.78 % a day while the coins it was in lost 3.75 % a day. This is a slide in which one-day falls kept being bought. The F3 to F5 conditions (a fall extended over days and already deep) are where the next-day rebound is largest, and they are not that pattern of isolated small falls.

## Ideas
- `103-02.b1.d1_two-day-scaled-fall-rebound` (from F3, F4, F1): In a choppy, agitated market, the larger a coin's fall over the last two days, measured against its own usual daily swing over the past 90 days, the larger its rise over the next day.
- `103-02.b1.d2_sharp-fall-after-slide-rebound` (from F5, F6, F1): In a choppy, agitated market, on a day a coin falls after its 10-day return has already fallen, the larger that day's fall measured against the coin's own usual daily swing over the past 90 days, the larger its rise over the next day.
- `103-02.b1.d3_convex-sharp-fall-rebound` (from F1, F2): In a choppy, agitated market, on a day a coin falls, the next day's rise grows more than in proportion to the fall measured against the coin's own usual daily swing over the past 90 days, so that the deepest scaled falls carry most of the rebound.

Explorations: `exploration/` (each round's function and its result). Ideas: `ideas/`.
