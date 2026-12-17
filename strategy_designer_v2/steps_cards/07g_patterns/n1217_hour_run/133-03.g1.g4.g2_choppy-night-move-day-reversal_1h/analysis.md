---
line: 7.g patterns
backtest: 133-03.g1.g4.g2_choppy-night-move-day-reversal_1h
idea tested: 133-03.g1.g4.g2_choppy-night-move-day-reversal
step 5: confirmed
step 6: not profitable enough
mode: one call
explorations: 3
cost: 0.6338 USD
---
## Findings
- **F1:** The night move reverses mostly when it comes with heavy trading. In choppy markets, the 4-hour move scaled by the coin's usual 4-hour move, multiplied by its 4-hour volume relative to its 30-day usual volume, predicts the 24-hour reversal at the 01:00 close with t 5.86 (1890 cases, 831 days) and at the 03:00 close with t 4.95 (1870 cases, 812 days). The tested move alone, unweighted, reaches only t 1.09 at the 03:00 close.
- **F2:** The volume-weighted reversal is a night pattern, not an every-hour one. The same choppy measure at the 12:00, 15:00 and 18:00 closes has t 0.05, 1.63 and 0.14. In rising markets it has t -1.00 at 01:00 and 0.38 at 03:00.
- **F3:** In choppy markets, splitting night moves into volume terciles puts the reversal in the heaviest third. The high-volume tercile reverses by 71 bps per case over 24 hours (slope t 2.00, 623 cases), against 10 bps for the low-volume third and -3 bps for the middle third. The high-volume third is positive in each of 2018 to 2021 (111, 53, 31 and 72 bps; t 1.4, 1.9, 1.3, 0.9).
- **F4:** The heavy-volume cases move far more than the average case. Their 0.71 % reversal per case is 2.3 times the 0.31 % cost of a trade, whereas the tested idea's whole-sample total move of 0.19 % per case is 0.6 times that cost.
- **F5:** The reversal is a one-day effect. In choppy markets the 4-hour night move's slope falls from t 1.09 over 24 hours to t 0.11 over 72 hours. In falling markets it falls from t 2.44 to t 0.17.
- **F6:** In falling markets (which the brief, naming no regime, covers), the night reversal comes from night rises. Night rises fade by 26 bps over 24 hours (slope t 3.79, 907 cases, 467 days), while night falls do not reverse (t 0.31, 1028 cases). Falling markets also show the volume-weighted reversal (t 3.52 at the 03:00 close).
- **F7:** The falling-market night reversal holds in calm and agitated markets alike (t 2.35 and 2.30) and grows with size: the largest fifth of moves reverse by 59 bps, the smallest fifth by -31 bps. It is positive in 3 of the 4 explored years (t 1.54, 1.93, 1.21) and negative in 2020 (t -0.18).
- **F8:** Among the angles looked at, nothing else stood out. The book's mean daily return by weekday ranges from -5.9 to +6.3 bps on about 1,080 days each, within noise. The size deciles of the choppy move are not monotonic (the smallest decile is -70 bps, the largest +30 bps). The night move by coin is never beyond t 1.5.

## Ideas
- `133-03.g1.g4.g2.g1_heavy-night-move-day-reversal` (from F1, F2, F3, F4, F5): In a choppy market, a coin's move over the four hours ending one to three hours after the UTC day turn is followed by an opposite move over the next 24 hours, larger the larger that move is compared with the coin's usual four-hour move multiplied by the volume traded in those four hours compared with the coin's usual four-hour volume.
- `133-03.g1.g4.g2.g2_falling-market-night-rally-fade` (from F6, F7, F5): In a falling market, a coin's rise over the four hours ending one to three hours after the UTC day turn is followed by a fall over the next 24 hours, larger the larger that rise is compared with the coin's usual four-hour move.

Explorations: `exploration/` (each round's function and its result). Ideas: `ideas/`.
