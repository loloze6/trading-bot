---
line: 7.g patterns
backtest: 134-01.g1.b1.b2.b1_failed-rebound-slide-more-coins_1d
idea tested: 134-01.g1.b1.b2.b1_failed-rebound-slide-more-coins
step 5: inconclusive
step 6: not profitable enough
mode: one call
explorations: 2
cost: 0.4642 USD
---
## Findings
- **F1:** In a calm market, whatever the trend, a one-day fall of at least 2 usual daily moves is followed two days later by a 20-day return 14.1 % below the coin's drift (t −3.60, cases of one day pooled; 40 cases on 26 days). After the same fall in an agitated market the return is +12.2 % above drift (t 0.75; 15 cases). With a 1.5-move fall the split holds: calm −9.7 % (t −2.83; 64 cases, 41 days) against agitated +21.9 % (t 2.51; 42 cases, 28 days).
- **F2:** In calm markets the decline grows with the size of the fall two days back. Falls of 2.5 moves or more give −20.6 % (t −2.01; 6 cases). Falls of 1.5 to 2.5 moves give −6.3 % to −12.1 % (t −3.20 on the 24 cases between 1.5 and 2). Falls of 1 to 1.5 moves give −1.3 % (t −0.23; 49 cases). All calm days on the non-overlapping grid give −5.0 % (t −1.81; 130 cases).
- **F3:** How far the coin recovered in the two days after the fall does not grade the later decline the way the brief says. In calm markets after a fall of 2 moves or more, the 20-day excess by recovery is: further slide below −1 move −8.4 % (7 cases), −1 to 0 −22.1 % (12), 0 to +1 −23.4 % (8), above +1 −3.9 % (13). Among non-rebounds, recovery and the 20-day excess correlate at −0.26, the opposite sign to the brief's grading.
- **F4:** The weak-recovery decline is not confined to falling calm, though it is largest there. For a fall of 2 moves or more followed by a recovery of 0 or less: falling calm −22.2 % (t −3.21; 12 cases, 8 days), rising calm −7.9 % (t −2.26; 4 cases), choppy calm −8.6 % (3 cases). With a 1.5-move fall, rising calm reaches −18.5 % (t −2.75; 8 cases, 7 days).
- **F5:** The calm-market decline after a sharp fall already shows over 10 days and has the same sign in every window group. Over 10 days it is −8.75 % (t −2.52; 20 cases, 15 days). By window group: w1–w9 −19.9 %, w10–w13 −16.4 %, w14–w18 −7.8 %.
- **F6:** A two-day slide of more than one usual move with no sharp fall before it, in falling calm, gives only −3.1 % (t −1.13; 53 cases), about the calm baseline. The sharp fall, not the slide, carries the effect.
- **F7:** The book earned in only three of eighteen windows: w8 summed +0.19, w9 +0.59, w12 +0.34, and every other window was flat or about zero. Trade results barely relate to the entry forecast (correlation −0.08). This fits a recovery-based grading that does not sort the cases (F3).

## Ideas
- `134-01.g1.b1.b2.b1.g1_calm-sharp-fall-continues` (from F1, F2, F3, F4, F6): In a calm market, the sharper a coin's one-day fall against its usual daily move, the larger its fall over the next twenty days, counted from two days after that fall.
- `134-01.g1.b1.b2.b1.g2_calm-sharp-fall-ten-days` (from F1, F2, F5): In a calm market, the sharper a coin's one-day fall against its usual daily move, the larger its fall over the next ten days, counted from two days after that fall.

Explorations: `exploration/` (each round's function and its result). Ideas: `ideas/`.
