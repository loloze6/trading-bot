---
line: 7.g patterns
backtest: 122-02.d2_burst-ending-a-long-leg_1d
idea tested: 122-02.d2_burst-ending-a-long-leg
step 5: mismatch
step 6: not profitable enough
mode: one call
explorations: 2
cost: 0.5406 USD
---
## Findings
- **F1:** In the falling agitated bars the coins rose more than usual over 5 days on average: 79 non-overlapping cases on 42 days, a total move of +3.13 % and an unusual move of +1.53 %. That is far above the 0.34 % cost of one trade. But the idea's own forecast did not grade it: the low tercile of forecast had +0.20 % (t 0.10), the middle +3.13 % (t 1.18) and the top +1.26 % (t 0.42).
- **F2:** The age of the leg since the 60-day closing high gave a hump, not a graded effect. The middle tercile (30 to 52 days) rose more than usual: +1.54 % at 1 day (t 2.30, 114 cases), +2.90 % at 2 days (t 2.52, 56 cases) and +5.49 % at 5 days (t 2.09, 23 cases). The oldest tercile (52 to 59 days) was flat at every horizon (+0.10 %, -0.12 %, -0.69 %; t at most 0.21). These horizons share bars, so this is one weak reading, not three.
- **F3:** The single-day fall scaled by recent swing rebounded on the next day only. Its lowest tercile gave +1.19 % (t 2.40, 126 cases on 83 days), against -0.12 % and +0.12 % for the other terciles. At 5 days it gave +0.29 % (t 0.10), so the rebound fades within a day. Falls rebounding in falling agitated markets are already held on the map (for example 122-02.d1, 047-01.b1, 041-03).
- **F4:** A lower recent swing against its own 60-day median went with larger 5-day and 10-day rises. At 5 days the low tercile gave +7.25 % (t 1.88, 20 cases on 12 days) and the high tercile -1.58 % (t -0.67). At 10 days the low tercile gave +17.9 % (t 2.44), but on only 10 cases over 6 days, so it cannot be told from chance.
- **F5:** Nothing else separated the cases. The 3-day and 10-day fall, the close's place in its day range, the volume ratio, the weekday, the year and the coin all stayed under |t| 2, apart from one middle 3-day tercile (+5.52 %, t 2.43, not graded). About 40 groupings were read on at most 79 five-day cases, so a single t near 2.4 is what chance alone would produce.

## Ideas
- No ideas: Across about 40 groupings on only 79 five-day cases (42 days), no pattern stands out beyond chance. The best readings (F2, F3, F4) are hump-shaped, too thin, or already held on the regime map, so no graded new idea is supported in falling agitated markets for longs.

Explorations: `exploration/` (each round's function and its result). Ideas: `ideas/`.
