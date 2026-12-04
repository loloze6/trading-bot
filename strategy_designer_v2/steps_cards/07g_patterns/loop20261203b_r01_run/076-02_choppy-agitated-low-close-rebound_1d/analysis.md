---
line: 7.g patterns
backtest: 076-02_choppy-agitated-low-close-rebound_1d
idea tested: 076-02_choppy-agitated-low-close-rebound
step 5: inconclusive
step 6: not profitable enough
mode: one call
explorations: 2
cost: 0.5516 USD
---
## Findings
- **F1:** In choppy agitated bars, the next-day excess return is largest after the sharpest falls: the bottom fifth of one-day returns scaled by the coin's prior 60-day swing (z from -9.5 to -0.58) is followed by +1.88 % (t 2.47 with the cases of one day pooled; 134 cases on 101 days). The other four fifths give -0.53 % to +0.50 % (all |t| < 0.91). On raw one-day returns, the bottom fifth (falls beyond -3.75 %) gives +2.43 % (t 3.82, 151 cases), and the next fifth gives -0.06 %.
- **F2:** The rebound after a sharp fall belongs to the agitated regimes. With one threshold for all regimes (the bottom fifth of the scaled return), next-day excess is +1.94 % in choppy agitated (t 2.48, 98 days) and +1.54 % in falling agitated (t 2.03, 41 days). It is +0.05 % in choppy calm (t 0.08), +0.09 % in falling calm (t 0.21), +0.13 % in rising calm (t 0.30) and +0.27 % in rising agitated (t 0.51).
- **F3:** The choppy-agitated rebound after sharp falls is broad. Its next-day mean is positive on all 6 coins (+1.00 % on XRP to +2.36 % on ZEC). It is positive in all 5 years (+0.82 % in 2017 to +3.99 % in 2019), and in 9 of 10 windows (the exception is w16, -2.13 % on 4 cases).
- **F4:** The rebound is strongest at the extreme of the falls. Among choppy-agitated down days split in thirds by scaled size, the deepest third gives +2.66 % next day (t 2.85, 77 days), the middle third -0.37 % (t -0.42), and the mildest third +1.13 % (t 1.83). The effect sits in the tail and is not a smooth line.
- **F5:** The size of the fall and a low close overlap but each carries some of the rebound. The scaled return and the close location have a Spearman correlation of 0.78. A sharp drop with a close in the lowest quarter of the range gives +1.76 % (t 2.24, 62 days). A sharp drop without a low close gives +2.08 % (t 1.37, 45 days), and a low close without a sharp drop +1.45 % (t 1.43, 57 days). Ordinary days give -0.06 % (t -0.17, 364 days).
- **F6:** Close location in choppy agitated bars is strongest at the two extremes. The lowest fifth of close location gives +1.66 % next day (t 2.93, 151 cases) and the highest fifth -1.32 % (t -3.34, 155 cases), while the three middle fifths sit between +0.34 % and +0.77 % (|t| < 1.3). The tested linear grading misses this shape, which fits the failed grading check (Welch t 1.46).

## Ideas
- No ideas: every idea is a discovery

## Discoveries (off the brief's theme: each becomes a brief, `discoveries/`)
- `076-02.g1_choppy-agitated-sharp-drop-rebound` (from F1, F2, F3, F4, F5): In a choppy, agitated market, a coin that falls sharply over a day, measured against its usual daily swing over the past two months, rises over the next day, and the larger the fall relative to that swing, the larger the rise.

Explorations: `exploration/` (each round's function and its result). Ideas: `ideas/`.
