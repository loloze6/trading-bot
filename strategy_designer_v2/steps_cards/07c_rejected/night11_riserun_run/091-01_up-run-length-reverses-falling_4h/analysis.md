---
line: 7.c no effect
backtest: 091-01_up-run-length-reverses-falling_4h
idea tested: 091-01_up-run-length-reverses-falling
step 5: no effect
step 6: not profitable enough
mode: one call
explorations: 2
cost: 0.3815 USD
---
## Findings
- **F1:** In the falling profile the coin did not fall after an up run ended. Over the next 18 bars (3 days) its raw return was +0.55 % (t 2.08, 1171 non-overlapping cases), and the short cases' total move was -0.40 % (verdict). That loss is larger than the 0.24 % a trade cost, which is why the book lost: Sharpe -0.33, -14.2 % a year.
- **F2:** The fall measured against the drift is not caused by the run ending. At 18 bars, run-end bars in the falling profile were -0.59 % against drift (t -2.22, 1171 cases). Plain up bars were -0.53 % (t -1.95, 1188) and down bars -0.52 % (t -2.02, 1167). Every falling bar was -0.45 % (t -1.69, 1238). The coin simply rises less than its usual drift while its 60-day trend is down.
- **F3:** Length works the wrong way for the idea. At 18 bars, after a run that just ended in the falling profile:
- **F4:** Compared with rises of the same size, run ends add no fall, which meets the brief's third falsifier. Within each quintile of the 1-day gain, run ends and other bars moved the same at 18 bars:
- **F5:** The rise after long runs is strongest where the fall was deepest. With the 60-day return below -30 %, runs of 4 or more bars were followed by +1.74 % against drift over 18 bars (t 1.63, 91 cases). Runs of 1 to 3 bars in the same trend gave -0.51 % to -1.10 %. In shallower falls (-30 % to -10 %), runs of 4 or more gave -0.92 % and -1.07 % (t about -1).
- **F6:** Outside the falling profile, long runs carry on. Runs of 5 or more bars were followed by +1.26 % against drift over 18 bars (t 2.32, 551 cases) and +1.83 % over 36 bars (t 2.16, 471 cases). This is off the theme's situation.
- **F7:** The short-side fall depends on the period and the coin, not on the idea:

## Ideas
- `091-01.c1_long-up-runs-keep-rising` (from F1, F3, F5): In a falling market, the longer the unbroken run of consecutive rising 4-hour bars that has just ended, measured in hours, the larger the coin's rise over the next three days; the deeper the coin's 60-day fall, the larger that rise.

Explorations: `exploration/` (each round's function and its result). Ideas: `ideas/`.
