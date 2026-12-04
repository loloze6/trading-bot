---
line: 7.g patterns
backtest: 104-02_up-day-open-at-low_1d
idea tested: 104-02_up-day-open-at-low
step 5: inconclusive
step 6: not profitable enough
mode: one call
explorations: 3
cost: 0.5971 USD
---
## Findings
- **F1:** In choppy agitated bars (non-overlapping 3-day grid), the lower the close sits in its 10-day high-low range, the larger the 3-day return above the coin's normal drift. The day-clustered slope of the standardised excess return on that position is -0.62 (t -2.04, 247 cases, 156 days; Spearman -0.21). By quintile, the lowest fifth earns +4.04 % excess (t 1.70) and the highest fifth -1.84 % (t -1.61). By tercile, the bottom third earns +3.29 % against -0.05 % and -0.78 % for the other two.
- **F2:** The bottom tercile of the 10-day range position beats the top tercile on 5 of the 6 coins in the regime: BTC +1.90 % vs -1.98 %, XMR +6.36 % vs -2.00 %, XRP +3.18 % vs -10.31 %, ZEC +4.98 % vs -2.74 %, ETH +3.09 % vs +0.45 %. LTC is the exception (+1.62 % vs +3.55 %). The bottom tercile's excess is positive on all 6 coins.
- **F3:** The 10-day range effect is strongest after down days. There the slope is -0.89 (t -2.55, 104 cases, 78 days; Spearman -0.32), against -0.58 (t -1.20, 143 cases) after up days.
- **F4:** The 10-day range effect holds its sign across horizons and grid offsets, with every one of the 45 slopes read negative. It shows from 1 day (pos7 t -2.17, 756 cases) to 5 days (pos10 t -2.17 at one offset), and on 7-, 10- and 14-day ranges. Outside the regime the sign flips: slope +0.28 (t 2.16, 2172 cases), so in other markets the coin continues near its range high.
- **F5:** The 10-day range effect is not stable in time. From 2020 on, the slope is -0.95 (t -2.60, 189 cases). Up to 2019 it is +0.55 (t 0.92, 58 cases). With about a dozen angles looked at, F1 to F4 is a moderate pattern, not a decisive one.
- **F6:** The tested shape carries no information in this sample. Among choppy agitated up days, the open's place in the day's range has a slope of -0.10 (t -0.24, 150 cases), and its quintiles show no order. The day's close location gives t -1.02 overall and -0.98 on up days. This matches the verdict's unusual move of -0.31 % (t -0.77), with a total move of +0.25 % per case, 0.9 times the 0.27 % cost of a trade.
- **F7:** The book leans toward the losing side of F1. It holds a position on 95 % of top-tercile cases (mean forecast 7.8) but only 70 % of bottom-tercile cases (mean forecast 3.3). Its sizing is largest where the excess 3-day return is -0.78 % and smallest where it is +3.29 %. That fits its Sharpe falling 0.17 short of holding.

## Ideas
- No ideas: every idea is a discovery

## Discoveries (off the brief's theme: each becomes a brief, `discoveries/`)
- `104-02.g1_choppy-agitated-range-bottom-rebound` (from F1, F2, F4, F5, F7): In a choppy, agitated market, the lower a coin's close sits in its high-to-low range of the last 10 days, the larger its rise over the next 3 days.
- `104-02.g2_down-day-range-bottom-rebound` (from F3, F1, F2): In a choppy, agitated market, after a down day, the lower the close sits in its high-to-low range of the last 10 days, the larger the rise over the next 3 days.

Explorations: `exploration/` (each round's function and its result). Ideas: `ideas/`.
