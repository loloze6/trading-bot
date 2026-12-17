---
line: 7.g patterns
backtest: 134-01.g1.g1_calm-downtrend-failed-rebound-slide_1d
idea tested: 134-01.g1.g1_calm-downtrend-failed-rebound-slide
step 5: no effect
step 6: not profitable enough
mode: one call
explorations: 2
cost: 0.4438 USD
---
## Findings
- **F1:** On the explore half, in falling calm, after a one-day fall of at least 2 usual daily moves, the 10-day excess return is graded by the slide two days later. The OLS slope of the excess return on the slide is +0.067 (t 3.41, 26 spaced cases on 19 days). By slide bin the excess is -14.3 % below -1 (3 cases), -12.5 % between -1 and 0 (10, t -2.79), -1.6 % between 0 and 1 (8) and +3.4 % above 1 (5). This is the tested idea's own gradient, yet step 5 read t 0.39 on 140 cases over all windows. The likely cause is that its case grid and count differ from this one, so the effect may be confined to the explore half.
- **F2:** Widened to every calm market (any trend), the same sharp-fall situation keeps the gradient on more cases: slope +0.044 (t 2.87, 45 cases on 30 days), mean excess -4.4 % (t -2.55).
- **F3:** Across all regimes, sharp falls followed by a further slide (slide -1 to 0: -7.1 %, t -2.36, 23 cases; below -1: -7.9 %, t -2.48, 8 cases) fall, while those followed by a bounce above 1 rise +6.2 % (t 1.53, 18 cases). In rising agitated, sharp falls are followed by +13.9 % (t 2.33, 12 cases), the opposite side, as the brief's reasoning about agitated markets says.
- **F4:** The brief's control fails only partly: in falling calm, a two-day slide of at least one usual move with no sharp fall before it is followed by -2.8 % excess (t -1.61, 53 cases). That is less than half the -6.3 % after a sharp fall (t -2.74, 26 cases).
- **F5:** The book's gain is concentrated, not eaten by cost. The total move per case is 12.7 times the 0.31 % cost of a trade. But the 28 trades have a median of +0.36 % against a mean of +4.05 % and a best trade of +46.7 %. Of the summed daily book returns, +0.55 falls in 2018 and +0.12 in 2019, with 0 in every other year. LTC (+0.30) and XMR (+0.31) carry almost all of it. This concentration is why Calmar (0.17) failed.
- **F6:** Other angles showed no pattern that stands out against the number of angles I looked at.

## Ideas
- `134-01.g1.g1.g1_calm-sharp-fall-slide-continues` (from F2, F1, F3): In a calm market, after a one-day fall that is sharp against the coin's usual daily move, the further the coin's close two days later sits below the fall day's close (in usual daily moves), the larger its fall over the next ten days.

Explorations: `exploration/` (each round's function and its result). Ideas: `ideas/`.
