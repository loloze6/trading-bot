---
line: 7.d confirmed, not profitable
backtest: 117-01_heavy-volume-low-close-rebound_1d
idea tested: 117-01_heavy-volume-low-close-rebound
step 5: confirmed
step 6: not profitable enough
mode: one call
explorations: 2
cost: 0.5683 USD
---
## Findings
- **F1:** The whole effect sits in the strongest cases. Down days with the forecast at its cap of 20 earn +1.245 % next-day excess (906 cases), and the top quintile of the raw sign gives +1.245 % with t 4.83. The forecast bands 5–10 and 10–15 earn −0.143 % and +0.044 % (1314 and 912 cases), and the lower four quintiles sit between −0.24 % and +0.55 % with |t| < 1.2.
- **F2:** The book pays fees on bars that carry no edge, which is why its gain falls short of holding. The 5–10 band turns over 0.218 of the book per coin-day for about 3.7 bps of fees against 8.8 bps of gross gain, most of which is the coin's drift. The capped band earns 97 bps gross per coin-day against about 9 bps of fees. Overall the book makes 10.6 bps a day against holding's 55.9, with a mean position of only 0.42 of the book. Trades earn +0.195 % gross and +0.095 % net, so fees take half.
- **F3:** Per case, the strong cases cover the cost of a trade many times over, where the average case does not. With the forecast at 20 the total next-day move is +1.67 %, about 5 times the 0.34 % cost. The idea's average case moves +0.31 %, 0.9 times the cost.
- **F4:** The strong cases' excess holds over 2 days but fades by 3, on non-overlapping grids with the forecast at 15 or more:
- **F5:** The effect is weak in a falling market and strong in a rising one. Strong down-day cases earn +0.249 % next-day excess in falling trends (382 cases, 2-day +0.139 %) against +1.302 % in rising trends (647 cases). The condition alone, without the strong signal, earns −0.023 % in falling and +0.114 % in rising trends, so in a rising market the regime alone does not carry the effect. Days in that regime earn +0.17 % (agitated) and −0.05 % (calm) next day. Falling-unknown is the only box where the top quintile is negative, at −0.169 %.
- **F6:** In choppy markets the strong case also carries the effect, and over 2 days. Strong cases earn +0.935 % next-day and +1.800 % over 2 days (305 cases). Weak down-day cases there earn −0.211 % and −0.773 %, and all choppy-calm days earn −0.32 % next day.
- **F7:** The brief's mirror test leans its way at the 1-day horizon. Up days in the heaviest-volume quintile earn only +0.206 % next-day excess, against +1.245 % for the strongest down-day cases.
- **F8:** The falls are deep against the gain. On the explore windows the daily-return chain falls as much as −36.0 % against a yearly +38.5 %, and two windows lose (w9 −17.1 bps a day, w12 −14.3 bps). These falls come with long exposure kept through mid-strength signals that earn nothing (F1, F2).

## Ideas
- `117-01.d1_extreme-forced-selling-two-day-rebound` (from F1, F2, F3, F4, F8): On a day the coin closes down at the very bottom of its range on volume several times its usual daily level, the nearer the close to the low and the heavier the volume, the larger the coin's rise over the next two days.
- `117-01.d2_rising-market-forced-selling-rebound` (from F5, F1, F8): In a rising market, on a day the coin closes down, the nearer its close sits to the day's low and the heavier its volume against its usual daily level, the larger the coin's rise over the next day.
- `117-01.d3_choppy-market-forced-selling-rebound` (from F6, F4): In a choppy market, on a day the coin closes down, the nearer its close sits to the day's low and the heavier its volume against its usual daily level, the larger the coin's rise over the next two days.

Explorations: `exploration/` (each round's function and its result). Ideas: `ideas/`.
