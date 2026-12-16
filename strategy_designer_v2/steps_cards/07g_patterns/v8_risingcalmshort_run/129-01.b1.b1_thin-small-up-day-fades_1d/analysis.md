---
line: 7.g patterns
backtest: 129-01.b1.b1_thin-small-up-day-fades_1d
idea tested: 129-01.b1.b1_thin-small-up-day-fades
step 5: no effect
step 6: not profitable enough
mode: one call
explorations: 2
cost: 0.3943 USD
---
## Findings
- **F1:** On the rising calm grid (171 to 208 non-overlapping 5-day cases), the thin-volume reading does not grade the next 5 days: the log volume ratio against the 30-day mean has Spearman rho 0.010 (p 0.90) with the unusual 5-day move, and its lightest quintile is followed by +1.0 %, against the drift, not a fall.
- **F2:** Thin-volume up days in rising calm are followed by an unusual move of +1.5 % over 5 days (51 cases), against +5.7 % after heavy-volume up days (Welch t -1.26). Thin up days rise less than heavy ones but do not fall, so the brief's short side has no support.
- **F3:** What does grade the 5-day unusual move in rising calm points the long way, not the short way. The day's scaled rise has rho 0.164 (p 0.032; top quintile +6.0 %, t 1.84). Nearness to the 20-day high has rho 0.255 (p 0.0008; top two quintiles +2.6 % and +5.9 %, t 2.11 and 2.13). This is the continuation family the regime map already holds 27 times in rising calm long (nearness to high, calm rise continuation).
- **F4:** No short-side reading stands out. Down days are followed by -1.5 % (t -1.57, 73 cases), with no grading by their size (rho 0.031, p 0.79) or their volume (rho -0.17, p 0.15). The lowest scaled-rise quintile gives -1.2 % (t -0.86), and the middle nearness-to-high quintile gives -1.7 % (t -1.34).
- **F5:** The book's losses come from shorting into a drift that favours longs. The idea's unusual move is +0.45 % per case (t 0.97, 317 days), against a normal drift of -0.72 % in the short direction. The book's Sharpe is -0.99, with a yearly return of -37 % over 3.96 years.
- **F6:** Nothing else separates rising calm cases in a way that holds across windows or weekdays. The weekday means swing between -2.7 % and +4.3 % on about 30 cases each. The same nearness and day-size readings change sign between windows w1–w14 and w15–w18 (scaled rise rho 0.33 against -0.05).

## Ideas
- No ideas: In rising calm markets no short-side pattern stood out from chance across the volume, day-size, recent-return, nearness-to-high, close-in-range, range, volatility, weekday, window and coin angles I examined. The only graded readings (F3) favour continuation upward, which is long-side and already held many times on the regime map.

Explorations: `exploration/` (each round's function and its result). Ideas: `ideas/`.
