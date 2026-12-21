---
line: 7.e profitable but not proven
backtest: 138-01_choppy-fall-volume-compound-rebound_1d
idea tested: 138-01_choppy-fall-volume-compound-rebound
step 5: no effect
step 6: profitable enough
mode: one call
explorations: 2
cost: 0.6024 USD
---
## Findings
- **F1:** On its 2,364 choppy coin-days the book earns a mean of 16.2 bps a day (t 4.14). 7.2 bps of that is the market's own rise and 9.1 bps is timing, so less than half of the gain is the coin's drift.
- **F2:** The book's gain is lumpy. Its 20 best coin-days sum to 229 % of a 384 % total, and its 50 best sum to 419 %, more than the whole. One window, w15, holds 108 % of the 384 %. Two coins, ZEC and LTC, hold 105 % and 76 %.
- **F3:** The fall alone carries the rebound. In choppy markets, the slope of the excess 2-day return on the fall measured in its 20-day swing has t 2.70 (474 cases, 298 days). Adding log volume ratio beside the fall, neither term stands: fall t 1.79, volume t 1.55. Step 5's product term had t −2.51, so the compounding is absent.
- **F4:** In choppy markets the excess 2-day rebound rises with the size of the fall, by fall quartile: −0.28 %, −0.74 %, +0.89 %, +2.02 % (about 119 cases each). The total moves are +0.39 %, −0.09 %, +1.66 %, +2.70 %.
- **F5:** Volume matters among the largest choppy falls, but as a gate, not a multiplier. The largest falls on ordinary or heavy volume rebound by +3.12 % (36 cases) and +3.01 % (94 cases) over 2 days. On low volume they lose −3.13 % (28 cases). In the top fall quartile: high volume +2.43 % (81 cases, 60 days), mid +3.11 % (24), low −2.18 % (14).
- **F6:** The fall's rebound is a choppy-market effect. The 2-day fall slope has t 2.70 in choppy markets, against 0.88 in rising (925 cases) and 0.90 in falling (644 cases). Over 1 day the t's are 2.37, 1.26 and 0.76.
- **F7:** Inside the choppy regime the slope is largest when the market is agitated: 0.0351, t 2.61 (151 cases, 121 days). It is 0.0130 when calm (t 1.58) and 0.0095 when the agitation is unknown (t 0.83). The map already holds a choppy agitated scaled-fall rebound, 136-01.g1.e2.
- **F8:** The fall slope holds in both halves of the period. Up to 2020: t 2.28 over 308 cases. From 2021: t 1.46 over 166 cases, with a mean excess of +1.98 %.

## Ideas
- `138-01.e1_choppy-heavy-volume-fall-size-rebound` (from F3, F4, F5, F6, F8): In a choppy market, after a down day traded on heavy volume against its 20-day average, the rise over the next two days grows with the day's fall measured in its 20-day swing. The volume marks the fall as forced; the fall's size alone grades the rebound.

Explorations: `exploration/` (each round's function and its result). Ideas: `ideas/`.
