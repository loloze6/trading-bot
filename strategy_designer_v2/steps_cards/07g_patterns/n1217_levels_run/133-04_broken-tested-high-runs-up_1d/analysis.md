---
line: 7.g patterns
backtest: 133-04_broken-tested-high-runs-up_1d
idea tested: 133-04_broken-tested-high-runs-up
step 5: no effect
step 6: not profitable enough
mode: one call
explorations: 2
cost: 0.4205 USD
---
## Findings
- **F1:** The tested high-break failed, and it does not grow with the touch count. Breaks up through swing highs earn more after 1 touch (+1.55 % excess over 5 days, t 1.33, 409 cases) than after 4 or more touches (−0.13 %, t −0.04, 32 cases). Step 5's touch-count slope is −2.0e-06 and its size is 0.040 of a usual move (t 0.78, 463 days). So the brief's "more tests, stronger break" grading is not in these bars.
- **F2:** In a falling calm market, a close below a past 90-day swing low is followed by a 5-day excess return of −2.74 % (t −3.61, 126 non-overlapping cases). That is the strongest single cell found in two rounds. It is about twice the regime's own grid mean of −1.43 % (t −2.11, 291 cases), so the break adds to the regime's weakness rather than only repeating it.
- **F3:** The touch count does not grade this either. Within those falling calm down-breaks, levels with 3 or more touches give −1.73 % (t −1.11, 33 cases) and levels with fewer give −3.10 % (t −3.56, 93 cases).
- **F4:** In falling calm, the lowest fifth of 5-day past returns is followed by −4.03 % excess (t −2.40). This is momentum on the downside in the same regime as F2.
- **F5:** In falling calm, breaks up through swing highs also end lower (−2.67 %, t −2.76, 71 cases). This is the relief-rally fade the regime map already holds (074-01.b1.g2 and 070-01 family), so it is not a new idea here.
- **F6:** No other angle stands out against the number of cells read, so I treat them as chance:

## Ideas
- `133-04.g1_calm-downtrend-low-break-continues` (from F2, F3, F4): In a falling, calm market, when a coin closes below a low it had bounced from within the past 90 days, it keeps falling over the next 5 days, and the further the close sits below that low, the larger the further fall.

Explorations: `exploration/` (each round's function and its result). Ideas: `ideas/`.
