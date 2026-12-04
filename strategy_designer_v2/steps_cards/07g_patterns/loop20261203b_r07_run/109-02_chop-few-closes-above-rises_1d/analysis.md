---
line: 7.g patterns
backtest: 109-02_chop-few-closes-above-rises_1d
idea tested: 109-02_chop-few-closes-above-rises
step 5: no effect
step 6: not profitable enough
mode: one call
explorations: 2
cost: 0.3887 USD
---
## Findings
- **F1:** Inside choppy agitated, the 30-day closing rank, which is the tested forecast's own value, does not grade the next 5 days. On the 5-day grid its Spearman rho with the excess return is 0.113 (p 0.26, 102 cases), and the quintile means are -2.06 / -4.09 / +0.77 / +7.85 / +0.85 %, so the top quintile does no better than the middle (t Q5−Q1 0.55).
- **F2:** The 30-day return is the strongest grader in the regime, but not by enough to stand out among the 13 features and 3 horizons read. At 5 days its rho averages 0.27 over the five grid offsets (range 0.22 to 0.32, OLS t averaging 2.01, about 98 cases each). Its overlapping terciles give -3.83 % (90 days), +2.84 % (143 days) and +4.69 % (120 days).
- **F3:** That 30-day-return effect does not hold window by window. On all regime bars at 5 days, its rho is -0.92 in w16 (48 bars), -0.49 in w10 (26) and -0.17 in w15 (115), against +0.32 in w17 (202) and +0.21 in w4 (77). The pooled slope therefore rests on one or two windows.
- **F4:** Distance below the 30-day high grades weakly and unevenly. Its rho averages 0.14 at 5 days (t 1.81) and 0.20 at 10 days (t 1.51), and is negative in w10 (-0.49) and w16 (-0.53). None of its versions, scaled or not, reaches t 2.
- **F5:** A close low in the day's range is followed by a larger rise, but this is weak and already held. The rho is -0.15 at 5 days (t -1.38) and -0.26 at 10 days (t -2.17, about 61 cases), and it is negative on all five coins (-0.03 to -0.24). The map already holds this effect in choppy agitated long: 076-02.b1, 077-01, 077-01.b1 and 077-03.d1, the wide-day / low-close rebound family.
- **F6:** Nearness to the month high does carry a measurable 5-day effect, but outside this regime. The 30-day rank has rho 0.132 (p 0.0003, 735 grid cases) and distance below the high 0.110 (p 0.003). That is the rising/calm nearness-to-high family the map already holds (034-01, 034-01.b1, 035-01.b1).
- **F7:** Nothing else stands out inside the regime.

## Ideas
- No ideas: In choppy agitated long, the only grader near t 2 is the 30-day return (F2). It is one of many features read and flips sign in three of six readable windows (F3); the month-high nearness theme shows no graded effect (F1, F4); and the remaining patterns are already held (F5, F6) or are noise (F7).

Explorations: `exploration/` (each round's function and its result). Ideas: `ideas/`.
