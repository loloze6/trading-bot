---
line: 7.b inconclusive
backtest: 039-02.d3.b1.b1_wide-day-high-close-next-day-giveback_1d
idea tested: 039-02.d3.b1.b1_wide-day-high-close-next-day-giveback
step 5: inconclusive
step 6: not profitable enough
mode: one call
explorations: 2
cost: 0.5561 USD
---
## Findings
- **F1:** The tested measure points the way the idea predicts but falls short of the bar. On the explore half, the forecast-weighted short excess is +0.41 % per case (t 0.98, 328 cases). On all windows, step 5 reads t 1.23 on 881 cases over 606 days, and the size is +0.40 % unusual move per case (t 1.51).
- **F2:** The gain comes from the largest distances above mid-range. Across the five forecast quintiles the short excess is -0.34 %, -0.36 %, -1.66 %, +1.44 % (t 1.59) and +0.94 % (t 1.39). By distance quintile the top one gives +1.64 % (t 1.96, 66 cases, 62 % hit) and the other four give -0.81 % to +0.01 %.
- **F3:** The top distance quintile is positive on every coin and in every year, not carried by one part of the data. By coin it runs from +0.35 % on LTC to +2.66 % on ATOM; by year from +0.28 % in 2019 to +2.02 % in 2020.
- **F4:** Across all choppy agitated closes, the next-day return falls as the close moves up the range, as the brief's graded theory says. The slope is -2.04 % from bottom to top of the range (t -2.17, 600 coin-days); the lowest close-location quintile gives +1.15 % (t 2.08) and the highest -1.02 % (t -1.81).
- **F5:** The test was starved of cases because the regime is rare. Only 600 choppy agitated coin-days fall in the explore half (19 to 191 per coin), and the regime is 6 % of the coins' days. The tested coin list also included GRT, ALGO, ATOM and CRV, which the workflow's data does not provide. Eleven available coins were not used: XMR, XRP, ADA, LINK, TRX, UNI, SOL, NEAR, SUI, TAO and ONDO.
- **F6:** Longer horizons do not help. The plain short excess is +0.00 % at 1 day (328 cases), -0.58 % at 2 days, -0.92 % at 3 days and +0.44 % at 5 days (58 cases), all with |t| under 1. The idea's one-day horizon is the right one.

## Ideas
- `039-02.d3.b1.b1.b1_high-close-giveback-more-coins` (from F1, F3, F4, F5): In a choppy, agitated market, the farther a coin closes above the middle of its day's high-low range, measured as a share of its price, the larger its fall over the next day.

Explorations: `exploration/` (each round's function and its result). Ideas: `ideas/`.
