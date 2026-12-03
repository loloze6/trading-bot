---
line: 7.c no effect
backtest: 064-01.g2.c1.c2.c1.b1_volume-swell-fades-more-coins_1d
idea tested: 064-01.g2.c1.c2.c1.b1_volume-swell-fades-more-coins
step 5: no effect
step 6: not profitable enough
mode: one call
explorations: 3
cost: 0.5865 USD
---
## Findings
- **F1:** In rising agitated markets the forecast's sign barely separates outcomes over the next 10 days: the short (volume-swell) cases end -0.92 % against holding (45 cases) and the long (dry-up) cases +2.11 % (90 cases); the forecast's rank correlation with the 10-day excess return is +0.015 (p 0.86), matching the verdict's slope t of -0.087 on 371 cases.
- **F2:** What the market did instead was a one-sided effect on the dry-up side. Split into four groups by the plain 30-day volume ratio, the next 10-day excess return over holding is +17.6 % (15 cases) where volume had shrunk most (ratio 0.51), then -1.3 %, +2.0 % and +1.3 % where it had swollen most (ratio 2.10, 15 cases). Over the next 5 days the same groups read +7.4 %, +1.0 %, +0.9 % and +0.4 %. A swollen month is never followed by a fall below holding.
- **F3:** The plain ratio's slope on the excess return is negative at every horizon: t -0.72 over 3 days (205 cases), -1.37 over 5 days (121 cases) and -1.87 over 10 days (58 cases, 36 days). None reaches 2, and the slope comes from the shrunk-volume group rising (F2), not from swollen volume falling.
- **F4:** The swell side does not fall coin by coin. BTC's quarter of cases with the most swollen volume ends +12.4 % against holding over the next 10 days (8 cases). It ends -27.3 % on XRP (3 cases) and -4.3 % on XMR (2 cases). On the forecast's short side the excess returns are BTC +5.2 %, ETH +4.9 %, XMR -2.8 %, XRP -26.6 % and ZEC -4.4 %. No short gain is spread across coins.
- **F5:** Combining swollen volume with a falling 20-day price leaves only a faint short reading: -2.6 % against holding over the next 10 days (10 cases) and -0.1 % over the next 5 days (21 cases). Every other mix of volume and 20-day direction ends above holding (+2.7 % to +10.0 % over 10 days).
- **F6:** The rising agitated market's own pull is upward. Coins near their 30-day high end +6.6 % over the next 5 days (t 2.77, 52 cases) and +14.0 % over the next 10 days (t 2.42, 26 cases) against holding. Across all coins the regime's mean 10-day excess return is +1.1 % (t 0.59, 135 cases). This leaves no ground for a short on volume.
- **F7:** The relation is not specific to agitation. In rising calm markets the 10-day excess return grows with the volume ratio, from +2.2 % (ratio 0.67) to +5.2 % (ratio 1.96), on 15 cases per group. That is the opposite slope, so the agitated reading in F2 rests on one group of 15 cases.

## Ideas
- No ideas: The theme's effect on the short side is not in the data. In rising agitated markets, swollen monthly volume is followed by returns at or above holding (F2, F4, F6), and the only gain on the theme sits on the long, dry-up side (F2, F3), outside this research's short-only box.

Explorations: `exploration/` (each round's function and its result). Ideas: `ideas/`.
