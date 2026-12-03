---
line: 7.a not observable
backtest: 100-02_recovered-fall-weeks-decline_1d
idea tested: 100-02_recovered-fall-weeks-decline
step 5: not observable
step 6: not profitable enough
mode: one call
explorations: 1
cost: 0.2135 USD
---
## Findings
- **F1:** The idea's situation almost never occurs. In the explore half (5,117 coin-days over 5 coins and 16 windows) only 1 bar met all three conditions: a fall of at least 2 usual moves, a close in the upper half of the day's range, and a rising calm regime. That is 0.195 cases per 1,000 coin-days. The full backtest gave 5 cases on 4 days, against the plan's minimum of 30 cases and 30 distinct days.
- **F2:** The close-location condition is the main thing that keeps cases out. Of the 17 falls of at least 2 usual moves in rising calm, only 1 closed in the upper half of its range (5.9 %). Across those 16 measurable falls, the close location averaged 0.26 (median 0.24, 75th percentile 0.29), so large falls in this regime close near their low.
- **F3:** The regime and the shock add to the rarity. Rising calm covers 18.2 % of the coin-days (933 of 5,117), and 10 of the 16 windows hold under 25 such days. Inside it, a fall of at least 2 usual moves happens on 1.8 % of days, about the same as the 1.7 % rate over all days.
- **F4:** Too few coins ran to add cases. Only BTC, ETH, XMR, ZEC and ADA ran in the explore half, and ADA only in w18. TRX, CRV, FIL, DOGE, AAVE, INJ and ATOM gave no bars: CRV, FIL and ATOM are not in the available data, and the others fall mostly outside these windows.
- **F5:** The outcome varies widely from case to case, so 30 cases would be the least needed to read it. The 20-day return after large falls in rising calm has a standard deviation of 18.2 % around a mean of -1.4 % (16 falls). The coin's usual 20-bar move is 21.3 %.
- **F6:** No available data reaches the minimum. All 19 available coins over folds A to D hold at most about 35,000 to 40,000 coin-days after the regime's 475-day warm-up. At the observed rate of 0.2 to 0.5 cases per 1,000 coin-days, that gives about 7 to 19 cases, against the 30 the plan needs.
- **F7:** Another bar size would not help. The idea's times are in days (a one-day fall, a 30-day usual move, a 20-day horizon), and cases are counted once per 20-day grid cell and clustered by day. Hourly bars would add bars but not independent days.

## Ideas
- No ideas: The plan needs 30 cases on 30 distinct days, but every available coin over folds A to D on any bar size would give only about 7 to 19, since a large fall in a rising calm market closes in the upper half of its range only about once per 5,000 coin-days (F1, F2, F6, F7).

Explorations: `exploration/` (each round's function and its result). Ideas: `ideas/`.
