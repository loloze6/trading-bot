---
line: 7.g patterns
backtest: 097-03_fall-swing-jump-extends-decline_1d
idea tested: 097-03_fall-swing-jump-extends-decline
step 5: inconclusive
step 6: not profitable enough
mode: one call
explorations: 2
cost: 0.3996 USD
---
## Findings
- **F1:** Shorting rising agitated markets has no general edge: on the 10-day non-overlapping grid, the 135 rising agitated cases (out of 567 grid cases) give a mean short-direction 10-day excess return of -1.10 % with a t of -0.59.
- **F2:** None of the 10 bar features tested inside the regime separates the following 10-day move. The features were the 1-, 3- and 10-day moves scaled by the 20-day swing, the 5-to-20-day swing ratio, the distance from the 20-day high, the stretch from the 50-day mean, the volume ratio, the close location, the range scaled by the swing and the up-days in 10. No top-minus-bottom quintile difference reaches |t| 2. The largest are distance from the 20-day high (t -1.93, rho -0.178, p 0.058), close location (t +1.92) and the 10-day move (t -1.86). After 10 looks, none stands out.
- **F3:** The depth of the recent fall does not grade the decline. Cases with the deepest 3-day fall against their swing (Q1) average -3.05 % in the short direction, and the quintiles run -3.05 %, +3.14 %, -6.83 %, +0.97 %, -9.95 % (Spearman rho -0.091, p 0.34), with no rise toward the deepest falls.
- **F4:** The strongest shorts are where the book loses most. Trades in the most negative third of entry forecasts average -8.22 % net (67 trades), the middle third -7.64 %, and the weakest third +0.75 %. This matches step 5's failed supporting check (upper minus lower half -0.91 %).
- **F5:** Up-days in the last 10 days show a rank link with the short excess (rho -0.200, p 0.025), but the quintiles do not order: -1.53 %, +8.43 %, +2.01 %, -9.11 %, -3.62 %, with Q5 minus Q1 at t -0.40.
- **F6:** What there is changes sign by year and by coin, so it is not stable. By year: 2017 -5.86 % (32 cases), 2020 +3.93 % (25), 2021 -2.34 % (63). By coin, 3 of 5 coins are negative: BTC -1.24 % (62 cases), ETH -3.14 %, XMR -2.57 %; XRP is +3.76 %.
- **F7:** Cost is not what blocks this book. The total move per case (+0.72 %) is 2.5 times the 0.29 % cost of a trade. The unusual move (+2.18 %, 0.118 of a usual move) is itself not sure: t 1.75 over 178 days.

## Ideas
- No ideas: I found nothing that stands out inside rising agitated markets on the short side. I looked at 10 bar features, depth grading, coin, year, weekday, holding duration and entry forecast. None of them gives a graded, signed effect beyond |t| 2. The one near-edge, distance from the 20-day high, says shorting near highs loses, which is the nearness-to-high continuation the regime map already holds on the long side.

Explorations: `exploration/` (each round's function and its result). Ideas: `ideas/`.
