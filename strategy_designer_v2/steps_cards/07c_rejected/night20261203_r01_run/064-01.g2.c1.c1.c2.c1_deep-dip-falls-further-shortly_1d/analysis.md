---
line: 7.c no effect
backtest: 064-01.g2.c1.c1.c2.c1_deep-dip-falls-further-shortly_1d
idea tested: 064-01.g2.c1.c1.c2.c1_deep-dip-falls-further-shortly
step 5: no effect
step 6: not profitable enough
mode: one call
explorations: 3
cost: 0.6415 USD
---
## Findings
- **F1:** In rising agitated markets the move after a 10-day fall was about zero over the plan's 3 days. Coins down over 10 days moved -0.95 % against their drift (t -0.74, 163 cases on 114 days). The deepest falls (beyond -10 %) moved -0.12 % (t -0.08, 78 cases), so depth did not grade the fall, and the forecast's correlation with the excess move was -0.12, the wrong sign.
- **F2:** What the market did instead was continue strength. Coins up more than 15 % over 10 days rose a further +2.5 % against their drift over 3 days (t 2.01 clustered, 111 cases, 75 days). Coins within 2 % of their 20-day high rose +2.4 % over 3 days (t 2.59) and +4.9 % over 5 days (t 2.38). This is the long side, outside this research's short box.
- **F3:** The 10-day fall's weakness shows more at 5 days than at 3. Coins down over 10 days moved -2.9 % against drift over 5 days (t -1.51, 94 cases, 64 days), against -0.95 % at 3 days. Over all regime cases, the Spearman correlation of the 10-day return with the 5-day excess move was +0.146 (p 0.02, 253 cases), against +0.086 at 3 days (p 0.08).
- **F4:** Among coins down over 10 days, the 5-day outcome splits by last month's volume against the month before.
- **F5:** The short side's weakness was uneven across coins and years.
- **F6:** The weakness after a fall came from shallow falls, not deep ones.

## Ideas
- `064-01.g2.c1.c1.c2.c1.c1_dip-on-swelling-volume-falls` (from F4, F3, F1): In a rising, agitated market, when a coin is down over its last 10 days, the more its trading volume over the past 30 days has grown against the 30 days before, the more it falls over the next 5 days.
- `064-01.g2.c1.c1.c2.c1.c2_dip-falls-further-weekly` (from F3, F1, F5): In a rising, agitated market, the more a coin has fallen in percent over its last 10 days, the more it falls over the next 5 days.

Explorations: `exploration/` (each round's function and its result). Ideas: `ideas/`.
