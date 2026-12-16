---
line: 7.g patterns
backtest: 129-01_calm-uptrend-thin-up-day-fades_1d
idea tested: 129-01_calm-uptrend-thin-up-day-fades
step 5: inconclusive
step 6: not profitable enough
mode: one call
explorations: 2
cost: 0.4567 USD
---
## Findings
- **F1:** The volume pattern runs against the theory. On up days in rising calm (5-day grid, 86 cases), the lightest-volume fifth (volume 0.25 to 0.53 of its 30-day mean) had a short-direction excess return of +0.34 % (t 0.23), while the heaviest fifth (1.47 to 3.56) had −8.5 % (t −1.32), meaning the coin rose 8.5 % above its drift (Spearman rho −0.17, p 0.12). Heavy up days were followed by stronger days than light ones, which is one of the brief's own ways to be wrong.
- **F2:** The tested idea's total move per case is +0.04 % over 5 days, 0.1 times the 0.30 % cost of one trade. Its unusual move of +0.75 % (t 1.66, 299 days) is offset by the coins' normal drift of −0.71 % in the short direction. Across all rising calm bars the mean short-direction excess return is −0.32 % (t −0.40, 208 grid cases), so shorting here starts behind the drift.
- **F3:** The one pattern that holds across every 5-day grid offset is stretch against the 20-day mean, measured in the coin's own daily swings. Coins far below the mean then fell more than their drift: the bottom fifth's short-direction excess was +1.7 %, +1.8 %, +1.8 %, +2.1 % and +0.3 % on offsets 0 to 4. Coins far above it rose more: the top fifth was −4.6 %, −4.8 %, −2.4 %, −5.5 % and −5.4 %. Spearman rho ran from −0.17 to −0.23 with p 0.003 to 0.028 over about 160 cases per offset. Nearness to the 20-day high gives the same picture (rho −0.21 to −0.22, p ≤ 0.012 on offsets 0 to 3).
- **F4:** The short half of F3 is weak on its own. The bottom fifth of the 20-day stretch had t 1.47 at offset 0, and the bottom fifth of nearness to the 20-day high had t 1.34 at most. Most of the rank relation comes from the long side, the continuation near highs (top fifth of nearness to the high −5.9 %, t −2.13), which is already a held rising-calm long family.
- **F5:** No other angle stands out after the number of angles tried. Day size, 3-day return, close location and range width all have quintile |t| < 1.9 and offset-unstable signs. The weekday effect at 1 day (Friday −1.16 %, t −2.73; Monday +1.15 %, t 2.86; 7 groups, about 150 cases each) is borderline once the multiple tests are counted.

## Ideas
- No ideas: The idea's thin-volume effect is absent or reversed (F1, F2), and the only robust pattern (F3) is mostly long continuation near highs. Its short half (F4) is weak on its own and repeats strategies the map already holds in rising calm on both sides (058-03.b1.d2.e1 "calm rise signed average distance", 058-02.b1.b2.b1.b2.b1 "calm rising range position"). I looked at volume ratio, day size, 3-, 10- and 20-day returns, 20-day-high nearness, 20-day-mean stretch, close location, range width, volatility level, weekday, coin and window, at 1-, 3- and 5-day horizons.

Explorations: `exploration/` (each round's function and its result). Ideas: `ideas/`.
