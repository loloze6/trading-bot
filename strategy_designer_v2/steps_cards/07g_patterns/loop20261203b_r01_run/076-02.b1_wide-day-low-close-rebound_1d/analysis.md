---
line: 7.g patterns
backtest: 076-02.b1_wide-day-low-close-rebound_1d
idea tested: 076-02.b1_wide-day-low-close-rebound
step 5: confirmed
step 6: profitable enough
mode: one call
explorations: 2
cost: 0.5651 USD
---
## Findings
- **F1:** In choppy agitated markets the rebound comes from the size of the day's fall measured in the coin's own volatility. Days in the bottom fifth of the one-day return over its prior 20-day daily standard deviation (z below about -0.65) are followed by a next-day excess return of +2.27 % (t 2.85, cases of one day taken together; 140 cases on 107 days). The other four fifths give +0.11 %, -0.42 %, +0.47 % and -0.19 %, all with |t| under 0.8.
- **F2:** Once the fall is controlled for, the low close adds nothing. A joint regression on choppy agitated days, in standard units with day-clustered t, gives:
- **F3:** A low close without a fall carries no rebound. In choppy agitated days split by one-day return and close location:
- **F4:** The large-fall rebound holds in both parts of the explore half and on every coin.
- **F5:** The large-fall rebound belongs to the agitated choppy market. The same bottom-fifth z sort, by regime:
- **F6:** The move is far larger than a trade's cost. The idea's measured size is +1.42 % total and +1.25 % unusual per case, against 0.27 % per round trip. The F1 bucket's +2.27 % is about 8 times that cost.
- **F7:** Two other patterns were looked at and not counted, because of how many angles were examined:

## Ideas
- `076-02.b1.g1_volatility-scaled-fall-rebound` (from F1, F3, F4, F5, F6): In a choppy, agitated market, a coin that falls on the day by more than its usual daily swing rises over the next day. The larger the day's return below zero, measured in units of the coin's own daily volatility over the past 20 days, the larger the rise.
- `076-02.b1.g2_open-to-close-drop-rebound` (from F2, F3, F5, F6): In a choppy, agitated market, a coin whose day closes well below its open rises over the next day. The deeper the fall from the open to the close, as a share of the open, the larger the rise.

Explorations: `exploration/` (each round's function and its result). Ideas: `ideas/`.
