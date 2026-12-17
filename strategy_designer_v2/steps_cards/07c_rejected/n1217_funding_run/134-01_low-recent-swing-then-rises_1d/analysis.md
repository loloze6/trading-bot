---
line: 7.c no effect
backtest: 134-01_low-recent-swing-then-rises_1d
idea tested: 134-01_low-recent-swing-then-rises
step 5: no effect
step 6: not profitable enough
mode: one call
explorations: 2
cost: 0.3624 USD
---
## Findings
- **F1:** The idea's graded ordering is absent at every horizon on the explore half. The slope of the excess return on the forecast has t -1.32 at 1 day (5798 cases), -0.62 at 3 days (1911), -0.06 at 7 days (815), +0.03 at 14 days (384) and +0.28 at 21 days (240). Step 5's own reading agrees: t +0.062 on 3280 cases over 509 dates, with an unusual move of -0.90 % per case (t -1.57).
- **F2:** At 7 days the forecast quintiles are not graded but hump-shaped. Mean excess returns run from the most agitated to the quietest quintile as -0.18 %, -0.50 %, +0.56 %, +0.66 %, -0.53 % (163 cases each). The quietest coins (mean forecast +4.0) fall behind drift as much as the second most agitated quintile.
- **F3:** Read directly as the swing rank p, with standard errors clustered by date, the effect is near zero everywhere: t 0.74 at 1 day (1930 dates), 0.37 at 3 days (636), 0.001 at 7 days (271) and -0.16 at 14 days (128). By 1-day rank quintile the excess runs -0.18 %, -0.14 %, +0.09 %, +0.28 %, -0.05 %, again not graded either way.
- **F4:** The opposite effect (agitated coins doing better) is not there either. The rank slope is positive in a falling trend (t 1.42 at 3 days on 288 dates, 0.84 at 7 days) and negative in a rising trend (t -0.41 at 3 days, -0.77 at 7 days), but none reaches 2. Every coin's 3-day tercile pattern is non-monotonic or mixed in sign, except LTC (-1.21 % / +0.18 % / +1.03 %).
- **F5:** The brief's rival reading, that the swing's shrinkage against recent months drives the effect, also shows nothing. The 20-day over 60-day swing ratio has clustered t 1.31 at 1 day, 0.94 at 3 days and 0.71 at 7 days. Past 7-day and 20-day returns give t at or under 1.30 at every horizon.
- **F6:** The 7-day slope flips sign between years: t +2.53 in 2020 (255 cases), -1.82 in 2018 (50 cases) and -1.23 in 2019 (170 cases). It also flips between coins: ZEC +1.35 and XMR +0.77, against LTC -1.31 and BCH -0.24. No single period or coin carries a stable effect a trader could act on.
- **F7:** The book lost money: Sharpe -0.41 (-1.20 below holding), yearly return -6.3 % over 9.92 years. Its total move per case (-0.75 %) is -2.3 times the 0.33 % cost of a trade, so no change of holding or sizing would make this book pay.

## Ideas
- No ideas: The theme's effect is not in the data. A coin's recent swing level within its own past year predicts neither a drift above normal when quiet nor a lag when agitated, at any horizon from 1 to 21 days (F1, F3). The ordering is not graded (F2), and neither the opposite effect nor the swing-shrinkage variant appears (F4, F5). The only signs are unstable across years and coins (F6).

Explorations: `exploration/` (each round's function and its result). Ideas: `ideas/`.
