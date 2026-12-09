---
line: 7.g patterns
backtest: 114-03_sharp-break-young-rebound_1d
idea tested: 114-03_sharp-break-young-rebound
step 5: mismatch
step 6: not profitable enough
mode: one call
explorations: 2
cost: 0.5470 USD
---
## Findings
- **F1:** Inside the falling state the move weakens as the state ages, which is the reverse of the brief's claim. Measured on a 10-day grid with each coin's drift removed, falling states in their first 20 days returned +0.2 % (t 0.08, 50 cases) and those 20 to 45 days old +4.5 % (t 1.60, 29). States 45 to 90 days old returned −5.6 % (t −2.45, 18). Counting states already running when the window began gives the same pattern: +1.2 % (85), +1.6 % (64), −3.7 % (t −2.21, 58). Across all 210 falling cases the Spearman correlation of age with the 10-day excess return is −0.12 (p 0.083).
- **F2:** How a 10-day bounce ends inside a falling state depends on the state's age, and again runs opposite to the brief.
- **F3:** The tested forecast did not order the falling-state 20-day moves. By forecast quintile the 20-day excess returns were +3.5 %, +0.8 %, −0.4 %, −9.9 % and +4.4 % (22 cases each; top quintile t 0.78). By depth of the past 30-day fall they were also unordered: the deepest quintile gave +3.4 % (t 0.51, 16 cases).
- **F4:** The book lost money while the coins rose. It averaged −0.82 bps a day against +29.8 bps for holding the coins. In its falling bars it held a long position only 31 % of the time, so most of its time in the regime was spent short.
- **F5:** The falling-state 20-day excess swings strongly by year, so window composition weighs heavily: −14.7 % in 2018 (t −4.83, 28 cases) against +15.0 % in 2020 (t 2.56, 21 cases).
- **F6:** In a choppy market, coins far below their 30-day high kept falling. The quartile furthest from the high returned −7.1 % excess over 10 days (t −3.34, 40 cases). The next quartiles gave −2.1 %, +1.4 % and −0.8 %. In falling states the same quartile gave −0.3 % (t −0.14, 61 cases). These results come from roughly 40 groups examined, so only t-values beyond about 3 stand out clearly; F1 and F2 are suggestive and F6 is the strongest.

## Ideas
- `114-03.g1_aged-downtrend-keeps-sliding` (from F1, F3): In a falling market, the more days that have passed since the coin's falling state began, the larger its fall over the next 10 days.
- `114-03.g2_young-decline-bounce-continues` (from F2, F1): In a falling market, the larger the coin's rise over the past 10 days and the fewer days since its falling state began, the larger its rise over the next 10 days.

## Discoveries (off the brief's theme: each becomes a brief, `discoveries/`)
- `114-03.g3_choppy-deep-below-high-slides` (from F6): In a choppy market, the further the coin's close lies below its highest close of the past 30 days, the larger its fall over the next 10 days.

Explorations: `exploration/` (each round's function and its result). Ideas: `ideas/`.
