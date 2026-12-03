---
line: 7.g patterns
backtest: 064-01.g2_rising-agitated-volume-growth-fades_1d
idea tested: 064-01.g2_rising-agitated-volume-growth-fades
step 5: no effect
step 6: not profitable enough
mode: one call
explorations: 2
cost: 0.3389 USD
---
## Findings
- **F1:** Inside rising agitated markets, every short-side pattern I tried is too weak to tell from chance. On the 5-day non-overlapping grid (274 coin-bars, 161 days, mean excess +0.18 %, mean 5-day return +1.63 %), none of 14 bar features has a day-summed t past ±2.2 in the short direction. The tested volume ratio (vratio30, 121 cases, 73 days) comes closest: rho −0.143, t −1.34, top-quintile excess −1.92 % against +8.11 % in the bottom quintile.
- **F2:** The strongest readings point the long way, not the short way: the coin keeps rising. Nearness to the 20-day high has t 2.20 (rho 0.132, 134 days; quintiles −1.53 % up to +2.47 %). The 5-day return scaled by volatility has its top quintile at +5.09 % against the rest (Welch t 2.36, 231 cases). After 14 features, neither stands out, and rising-agitated long continuation is already held by 6 strategies on the map.
- **F3:** The book's short positions lost in the regime. The 565 short coin-days earned −0.171 % a day (sd 2.80 %), while the 804 long coin-days earned +0.195 % a day (sd 1.95 %). Shorting a rising agitated coin paid against its drift, which F2's continuation explains.
- **F4:** The weekday and window splits do not hold steady. Saturday and Sunday excess is −1.80 % and −2.74 % (37 and 44 cases) against +3.49 % on Thursday (41 cases). By window, excess swings from −9.26 % (w7) to +4.43 % (w5), and from −8.03 % (w17) to +4.27 % (w16). With 7 weekdays and 12 windows split on about 40 cases each, no cell stands out.

## Ideas
- No ideas: In rising agitated markets, no short-side pattern stands out from chance (the tested volume ratio reached only t −1.34 on 73 days, and short coin-days lost 0.17 % a day), and the only near-significant patterns are long continuation that the regime map already holds.

Explorations: `exploration/` (each round's function and its result). Ideas: `ideas/`.
