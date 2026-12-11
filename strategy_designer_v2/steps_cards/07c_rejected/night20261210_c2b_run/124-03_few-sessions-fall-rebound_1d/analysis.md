---
line: 7.c no effect
backtest: 124-03_few-sessions-fall-rebound_1d
idea tested: 124-03_few-sessions-fall-rebound
step 5: no effect
step 6: not profitable enough
mode: one call
explorations: 2
cost: 0.4072 USD
---
## Findings
- **F1:** The fall's shape does not order the returns that follow. On the regime's 159 fall bars, the slope t of the excess return on the share of the fall carried by the two largest drops, averaged over the non-overlapping grids, is +1.20 at 1 day, +0.47 at 3 days, -0.22 at 5 days (about 32 cases) and -0.88 at 10 days. The step-5 slope t was -1.05 on 279 cases.
- **F2:** Where the share orders anything, it runs against the idea. Low-share (gradual) falls were followed by the larger rise: +1.68 % excess over 5 days and +7.6 % over 10 days (53 overlapping cases), against +0.34 % and -0.9 % for high-share falls. On the 34 grid falls, the Spearman correlation of share with the 10-day excess return is -0.40.
- **F3:** The whole falling agitated market rose more than the coins' normal drift, whatever the fall's shape. Across the 78 regime grid points the excess return was +2.2 % over 3 days (t 2.47), +1.8 % over 5 days (t 1.56) and +6.8 % over 20 days (t 2.54), so the plan's comparison against "ordinary days in the same market" sets a high bar.
- **F4:** What matters is how recent the largest drop of the 10-day fall is, not how much of the fall it holds. When the largest drop was today or yesterday, the next 5 days returned +4.6 % excess (+3.4 % over 3 days, +9.0 % over 10 days, 23 overlapping cases). When it was 2 to 4 days old they returned +1.8 % (48 cases), and when it was 5 to 9 days old -0.8 % (88 cases). The age's grid slope t is -1.80 at 2 days and -1.34 at 5 days.
- **F5:** The recency effect holds even for gradual falls. Among low-share falls whose largest drop was 0 to 1 day old, the 3-day excess was +4.2 % (13 cases), against -0.4 % for low-share falls whose largest drop was 5 to 9 days old (24 cases).
- **F6:** A violent last session is followed by a bounce. On all 378 regime bars, the slope t of the next-day excess return on the last day's return in units of the 60-day daily swing is -2.47 (the larger the fall, the larger the rise). The quartile that fell most on the day gained +1.39 % the next day and +5.5 % over 10 days, against -0.05 % and +0.2 % for the second quartile (94 cases each).
- **F7:** The bounce after the largest 3-day falls appears on each coin and in most windows. The 3-day excess was +1.8 % on ATOM, +0.5 % on ETH, +2.1 % on LTC and +4.3 % on XMR, and positive in 4 of 5 windows; only w9 was negative, on 5 cases.
- **F8:** The data is thin. Only 4 coins enter the regime in the explore half (LTC, ETH, XMR, ATOM), and the idea's unusual move was +0.36 % per 5-day case (t 0.61, 266 days), 1.1 times the 0.34 % cost of a trade.

## Ideas
- `124-03.c1_fresh-burst-rebound` (from F4, F5, F1, F3): In a falling, agitated market, when a coin's close is down over the last 10 days, the more recently its largest daily drop of those 10 days occurred, the more the coin rises over the next 3 days.
- `124-03.c2_violent-session-next-day-bounce` (from F6, F7, F3): In a falling, agitated market, the larger a coin's fall on its latest day, measured against its usual daily swing over the last 60 days, the more the coin rises over the next day.

Explorations: `exploration/` (each round's function and its result). Ideas: `ideas/`.
