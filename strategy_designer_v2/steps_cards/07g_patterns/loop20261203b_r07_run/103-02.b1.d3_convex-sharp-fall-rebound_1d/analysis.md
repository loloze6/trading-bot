---
line: 7.g patterns
backtest: 103-02.b1.d3_convex-sharp-fall-rebound_1d
idea tested: 103-02.b1.d3_convex-sharp-fall-rebound
step 5: inconclusive
step 6: not profitable enough
mode: one call
explorations: 2
cost: 0.4241 USD
---
## Findings
- **F1:** In choppy agitated bars, the effect sits only in the deepest scaled falls. The lowest sextile of the one-day return over its 60-day swing (mean z −1.22) is followed by a next-day excess return of +2.20 % (t 2.45 with one day's cases together, 99 cases on 74 days, 66.7 % up days). The other five sextiles run from −1.29 % to +1.43 %, none with |t| above 1.85, and they show no grading.
- **F2:** The bottom-z1 rebound is weaker outside choppy agitated markets. In all other regimes together, the lowest sextile (mean z −1.36) is followed by +0.69 % (t 1.99, 692 cases on 342 days), about a third of the choppy agitated move.
- **F3:** In choppy agitated markets, on down days, the rebound grows with the day's volume against its 30-day median. The volume terciles (mean ratio 0.50, 0.98, 3.21) are followed by +0.30 % (t 0.47), +1.03 % (t 1.41) and +1.78 % (t 1.59), about 90 cases each.
- **F4:** Crossing fall depth with volume, the deepest-fall tercile on above-median volume gives +2.33 % (t 2.13, 73 cases on 58 days). The same depth on below-median volume has only 17 cases (+1.92 %, t 1.06). The middle-depth tercile on high volume is negative (−1.05 %, t −0.49), so the volume grading is not clean outside the deepest falls.
- **F5:** On all choppy agitated days, the close location in the day's range orders the next day:
- **F6:** The book's grading by position is consistent but not individually sure. Next-day excess return rises with the held position: 0.13 % flat, 0.55 % (mean position 0.11), 0.96 % (0.47) and 1.75 % (1.02, t 1.99, 41 cases).
- **F7:** The book's gain is concentrated. Of its 289 non-zero days (1930 days), the 10 best carry 91 % of the summed +54.1 %, and the 10 worst sum to −31.7 %.
- **F8:** Across about 80 cells looked at, the remaining angles show nothing that stands out:

## Ideas
- `103-02.b1.d3.g1_heavy-volume-sharp-fall-rebound` (from F1, F3, F4): In a choppy, agitated market, a day a coin falls sharply against its own usual daily swing over the past 60 days rebounds the next day, and the rebound grows with the day's volume against its median over the past 30 days, so the deepest falls on the heaviest volume carry the largest next-day rise.

Explorations: `exploration/` (each round's function and its result). Ideas: `ideas/`.
