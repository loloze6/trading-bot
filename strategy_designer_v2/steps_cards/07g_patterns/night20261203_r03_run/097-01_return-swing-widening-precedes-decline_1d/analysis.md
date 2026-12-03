---
line: 7.g patterns
backtest: 097-01_return-swing-widening-precedes-decline_1d
idea tested: 097-01_return-swing-widening-precedes-decline
step 5: no effect
step 6: not profitable enough
mode: one call
explorations: 2
cost: 0.3519 USD
---
## Findings
- **F1:** In rising calm grid bars, the swing growth the idea uses (10-day over 90-day swing) does not order the next 5 days: the excess 5-day return by quartile is +1.97 %, +0.84 %, +1.30 % and +1.45 %, top minus bottom Welch t -0.17, Spearman rho -0.09 (p 0.34, 107 cases), and the per-coin rho changes sign (ADA +0.40, ETH +0.16, BTC -0.19, XMR -0.16, ZEC -0.30).
- **F2:** Rising calm works against a short book. The coin's 5-day excess return over its all-window drift is +1.10 % (t 1.37, 181 non-overlapping cases), and the book's short positions lost after both up days (-0.10 % a day, 182 coin-days) and down days (-0.35 % a day, 144 coin-days).
- **F3:** Over 2 to 3 days in rising calm, a close near the day's high is followed by a lower return than a close near the low. On 2-day grid bars, the excess return falls from +1.68 % for the lowest close-location quartile to -0.69 % for the highest (Welch t -2.93, Spearman rho -0.17, p 0.0003, 458 cases). On 3-day grid bars, the highest quartile gives -1.34 % (Welch t -2.01, rho -0.19, p 0.0006, 304 cases).
- **F4:** The same gradient appears for the size of the last one or two days' move, scaled by the 20-day swing. On 2-day grid bars, the excess return falls from +1.79 % after the largest falls to -0.29 % after the largest rises (Welch t -2.39, rho -0.12, p 0.013, 396 cases); for the 2-day move, rho is -0.15 (p 0.002). On 3-day grid bars, rho is -0.16 (p 0.010, 260 cases). The gradient is gone by 5 days (rho +0.07, p 0.42) and by 10 days.
- **F5:** The F3 and F4 gradient is carried mostly by its low end, where dips rebound (lowest quartile t 2.6 to 3.2). At the high end, the short side's excess is small, -0.3 % to -1.3 % over 2 to 3 days, and I looked at about 45 angle-and-horizon cuts. So only the close-location p of 0.0003 stands out clearly from chance, and the short bet's total move is near the 0.30 % cost of a trade.

## Ideas
- No ideas: every idea is a discovery

## Discoveries (off the brief's theme: each becomes a brief, `discoveries/`)
- `097-01.g1_calm-uptrend-strong-close-giveback` (from F3, F4, F5): In a rising, calm market, the nearer a coin's daily close sits to the day's high and the larger that day's rise against its recent daily swing, the more the coin gives back over the next 2 days.

Explorations: `exploration/` (each round's function and its result). Ideas: `ideas/`.
