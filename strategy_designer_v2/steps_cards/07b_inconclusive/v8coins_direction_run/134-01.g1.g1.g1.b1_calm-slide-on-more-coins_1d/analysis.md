---
line: 7.b inconclusive
backtest: 134-01.g1.g1.g1.b1_calm-slide-on-more-coins_1d
idea tested: 134-01.g1.g1.g1.b1_calm-slide-on-more-coins
step 5: inconclusive
step 6: not profitable enough
mode: one call
explorations: 2
cost: 0.5375 USD
---
## Findings
- **F1:** The tested effect is real only in falling calm markets. There, calm-market sharp falls followed by a two-day slide gave a 10-day short excess of +10.9 % (t 3.31, 18 cases on 13 days). Falling calm falls followed by a bounce gave +0.03 % (t 0.02, 19 cases). Rising slides gave +1.8 % (t 0.39, 5 cases) and choppy slides +3.7 % (t 1.19, 4 cases).
- **F2:** Only in falling calm markets is the effect graded by the depth of the slide. The depth against the 10-day short excess gives Spearman rho 0.57 (p 0.0002, 37 cases), against −0.05 in rising and 0.34 (p 0.31) in choppy markets. In falling calm, the deeper half of slides gave +10.3 % (t 3.24, 19 cases) and the shallower half +0.02 % (t 0.02, 18 cases).
- **F3:** In falling calm markets the effect keeps growing past the plan's horizon. Over 20 days the slide cases gave a short excess of +18.2 % (t 3.43, 17 cases on 12 days), or 0.71 of the coin's usual 20-day move. Bounces there gave +2.6 % (t 0.80). Grading still held over 20 days (rho 0.40, p 0.023).
- **F4:** The test measured grading on a different quantity than the idea's depth, which is why its supporting slope came out negative (−0.0008).
- **F5:** The test's main measure is on the predicted side but just short of the bar: +2.57 % weighted short excess, t 1.99 on 80 case days. That mean mixes the falling calm cases with rising and choppy cases that show no effect: the 4 rising short cases gave −2.5 % and the 2 choppy cases +0.2 %. The test already used every coin and fold available, so more data is not an option.

## Ideas
- `134-01.g1.g1.g1.b1.b1_falling-calm-slide-continues` (from F1, F2, F4, F5): In a falling calm market, after a one-day fall that is sharp against the coin's usual daily move, the further the coin's close two days later sits below the fall day's close (in usual daily moves), the larger its fall over the next ten days.
- `134-01.g1.g1.g1.b1.b2_falling-calm-slide-twenty-days` (from F1, F2, F3, F4): In a falling calm market, after a one-day fall that is sharp against the coin's usual daily move, the further the coin's close two days later sits below the fall day's close (in usual daily moves), the larger its fall over the next twenty days.

Explorations: `exploration/` (each round's function and its result). Ideas: `ideas/`.
