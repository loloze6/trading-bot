---
line: 7.g patterns
backtest: 107-03_heavy-flush-low-retest-rebound_1d
idea tested: 107-03_heavy-flush-low-retest-rebound
step 5: not observable
step 6: not profitable enough
mode: one call
explorations: 2
cost: 0.3941 USD
---
## Findings
- **F1:** In choppy agitated coin-days, read on the 5-day grid (129 cases), the coin's 20-day return predicts its excess 5-day return: Spearman rho 0.196 (p 0.036, 115 cases). The upper half beats the lower half by 7.7 points (Welch t 2.57). The upper half alone earns +5.3 % over the coin's drift per 5 days (day-clustered t 2.17, 46 days) against a usual 5-day move of about 11 %, which is far above the 0.30 % cost of a trade.
- **F2:** How close the close sits to its prior 30-day high gives the same reading: rho 0.219 (p 0.027, 102 cases), upper half minus lower half +7.6 points (Welch t 2.57), upper half +4.5 % excess (clustered t 1.98, 39 days).
- **F3:** The pattern holds on every other placement of the 5-day grid. Upper minus lower stays positive at all five offsets: +3.6 to +7.7 points for the 20-day return (Welch t 1.37 to 2.57) and +4.9 to +7.7 points for nearness to the high (t 1.58 to 2.57).
- **F4:** The pattern holds in both halves of the period. For the 20-day return the upper half beats the lower half early (w ≤ 14: +6.4 % vs −3.7 %) and late (+4.1 % vs −1.8 %). It also holds in 4 of 5 coins: LTC +5.9 vs −3.2, XRP +13.0 vs −14.9, ZEC +3.0 vs −2.3, XMR +2.1 vs +1.4. ETH is flat (+5.3 vs +4.6).
- **F5:** The tested situation barely occurs. Of 102 choppy agitated grid cases, only 6 sit within −2 % to +5 % of the prior 30-day low, and only 1 is a lighter-volume retest within ±2 %. The 5 near-low cases without lighter volume average −9.3 % excess. The verdict's size is −1.21 % per case (t −0.54, 21 days), 1.7 times the cost on the wrong side.
- **F6:** Several other angles stand out at single cells only and do not follow a grade, so I count them as chance given how many angles I examined: today's volume ratio (rho −0.07), today's range (rho −0.07), the close's place in the day's range (lowest fifth +5.3 %, t 2.5, but rho −0.13, p 0.14), distance from the 30-day low (rho −0.06), the 1-day and 5-day returns (rho −0.04, −0.10), and weekday (Sunday −7.8 %, t −2.0, 9 cases).

## Ideas
- No ideas: every idea is a discovery

## Discoveries (off the brief's theme: each becomes a brief, `discoveries/`)
- `107-03.g1_agitated-chop-strength-continues` (from F1, F2, F3, F4, F5): In a choppy, agitated market, the larger a coin's 20-day return and the nearer its close to its highest high of the past 30 days, the more the coin rises over the next 5 days.

Explorations: `exploration/` (each round's function and its result). Ideas: `ideas/`.
