---
line: 7.g patterns
backtest: 134-01.g1.b1.g1.d1.d2.b2_sharper-unbounced-fall-deeper-slide_1d
idea tested: 134-01.g1.b1.g1.d1.d2.b2_sharper-unbounced-fall-deeper-slide
step 5: inconclusive
step 6: not profitable enough
mode: one call
explorations: 2
cost: 0.4738 USD
---
## Findings
- **F1:** In a calm market, a sharp one-day fall (2 or more usual daily moves, read two days later) was followed by a 20-day move of -14.1 % beyond the coin's normal drift (t -3.67, 40 cases on 26 days). In an agitated market the same fall was followed by +12.2 % (t 0.78, 15 cases), so the fall continues only in calm markets.
- **F2:** The tested condition, no rebound over the two days, is not what carries the decline. In calm markets, sharp falls that failed to rebound gave +15.8 % short-signed unusual move (t 3.24, 22 cases, 15 days). Sharp falls that did rebound still gave +11.5 % (t 2.49, 27 cases, 16 days). Two-day slides with no sharp fall before them gave +8.8 % (t 3.30, 73 cases, 49 days). This contradicts two of the brief's three claims.
- **F3:** The size of the fall grades the decline, but the depth of the slide does not. Among calm failed rebounds, the sharpest third of falls (-3.8 to -2.6 usual moves) gave +31.7 % short-signed unusual move, against +4.4 % and +9.1 % for the other thirds (Spearman -0.46, p 0.033, 22 cases). The slide depth showed no grading (Spearman 0.002, p 0.99).
- **F4:** On the unconditional 20-day grid, calm markets show the same grading and agitated markets do not:
- **F5:** Calm grid cases whose worst one-day move over the last five days was 2 or more usual moves down gave +10.3 % short-signed unusual move (50 cases). Cases with no day below -1 usual move gave +2.6 % (100 cases), a difference with Welch t 2.14. The effect points the same way in every slice:
- **F6:** The book's mean return on days in a position was 0.38 % in falling-trend days (314 days), 0.19 % in choppy (105) and 0.04 % in rising (98). The coin's mean daily return on those short days was -0.54 %, -0.40 % and -0.07 % respectively.

## Ideas
- No ideas: every idea is a discovery

## Discoveries (off the brief's theme: each becomes a brief, `discoveries/`)
- `134-01.g1.b1.g1.d1.d2.b2.g1_calm-sharp-fall-continues` (from F1, F2, F3, F5): In a calm market, the sharper a coin's largest one-day fall over the last five days, measured in usual daily moves, the larger the coin's fall over the next twenty days, whether or not it bounced in between.
- `134-01.g1.b1.g1.d1.d2.b2.g2_calm-three-day-drop-continues` (from F2, F4): In a calm market, the larger a coin's three-day fall measured in usual daily moves, the larger its fall over the next twenty days.

Explorations: `exploration/` (each round's function and its result). Ideas: `ideas/`.
