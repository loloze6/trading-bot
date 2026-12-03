---
line: 7.d confirmed, not profitable
backtest: 103-02.d1.e1_wide-day-three-day-rise_1d
idea tested: 103-02.d1.e1_wide-day-three-day-rise
step 5: confirmed
step 6: not profitable enough
mode: one call
explorations: 2
cost: 0.4427 USD
---
## Findings
- **F1:** The Calmar failed because of one deep fall: on the explore half, the book's deepest fall is 28.2 % over 23 regime days spanning w15 and w16, with the coins summing -78 % and the book -28.8 % at a mean position of 0.37; during that fall the coins' 20-day return averaged only +1.9 %, against +14.7 % on all regime days, and the days with a recent wide signal (largest forecast of the last 3 bars above 11) made up 61 % of the fall and lost -21.6 %, against -7.2 % on the other days.
- **F2:** The width effect lives only where the coin's 20-day rise is strong. On the 3-bar grid in the regime, wide days whose 20-day return is above the coin's median rose +5.04 % over 3 days (51 cases, t 2.75), while wide days with a weaker 20-day return fell -1.29 % (45 cases, t -0.74). Among the wider half of days, the excess 3-day return climbs with the 20-day-return quartile: -4.39 %, +0.53 %, +3.25 % and +5.40 % (9, 23, 26 and 27 cases).
- **F3:** A strong 20-day return alone is not the effect: narrow days with a 20-day return above the median fell -0.93 % over 3 days (36 cases, t -0.64), against +0.60 % for narrow days below it (61 cases). The condition earns only together with the wide day, which fits the brief's theory: a burst that clears supply helps only while buyers are still carrying the uptrend.
- **F4:** On the explore half, a simulated book (an approximation; the check's own explore-half figures are not available here) held only on regime days whose 20-day return is above the coin's median cuts the deepest fall from 28.2 % to 11.1 %. Its Calmar rises from 2.43 to 3.70 and its Sharpe from 1.42 to 1.52, on 44 % of the regime days. Adding a recent wide signal (largest forecast of the last 3 bars above 11) gives a fall of 11.3 %, a Calmar of 3.68 and a Sharpe of 1.64.
- **F5:** The losses gather in one window, w17, and in w15:
- **F6:** Across all cases, the idea's unusual move is -0.12 % per case (t -0.22) against a trade cost of 0.32 %, so the plain book cannot pay. Its strong cases are far larger:
- **F7:** Wide down days still rise, but by less than wide up days: +1.49 % excess (44 cases) against +3.36 % (41 cases). Narrow up days lose -1.15 % (51 cases, t -1.39).

## Ideas
- `103-02.d1.e1.d1_wide-day-with-strong-momentum` (from F1, F2, F3, F4, F6): In a rising, agitated market, the wider a day's high-to-low range is against the standard deviation of the coin's daily returns over the past 20 days, the larger the coin's rise over the next 3 days, and the more so the larger the coin's own rise over the past 20 days.
- `103-02.d1.e1.d2_wide-day-scaled-by-trend` (from F1, F2, F3, F4, F5): In a rising, agitated market, the wider a day's high-to-low range is against the standard deviation of the coin's daily returns over the past 20 days, the larger the coin's rise over the next 3 days, the larger the 20-day return is above the coin's usual 20-day return, so that wide days after a stalled 20-day rise carry the least rise.

Explorations: `exploration/` (each round's function and its result). Ideas: `ideas/`.
