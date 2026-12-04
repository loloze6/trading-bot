---
line: 7.a not observable
backtest: 107-02_retest-volume-below-average-rebound_1d
idea tested: 107-02_retest-volume-below-average-rebound
step 5: not observable
step 6: not profitable enough
mode: one call
explorations: 2
cost: 0.3738 USD
---
## Findings
- **F1:** The test found 6 cases on 6 distinct days against the plan's minimum of 20 cases on 20 days, with only 9 active bars. In the explore half, just 1 of the 154 five-day grid cells in the choppy agitated regime (0.65 %) held the plan's close-based situation, and 0 of those had lighter-than-usual volume. The 6 cases' unusual move, -2.82 % with t -1.40, cannot be told from 0.
- **F2:** The regime itself is rare: 154 of 1,127 five-day cells (13.7 %) in the explore half, 8 % of the coins' days, and 92 periods over the whole test. The heavy-volume prior low is common: 486 of 1,127 cells (43 %), 77 of them inside the regime.
- **F3:** The binding filter is the daily close landing within 2 % of the prior 30-day low. Cells where the day's range touched that band numbered 95, against 29 where the close was in it (3.3 times). Inside the regime the gap was 13 cells against 1 (13 times), so on daily bars most intraday returns to the low are missed by the close-only reading.
- **F4:** Light volume shrinks the situation further: only 5 of 32 situation bars traded below their 20-day mean volume, and none of those 5 fell in the choppy agitated regime.
- **F5:** Only 5 of the 12 named coins ran in the explore half (ETH, LTC, XMR, XRP, ZEC; the regime-situation cell came from LTC alone). ALGO, GRT and ATOM are not in the data available. On daily bars, the 19 available coins over the four folds give roughly one and a half to two times the coin-years that produced the 6 cases, about 10 to 12 cases, still under 20.
- **F6:** Cases on daily bars are noisy against their size: the coins' usual 5-day move is 11.22 %. The 5 light-volume retest cells outside the regime had 5-day returns spread from about +5 % to +14 %. Twenty or more cases are needed before a t of 2 is reachable.

## Ideas
- `107-02.a1_light-retest-hourly-all-coins` (from F1, F2, F3, F5): In a choppy, agitated market, when a coin returns to the area of its past 30 days' heavy-volume low without closing well below it, the price rises over the next 5 days. The lighter the retest day's volume compared with the coin's average daily volume over the past 20 days, the larger the rise.

Explorations: `exploration/` (each round's function and its result). Ideas: `ideas/`.
