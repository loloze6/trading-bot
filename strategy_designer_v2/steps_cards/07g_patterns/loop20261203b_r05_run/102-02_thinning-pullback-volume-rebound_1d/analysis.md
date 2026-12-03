---
line: 7.g patterns
backtest: 102-02_thinning-pullback-volume-rebound_1d
idea tested: 102-02_thinning-pullback-volume-rebound
step 5: no effect
step 6: not profitable enough
mode: one call
explorations: 2
cost: 0.4094 USD
---
## Findings
- **F1:** On the explore half, the tested forecast does not predict the 5-day excess return inside rising calm. Its slope t is 0.34 over all 188 grid cases on 107 days, and -0.30 on the 135 pullback cases. The top quintile of pullback cases earned -1.30 %, against -1.61 % for the bottom quintile.
- **F2:** The brief's own measure also shows nothing. This is the volume since the 10-day high divided by the volume of the 10 days of advance before it. Its slope t is -0.48 on 124 pullback cases on 73 days. The lightest-volume quintile earned +2.04 % and the heaviest +0.01 %, but the quintiles in between are not ordered (+0.39 %, -0.63 %, +0.62 %). A depth × lightness product does no better (t -0.24).
- **F3:** Pullback cases (close below the 10-day closing high) earned +0.14 % over the coin's normal 5-day drift (135 cases, std 9.3 %). Cases at the high earned +5.26 % (37 cases, std 17 %). The at-high mean rests on very few cases and includes one window w16 case of +64.7 %, so the gap cannot be told from chance.
- **F4:** Of 16 features tried on two samples (32 tests), only three reached |t| ≥ 2 on the full rising-calm grid: the 1-day return (t 2.28), the 20-day drawdown (t 2.00) and the distance to the 20-day mean (t 1.98). All are continuation-shaped. On pullbacks alone each drops below 2 (t 1.73, 1.62 and 1.78). With this many tests, about one or two such t-values are expected by chance.
- **F5:** The book's gain on rising-calm coin-days in a position averages 0.40 % a day (t 2.92 on 641 coin-days, consecutive days not independent). Step 6 found its Sharpe 0.24 below holding's, so this gain is the coin's rising drift, not timing. Its worst 5 % of days and its best 5 % of days look much alike before the day:
- **F6:** By weekday, coin and window, the 5-day excess return swings widely on cells of 1 to 71 cases (weekdays -2.9 % to +5.3 % on about 26 cases each; ZEC +7.8 % on 12). No cell is large enough to stand apart from the 9 % per-case dispersion.

## Ideas
- No ideas: Across the forecast, the brief's pullback-to-advance volume ratio, 16 bar features (on all cases and on pullbacks), weekdays, coins, windows and the book's best and worst days in rising calm, no pattern stands out beyond what about 32 tests on 188 cases would give by chance. The volume reading of pullbacks shows no graded resumption (F1, F2), so the theme's effect is not in this data.

Explorations: `exploration/` (each round's function and its result). Ideas: `ideas/`.
