---
line: 7.g patterns
backtest: 134-01_calm-failed-rebound-slide_1d
idea tested: 134-01_calm-failed-rebound-slide
step 5: no effect
step 6: not profitable enough
mode: one call
explorations: 2
cost: 0.4612 USD
---
## Findings
- **F1:** In calm markets, a sharp fall two days back (a one-day return of at most -2 usual daily moves) followed by a further slide was followed by a 10-day excess return of -9.32 % (t -3.02, 22 independent cases on 16 days, 18 % positive). The same fall followed by a rebound was followed by -1.50 % (t -0.60, 31 cases). Slide minus rebound is -8.01 % (Welch t -2.36, 19 against 24 cases).
- **F2:** Inside the slides, the depth below the fall day's close does not grade the later fall. The Spearman rho between the 2-day move and the 10-day excess return is 0.14 (p 0.41, 38 cases, fall threshold -1.5). The slide bin (-2,-1] gives -6.4 % and the shallower (-1,0] bin gives -11.5 %. This is why the tested slope, with its forecast clipped at 0 and standardised, read t +0.51.
- **F3:** Across the whole range of the 2-day move after a calm sharp fall, the later 10-day excess return falls as the recovery shrinks. A rebound of more than 1 usual move gives +0.40 % (t 0.17, 22 cases). A rebound of 0 to 1 gives -4.97 % (t -1.37, 10). A slide of 0 to -1 gives -11.49 % (t -2.25, 12). A slide of -1 to -2 gives -6.41 % (t -2.54, 10).
- **F4:** The calm regime is itself below the coins' normal drift. Calm grid bars by trend read -2.86 % (choppy, t -1.55, 77), -1.83 % (falling, t -1.09, 117) and -3.19 % (rising, t -1.29, 65). Calm 2-day slides with no sharp fall read -3.95 % (t -2.89, 92 cases), which is near that baseline. So the extra fall belongs to the slide after a sharp fall, about 6 to 7 points beyond the regime's own drift.
- **F5:** The failed-rebound decline holds in every calm trend at the -1.5 fall threshold: choppy -8.66 % (t -3.92, 10), falling -8.90 % (t -2.60, 20), rising -9.41 % (t -2.22, 9). The matching rebounds read -1.55 %, -1.71 % and +0.46 %, all with |t| < 1.
- **F6:** The effect rests mostly on 2020 and earlier. In that period the slide reads -11.13 % (t -3.07, 17 cases) against -1.63 % for rebounds. After 2020 it reads -3.16 % (t -1.07, only 5 cases on 2 days).
- **F7:** Saturday coin returns average +0.86 % a day (t 4.44, 808 coin-days), against roughly 0.1 to 0.3 % on other days. This holds in both halves: +0.87 % (t 4.14) up to 2020 and +0.83 % (t 2.08) after. It is a weekday condition with no grading, and it overlaps the held "rising market late week gain" (045-01), so I propose no idea from it.
- **F8:** In rising agitated markets, a sharp fall day (at most -2 usual moves) was followed by a 10-day excess return of +13.3 % (t 2.38, 10 cases). At -1.5 the reading is +5.9 % (t 1.61, 30 cases). This is thin, it is one of many angles I looked at, and long rebounds already fill the map, so I propose no idea from it.

## Ideas
- `134-01.g1_calm-sharp-fall-recovery-shortfall` (from F1, F2, F3, F4, F5): In a calm market, after a one-day fall that is sharp against the coin's usual daily move, the less the coin has recovered two days later (its close then against the fall day's close, in usual daily moves, from a strong rebound down to a further slide), the larger its fall over the next ten days.

Explorations: `exploration/` (each round's function and its result). Ideas: `ideas/`.
