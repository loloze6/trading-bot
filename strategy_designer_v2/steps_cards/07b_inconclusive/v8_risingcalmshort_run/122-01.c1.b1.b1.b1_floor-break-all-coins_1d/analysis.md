---
line: 7.b inconclusive
backtest: 122-01.c1.b1.b1.b1_floor-break-all-coins_1d
idea tested: 122-01.c1.b1.b1.b1_floor-break-all-coins
step 5: inconclusive
step 6: not profitable enough
mode: one call
explorations: 2
cost: 0.5878 USD
---
## Findings
- **F1:** The test never graded its cases: all 17 active bars had the same forecast of -6.67, although the raw days since the previous floor break ranged from 2 to 120 (median 29). The recency component was clipped to 0 after standardising, so the supporting check (larger minus smaller |forecast| half) came out n/a and the confirm rule could not pass on it, whatever the main measure showed.
- **F2:** The fall shows at 20 days and not over the next few days. On the explore half, breaks of the 20-day low in rising calm had a short unusual move of +18.7 % over 20 days (t 2.13, 7 cases on 7 days, 86 % fell) and +5.3 % over 10 days (t 1.76, 9 cases). Over 3 days it was -0.6 % (t -0.28) and over 5 days +0.2 % (t 0.06), against -2.8 % for non-break calm rising grid cells over 20 days (48 cells).
- **F3:** Sooner breaks were followed by larger falls, as the idea says. Over 10 days the most recent tercile of gaps since the previous break had +12.9 % unusual move against -0.9 % for the longest tercile (2 and 3 cases). The Spearman correlation of the gap with the 20-day unusual move was -0.70 (p 0.19, 5 cases with a gap).
- **F4:** Deeper closes under the floor were followed by larger 20-day falls. The deepest tercile had +37.1 % against +17.2 % (middle) and +7.6 % (shallowest), Spearman of depth (more negative is deeper) with the unusual move -0.68. A 20-day floor gave a larger move than a 10-day floor (+18.7 %, t 2.13 against +8.5 %, t 1.31).
- **F5:** The effect is thin and concentrated. Step 5's 41 cases fell on 34 days with t 1.78, short of the bar. The five largest 20-day cases account for 112 % of the explore-half sum, and they come from three coins (BTC, XMR, ZEC), while TRX went the other way (-7.6 %). The test already used every fold and every coin available, so there is no more data to add.

## Ideas
- `122-01.c1.b1.b1.b1.b1_recent-floor-break-slides` (from F1, F2, F3): In a rising, calm market, when a coin's daily close falls below its lowest low of the previous 20 days, the coin falls over the next 20 days, and the fall is larger the fewer days have passed since the coin's previous close below its 20-day low.
- `122-01.c1.b1.b1.b1.b2_deep-floor-break-slides` (from F2, F4, F5): In a rising, calm market, when a coin's daily close falls below its lowest low of the previous 20 days, the coin falls over the next 20 days, and the fall is larger the further that close sits below the 20-day low.

Explorations: `exploration/` (each round's function and its result). Ideas: `ideas/`.
