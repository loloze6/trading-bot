---
line: 7.c no effect
backtest: 041-01.b2_falling-agitated-rise-given-back_1d
idea tested: 041-01.b2_falling-agitated-rise-given-back
step 5: no effect
step 6: not profitable enough
mode: one call
explorations: 2
cost: 0.3859 USD
---
## Findings
- **F1:** In falling agitated markets, a one-day rise was not given back the next day; it kept going. The next-day excess return after rises was positive in every size bucket: +0.09 % for a scaled rise of 0 to 0.5 (97 cases), +0.69 % for 0.5 to 1 (t 1.27, 51 cases), +0.53 % for 1 to 2 (36 cases) and +0.54 % above 2 (8 cases). The correlation between the scaled rise and the next-day excess was +0.048, so the size of the rise did not predict any giveback. This matches the verdict's weighted short excess of +0.045 % (t 0.19) and its unusual move of +0.01 % per case, against a cost of 0.31 % per trade.
- **F2:** The short side lost in each of the 4 explore windows that held rise days (short-direction next-day excess: w7 -0.46 %, w10 -0.05 %, w13 -0.71 %, w17 -0.33 %). It also lost in the top two terciles of the rise size (-0.55 % each, t -0.92 and -1.09). No part of the data showed the giveback.
- **F3:** Where the market moved clearly, it moved against the short, after both rises and falls. A rise that followed a 5-day gain went on rising over 2 days (short excess -1.57 %, t -2.03, 43 days). A rise closing mid-range went on rising over 3 days (short excess -4.02 %, t -3.23, 11 days).
- **F4:** The fall half of the brief does show in falling agitated markets. Falls of more than one scaled unit rebounded +2.05 % the next day (t 2.42, 20 cases), and the down-day correlation with the next day was -0.128. Shorting those falls lost 2.07 % (t -2.58 by day, 17 days). This effect is long-side only, outside this research's short box.
- **F5:** The falling agitated regime itself drifted up the next day in these windows: raw mean +0.82 % (t 2.59 over 162 days, 333 cases). Short positions in this box started at a disadvantage. The 5-day short-direction excess was only +2.59 % for small falls (t 1.26, 12 days), which is not reliable.

## Ideas
- No ideas: In falling agitated markets, the theme's situations (scaled rises, and falls of any size) were followed by rebounds or continuation upward at the 1-, 2- and 3-day horizons, never by a fall a short could capture (F1–F5). So the theme's effect is not in the data on the short side this research is limited to.

Explorations: `exploration/` (each round's function and its result). Ideas: `ideas/`.
