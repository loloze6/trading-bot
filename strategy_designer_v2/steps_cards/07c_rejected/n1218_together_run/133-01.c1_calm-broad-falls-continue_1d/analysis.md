---
line: 7.c no effect
backtest: 133-01.c1_calm-broad-falls-continue_1d
idea tested: 133-01.c1_calm-broad-falls-continue
step 5: no effect
step 6: not profitable enough
mode: one call
explorations: 2
cost: 0.4175 USD
---
## Findings
- **F1:** In a calm market, a coin's 3-day fall shared by more than 5/6 of the other coins was followed by almost nothing: continuation of 0.00 % over 1 day (227 cases, 69 days, t 0.00), +0.07 % over 3 days (78 cases, t 0.04) and -0.44 % over 5 days (33 cases, 11 days, t -0.33). This matches step 5's unusual move of +0.06 % (t 0.12) per case, against a usual 5-day move of 11.90 %.
- **F2:** The tested situation does not hold in any part of the data. On the 5-day grid, the short-side excess has mixed signs by coin (LTC -2.4 %, DOGE +0.7 %, TRX +0.8 %, BCH 0.0 %, XMR -0.3 %), by year (2020 +0.0 %, 2021 -0.5 %) and by trend (choppy -1.3 %, falling +1.0 %, rising +0.4 %). It is not graded by the size of the coin's own fall either (largest third -0.9 %, smallest -0.4 %).
- **F3:** The market moved on the mirror side instead. In a calm market, a coin's 3-day rise shared by more than 5/6 of the other coins was given back:
- **F4:** The calm broad-rise giveback over 5 days is negative on all five coins: BCH -5.5 %, DOGE -8.5 %, LTC -4.8 %, TRX -7.3 %, XMR -0.4 %. It is negative in both years (2020 -0.5 %, 2021 -7.7 %) and in every trend (choppy -6.4 %, falling -1.1 %, rising -7.5 %). However, it is negative in only 2 of 3 windows over 5 days and 2 of 4 over 3 days, so it is concentrated in time.
- **F5:** The calm rise reversal grows with the share of coins rising alongside. Over 5 days, the correlation of that share with the next 5-day excess return is -0.225. By share band, the excess is +1.29 % for a share of 1/2 or less (27 cases), +1.7 % for 0.7 to 0.85 (21 cases) and -4.95 % above 0.85 (45 cases).
- **F6:** In an agitated market, a coin's 3-day fall that at most half of the other coins shared continued: +2.28 % further fall over 2 days (50 cases, 32 days, t 2.15). The same fall shared by more than 5/6 of the coins partly reverted: continuation -1.14 % over 1 day (283 cases, 97 days, t -1.48). This is the brief's contrast on the fall side, but with few independent days.

## Ideas
- `133-01.c1.c1_calm-broad-rises-revert` (from F3, F4, F5, F1): In a calm market, when a coin has risen over the last 3 days while most of the run's coins rose with it, it gives back part of that rise over the next 5 days. The giveback is larger the larger the share of coins that rose alongside it.
- `133-01.c1.c2_agitated-lone-falls-continue` (from F6): In an agitated market, when a coin has fallen over the last 3 days while most of the run's coins rose or were split, it keeps falling over the next 2 days. The further fall is larger the smaller the share of other coins that fell with it.

Explorations: `exploration/` (each round's function and its result). Ideas: `ideas/`.
