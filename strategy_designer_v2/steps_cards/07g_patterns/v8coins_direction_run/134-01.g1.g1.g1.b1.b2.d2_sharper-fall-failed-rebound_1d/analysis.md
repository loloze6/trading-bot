---
line: 7.g patterns
backtest: 134-01.g1.g1.g1.b1.b2.d2_sharper-fall-failed-rebound_1d
idea tested: 134-01.g1.g1.g1.b1.b2.d2_sharper-fall-failed-rebound
step 5: no effect
step 6: not profitable enough
mode: one call
explorations: 2
cost: 0.5305 USD
---
## Findings
- **F1:** In falling calm, a sharp one-day fall (more than 1.5 usual daily moves) followed by two more days below the fall day's close was followed by a drift-adjusted 10-day return of -8.71 % (t -3.37, 21 non-overlapping cases), against -1.37 % (t -0.83, 35 cases) when the two days rebounded above the fall day's close; the difference is -7.34 % with Welch t -2.40.
- **F2:** That slide-after-sharp-fall decline appears on each coin that has cases, with similar sizes: LTC -9.21 % (8 cases), XMR -9.56 % (8 cases) and XRP -8.05 % (4 cases).
- **F3:** The same contrast appears in choppy calm, where sharp fall plus slide gave -9.10 % (t -3.65, 10 cases) against -3.70 % after a rebound (t -1.95, 20 cases); in the agitated regimes, sharp fall plus slide was positive (choppy agitated +8.94 %, t 2.63, 6 cases).
- **F4:** The tested grading did not hold. Among falling-calm failed rebounds, the fall-sharpness terciles gave short returns of +5.16 %, -0.01 % and +3.49 % (33 cases each), and the slide-depth terciles gave +3.15 %, +6.59 % and -1.10 %. Neither is monotone, and step 5's slope t was 0.92.
- **F5:** Part of the decline is the calm regimes' own drift. All falling-calm grid cases gave -3.47 % (t -2.75, 107 cases), and two-day slides with no sharp fall before them gave -4.86 % (t -3.05, 57 cases). The brief's claim that these carry no decline is not supported, and the sharp-fall-plus-slide excess over the regime is about -5 %.
- **F6:** Separately from the theme, the next-day return after a Friday close was +0.84 % (t 4.36, 808 bars; Welch against the other weekdays t 3.06). It was positive in all 6 years (t above 2 in 2019, 2020 and 2021) and largest in falling agitated (+1.21 %, t 4.11, 52 bars). It is a calendar condition with no grading found, and the map already holds a late-week gain idea for rising markets (045-01).

## Ideas
- `134-01.g1.g1.g1.b1.b2.d2.g1_calm-unretraced-sharp-fall-slides` (from F1, F2, F3, F4, F5): In a calm market, after a one-day fall that is sharp against the coin's usual daily move, the less of that fall the next two days take back, a further slide below the fall day's close being the least, the larger the coin's fall over the following ten days.

Explorations: `exploration/` (each round's function and its result). Ideas: `ideas/`.
