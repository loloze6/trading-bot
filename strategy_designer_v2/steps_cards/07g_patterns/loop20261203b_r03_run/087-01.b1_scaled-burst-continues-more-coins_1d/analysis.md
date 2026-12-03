---
line: 7.g patterns
backtest: 087-01.b1_scaled-burst-continues-more-coins_1d
idea tested: 087-01.b1_scaled-burst-continues-more-coins
step 5: no effect
step 6: profitable enough
mode: one call
explorations: 2
cost: 0.3930 USD
---
## Findings
- **F1:** In rising agitated bars, the day's high-low range divided by the coin's 30-day daily swing ranks the next 3 days' excess return (rank correlation 0.259, p 0.0012, 153 grid cases, clustered slope t 2.23). The bottom, middle and top terciles return -1.43 %, -0.50 % and +4.71 %. The top tercile alone earns +4.71 % with day-clustered t 2.35 (51 cases, 34 days).
- **F2:** The same ranking averaged over the last 5 days holds on every placement of the grid, so it is not one sampling grid's luck. At 3 days its correlation is 0.202, 0.184 and 0.185 across the three grid offsets (p 0.012 to 0.024; clustered t 1.81, 1.38, 2.02). At 5 days it is 0.233 to 0.302 across four offsets (p 0.004 to 0.026).
- **F3:** The wide-range effect does not depend on which way the day closed. In the top range tercile, down days return +4.28 % (26 cases) and up days +5.16 % (25). Closes in the lower half of the range return +4.01 % (24) and the upper half +5.34 % (27). The tested 3-day scaled rise ranks only weakly at 3 days (rho 0.101, p 0.22).
- **F4:** The range ranking points the same way on all three coins and both years. By coin the correlation is 0.253 (ETH), 0.249 (XMR) and 0.207 (XRP); by year it is 0.102 in 2020 and 0.327 in 2021.
- **F5:** Outside rising agitated bars the range ranking is almost absent at 3 days (rho -0.006 to 0.059, clustered t 0.29 to 1.02, 593 cases), so it lives in this regime.
- **F6:** The tested scaled 3-day rise ranks the 5-day excess better than the 3-day one (rho 0.238, p 0.023, 91 cases; terciles -2.59 %, +1.23 %, +5.10 %). It is one grid among many angles tried, so it is too weak to be a finding to act on alone.
- **F7:** Caution on F1 and F2: these patterns came out of about 40 feature, horizon and offset combinations, so they are borderline after allowing for that search. No weekday pattern stood out: book means ranged -0.04 to +0.09 % per weekday, with about 430 days each.

## Ideas
- No ideas: every idea is a discovery

## Discoveries (off the brief's theme: each becomes a brief, `discoveries/`)
- `087-01.b1.g1_agitated-uptrend-wide-range-continuation` (from F1, F2, F3, F4, F5, F7): In a rising, agitated market, the wider a coin's daily high-to-low ranges over the last 5 days against its usual daily swing (the standard deviation of its daily returns over the last 30 days), the more the coin rises over the next 3 to 5 days, whichever way those days closed.

Explorations: `exploration/` (each round's function and its result). Ideas: `ideas/`.
