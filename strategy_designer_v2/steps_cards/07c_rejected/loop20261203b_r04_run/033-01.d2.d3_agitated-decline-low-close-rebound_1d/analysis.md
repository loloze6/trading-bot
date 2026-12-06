---
line: 7.c no effect
backtest: 033-01.d2.d3_agitated-decline-low-close-rebound_1d
idea tested: 033-01.d2.d3_agitated-decline-low-close-rebound
step 5: no effect
step 6: not profitable enough
mode: one call
explorations: 2
cost: 0.4061 USD
---
## Findings
- **F1:** In falling agitated bars, the tested gradient barely shows. Next-day excess return by close-location quintile goes +78 bp (t 1.08, 89 cases), +46, +35, +19, then −60 bp (t −1.31) for closes nearest the high. The ends point the right way, but no quintile is significant, and the verdict's weighted t is 0.075 with an unusual move of only +0.03 % per case.
- **F2:** A low close alone does not drive the rebound; the day's own fall does. Low-half closes on days that rose (close above the open) are followed by −4 bp (47 cases). Low-half closes on days that fell are followed by +85 bp (150 cases, t 1.38). The tested idea mixed both kinds of day.
- **F3:** In falling agitated bars, the day's own return grades the next day. The quintile of the deepest falls is followed by +140 bp excess (t 1.87, 89 cases on 46 days) and +174 bp total (t 2.33). The highest-return quintile is followed by −59 bp. Weighting down days by the size of their fall gives +116 bp (t 1.85, 194 cases on 88 days).
- **F4:** The rebound after the deepest-fall quintile is positive on every coin: BCH +116, LTC +121, XMR +234, XRP +150 and ZEC +164 bp. It is also positive in every window (w10 +55, w13 +267, w14 +104, w17 +118 bp) and in every year (2019 +55, 2020 +183, 2021 +118 bp).
- **F5:** The rebound carries into a second day. On the 2-day grid, the deepest-fall quintile gains +287 bp excess (t 2.02, 43 cases on 21 days); for close location the 2-day readings are noise.
- **F6:** Wide days that close in the low half are followed by +114 bp, against −59 bp for wide days that close in the high half; on narrow days the low-half figure is +39 bp. The distance of the close below the day's midpoint, in % of price, grades weakly: its top quintile is followed by +92 bp (t 1.18), its bottom by −54 bp.
- **F7:** The rebound after the deepest falls is about 4 times the 0.33 % cost of a trade. The tested idea's total move was 0.14 % per case.

## Ideas
- `033-01.d2.d3.c1_deep-fall-low-close-rebound` (from F2, F3, F4, F7): In a falling, agitated market, among days that close in the lower part of their own high-low range, the further the coin's close sits below that day's open, the larger the rise in the coin's price over the next day.
- `033-01.d2.d3.c2_sharp-fall-two-day-rebound` (from F3, F5, F7): In a falling, agitated market, the larger the coin's fall from open to close over a day that ends near its low, the larger the rise in the coin's price over the next two days.
- `033-01.d2.d3.c3_wide-day-low-close-rebound` (from F1, F6): In a falling, agitated market, among days that close in the lower part of their own high-low range, the further the close sits below the middle of the day's range as a share of the price, the larger the rise in the coin's price over the next day.

Explorations: `exploration/` (each round's function and its result). Ideas: `ideas/`.
