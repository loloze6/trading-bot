---
line: 7.c no effect
backtest: 092-01.e1.e1_calm-run-pause-ten-days_4h
idea tested: 092-01.e1.e1_calm-run-pause-ten-days
step 5: no effect
step 6: profitable enough
mode: one call
explorations: 2
cost: 0.4755 USD
---
## Findings
- **F1:** Over the plan's ten-day horizon (60 bars), inside rising calm, the coin rose more than usual by only +1.32 % per case (t 1.09, 197 cases on 133 days), and the move did not grow with the run's length: 1-bar runs gave +1.79 % (t 1.57) and 6+-bar runs +0.88 % (t 0.35), with a rank correlation of run length against the 60-bar unusual move of 0.012 (1,992 events). Ten days washes out the graded effect.
- **F2:** Over three to five days, inside rising calm, the rise grows with the run's length. At 18 bars (3 days) it goes from −0.24 % for 1–2-bar runs (t −0.52), to +0.33 % for 3-bar runs, +1.21 % for 4–5-bar runs (t 1.75) and +2.59 % for 6+-bar runs (t 2.25, 59 cases). At 30 bars (5 days) it is +0.92 % for 1–2-bar runs, +2.20 % for 4–5-bar runs (t 2.02, 136 cases) and +3.64 % for 6+-bar runs (t 2.16, 53 cases).
- **F3:** It is the run's persistence, not its gain, that carries the 3-day move inside rising calm. Regressing the 18-bar unusual move on log(run length) and on the run's gain in volatility units gives a slope on run length of +0.022 (t 2.03) and a slope on gain of −0.001 (t −0.49), over 497 cases. Among big-gain runs, those of 4+ bars gained +1.52 % (t 2.27) against +0.34 % (t 0.68) for runs under 4 bars.
- **F4:** Outside rising calm the gradient is weak. At 18 bars, 6+-bar runs gave +1.06 % (t 1.15) and 4–5-bar runs +0.22 % (t 0.48); at 30 bars, 1–3-bar runs gave −0.64 % and −0.85 % (t −1.26 and −1.40). The effect lives in the calm uptrend.
- **F5:** The 3-day rise after 4+-bar runs inside rising calm points up on most coins and years, though few cases stand alone:
- **F6:** The ten-day reading is driven by a few episodes. At 60 bars inside the profile, 2018 gave −16.5 % on 10 cases (t −5.04) and 2017 +19.2 % on 6 cases, so the long horizon mixes later trend changes into the pause's continuation.
- **F7:** The book was profitable mostly from the coins' drift. Per ten-day case the total move was +2.13 %, of which the normal drift was +1.63 % and the unusual move only +0.50 % (t 0.64). At five days, by contrast, the unusual move after 4+-bar runs (+2.2 % to +3.6 %) is 9 to 15 times the 0.24 % cost of a trade.

## Ideas
- `092-01.e1.e1.c1_calm-run-pause-five-days` (from F1, F2, F3, F4, F5, F7): In a rising, calm market, when an unbroken run of rising 4-hour bars ends with its first down bar, the coin rises further over the next five days, and the more rising bars the run lasted, the larger that rise.
- `092-01.e1.e1.c2_calm-run-pause-three-days` (from F2, F3, F4, F5): In a rising, calm market, when an unbroken run of rising 4-hour bars ends with its first down bar, the coin rises further over the next three days, and the more rising bars the run lasted, the larger that rise, whatever the size of the run's gain.

Explorations: `exploration/` (each round's function and its result). Ideas: `ideas/`.
