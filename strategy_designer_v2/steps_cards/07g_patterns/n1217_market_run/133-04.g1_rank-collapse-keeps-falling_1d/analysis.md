---
line: 7.g patterns
backtest: 133-04.g1_rank-collapse-keeps-falling_1d
idea tested: 133-04.g1_rank-collapse-keeps-falling
step 5: no effect
step 6: not profitable enough
mode: one call
explorations: 2
cost: 0.4773 USD
---
## Findings
- **F1:** The tested situation does not hold up. On the grid used by the verdict (offset 0), the active short cases fell 1.93 % beyond drift over 3 days (t 2.44, 183 cases). The same active bars read on grid offsets 1 and 2 gave −0.30 % (t −0.32, 189 cases) and −0.21 % (t −0.16, 190 cases), and over all 562 active bars the fall was only 0.46 % (0.05 % against on the next day). The one strong reading is an artefact of the grid.
- **F2:** The idea's grading is absent. Active bars in the upper half of places lost fell 0.58 % beyond drift (t 0.82, 278 bars), against 0.34 % (t 0.35, 284 bars) in the lower half; neither can be told from 0. The yearly means are unstable, from +3.44 % in 2018 to −1.57 % in 2021 (177 bars).
- **F3:** Across all grid bars, the day's rank change carries almost no information. Its Spearman with the 3-day excess return is 0.027 over 3,063 cases, and the rank-change deciles are not monotone. Only the largest-drop decile stands apart (−1.68 %, t −2.42, 300 cases), while the largest-gain decile shows −0.19 % (t −0.15). Today's rank alone gives a Spearman of 0.007. The brief's reversal (a gap given back) does not show either way.
- **F4:** The coin's own 5-day return sorts the next 3 days monotonically: from −1.09 % in the bottom quintile to +1.28 % in the top, through −0.56, −0.37 and +0.26 %. Top minus bottom is 2.37 % (Welch t 2.63, 1,164 cases), with similar spreads in agitated (2.44 %, t 1.19), calm (2.11 %, t 1.63) and unknown (2.38 %, t 2.00) agitation. The case-level Spearman is only 0.033, and the 10-day version is weaker (1.81 %, t 2.01; calm 0.10 %).
- **F5:** The book lost on every bar it held a position. All 1,658 bars in a position were short (mean allocation −0.32), and the mean gain per bar before costs was −9.1 bps. The per-case total move (−0.30 %) is −0.9 times the 0.34 % cost of a trade.
- **F6:** The other cells I looked at are isolated and non-monotone, about 80 groupings in all. These covered rank quintile, rank change, 1-day return, volatility, regime, weekday, 5-day mean rank, and their crossings with trend and agitation. Examples are calm with rank quintile 1 (−1.52 %, t −2.02) and calm with 5-day mean rank quintile 1 (−1.47 %, t −2.51); their neighbouring quintiles have the opposite sign or t below 1. Among that many looks, this is what chance produces.

## Ideas
- No ideas: Across about 80 groupings, the only graded pattern is the 5-day return continuing over 3 days (F4, t 2.6). That does not stand out against so many looks. It is off the brief's theme of a gap from the market, and a short-horizon continuation in every regime is already held many times on the map's 82 long all-regime books. The rank-collapse situation itself, its grading and the brief's reversal show nothing beyond chance (F1–F3).

Explorations: `exploration/` (each round's function and its result). Ideas: `ideas/`.
