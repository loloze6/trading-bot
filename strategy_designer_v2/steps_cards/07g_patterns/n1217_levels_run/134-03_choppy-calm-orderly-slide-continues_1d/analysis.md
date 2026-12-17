---
line: 7.g patterns
backtest: 134-03_choppy-calm-orderly-slide-continues_1d
idea tested: 134-03_choppy-calm-orderly-slide-continues
step 5: no effect
step 6: not profitable enough
mode: one call
explorations: 2
cost: 0.4356 USD
---
## Findings
- **F1:** The tested slide did not continue. In choppy calm, the 10-day excess short return was +0.39 % per case (t 0.33, 161 cases on 134 days, 0.033 of a usual move). The evenness grading ran the wrong way: the larger-forecast half did 2.35 % worse than the smaller half. On my 10-day grid, the least even third of choppy calm falls gave -5.1 % excess against -2.6 % and -3.9 % for the more even thirds (11 cases each), so there is no grading by evenness.
- **F2:** A swing that has widened is the strongest pattern I found. In choppy calm, the third of 10-day grid cases with the highest 20-day/90-day swing ratio had a 10-day excess return of -6.1 %, with a day-clustered t of -3.29 (18 cases on 14 days). The low and mid thirds were -0.1 % (t -0.06, 12 cases) and +0.1 % (t 0.03, 17 cases).
- **F3:** The widened-swing fall is specific to choppy calm. The high swing-ratio third had a 10-day excess of -0.0 % in rising calm (t -0.00, 28 cases), -1.9 % in falling calm (t -0.71, 40 cases) and +5.6 % in rising agitated (t 1.04, 20 cases). Across all regimes together the swing-ratio quartiles were not ordered (+3.9 %, -2.7 %, -3.0 %, +1.2 %).
- **F4:** The brief's depth effect is there in choppy calm but not sure. The deepest quartile of 20-day returns (-34 % to -10 %) gave a 10-day excess of -5.4 % (t -1.88, 18 cases), against -3.4 %, +2.7 % and -2.1 % for the higher quartiles. The 15-day excess after the deeper half of 10-day falls was -15.5 % (t -3.85), but on only 11 cases.
- **F5:** A moderate one-day drop rebounds the next day across all regimes. After a day between -1 and -2 of its 20-day swing, the next-day excess was +0.99 % (day-clustered t 2.81, 568 cases on 293 days), three times the 0.33 % trade cost. This rebound is already held by the long strategies acting in every regime. In choppy calm it is absent (+0.36 %, t 0.45, 77 cases).
- **F6:** Thursday and Friday closes were followed by the highest next-day returns: +0.65 % (t 3.60, 1034 days) and +0.71 % (t 4.27, 1018 days), against -0.04 % to +0.41 % on the other weekdays. This is already held (045-01, late-week gain).

## Ideas
- `134-03.g2_choppy-calm-deep-slide-fifteen-days` (from F4, F1): In a choppy, calm market, a coin that has fallen over its last 10 days keeps falling over the next 15 days, and the deeper that 10-day fall, the larger the further fall.

## Discoveries (off the brief's theme: each becomes a brief, `discoveries/`)
- `134-03.g1_choppy-calm-swing-expansion-fall` (from F2, F3): In a choppy, calm market, a coin whose day-to-day swing over the last 20 days has grown large against its swing over the last 90 days falls over the next 10 days, and the larger that growth, the larger the fall.

Explorations: `exploration/` (each round's function and its result). Ideas: `ideas/`.
