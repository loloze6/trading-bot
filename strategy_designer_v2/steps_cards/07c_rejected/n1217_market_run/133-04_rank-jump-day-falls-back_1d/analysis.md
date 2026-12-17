---
line: 7.c no effect
backtest: 133-04_rank-jump-day-falls-back_1d
idea tested: 133-04_rank-jump-day-falls-back
step 5: no effect
step 6: not profitable enough
mode: one call
explorations: 2
cost: 0.5251 USD
---
## Findings
- **F1:** The tested short after a jump up in place did not show: per case the unusual move in the short direction was +0.09 % over 3 days (t 0.51 over 2944 days, 7515 cases), and the larger-forecast half did worse than the smaller half by -0.27 %; in the explore windows, coins in the top fifth of the day's place rose more than their drift (+0.53 %, t 0.70, 592 cases), so a high place was not followed by a fall.
- **F2:** There was no grading on the tested side: among coins above the middle, the three thirds by place moved -0.16 %, +0.67 % and +0.46 % over 3 days (t -0.29, 0.99, 0.50), against the short. At 5 and 10 days, coins in the top fifth were +0.25 % and -2.10 % (t 0.17 and -0.89), so no other horizon rescues the reversal.
- **F3:** What the market did instead sits on the other side, and it is a continuation: coins whose place fell most in one day (bottom fifth of the day's change in place) moved -1.04 % below their drift over the next 3 days (t -2.04, 598 cases, 423 days). This is about three times the 0.34 % cost of a trade. The other four fifths were +0.21 %, +0.01 %, +0.23 % and +0.46 %, so the effect is concentrated in the largest drops.
- **F4:** The continuation after a large drop in place is short-lived: it is -0.32 % at 1 day (t -1.66), -1.04 % at 3 days (t -2.04), -0.41 % at 5 days (t -0.43), and +2.20 % at 10 days (t 0.99).
- **F5:** The continuation after a large drop in place is spread across conditions, with a few coins carrying it.
- **F6:** Across all cases the grading is weak: the rank correlation between the one-day change in place and the next 3 days' unusual move is 0.027 (p 0.14) at 3 days and 0.001 (p 0.96) at 5 days. The effect lives in the large drops, not along the whole scale.

## Ideas
- `133-04.c1_rank-drop-keeps-falling` (from F3, F4, F5, F6): When a coin's place among the market's 25 large coins falls in one day, the coin keeps falling against its usual drift over the next three days, and the more places it lost that day, the larger the further fall.

Explorations: `exploration/` (each round's function and its result). Ideas: `ideas/`.
