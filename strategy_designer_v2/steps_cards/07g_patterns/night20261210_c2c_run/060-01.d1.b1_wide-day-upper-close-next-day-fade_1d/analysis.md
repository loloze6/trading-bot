---
line: 7.g patterns
backtest: 060-01.d1.b1_wide-day-upper-close-next-day-fade_1d
idea tested: 060-01.d1.b1_wide-day-upper-close-next-day-fade
step 5: no effect
step 6: not profitable enough
mode: one call
explorations: 2
cost: 0.4177 USD
---
## Findings
- **F1:** Across all falling-agitated coin-days (364 bars on 181 days, 4 coins), the next day rose rather than fell: the mean excess over the coin's drift was +0.42 % (t 1.39 with each day's cases summed, 180 days). At 5 days it was +2.15 % (t 1.23, 72 non-overlapping cases), so the short side starts against the market's own drift in this regime.
- **F2:** The close's place in the day's range does not grade the next day the way the brief says. From the lowest to the highest close-location quintile (mean location 0.16 to 0.92), the next-day excess was +0.51 %, +0.91 %, −0.10 %, +0.28 % and +0.53 % (t from −0.22 to 1.41, about 73 cases each). No quintile shows a fall, which matches step 5's size of −0.02 % per case (t −0.03, 127 days).
- **F3:** No falling-agitated slice showed a next-day or multi-day fall with a t below −1. The slices read were the range width, the 1-, 3-, 5-, 10- and 20-day returns scaled by swing, the distance to the 20-day high and low, the body, the volume ratio, the up-day streak, the short-term volatility change, the weekday and the age of the regime, in quintiles or terciles at 1, 3, 5 and 10 days. The most negative cell was the 3-day return of the 4th range quintile, at −1.89 % (t −1.35, 22 cases).
- **F4:** The only cells near or above t 2 were all on the rising side. Examples: late in a falling-agitated period (regime age about 39 days), the next day gave +1.07 % (t 2.53, 121 cases) and 5 days gave +5.18 % (t 2.28, 24 cases); Tuesdays gave +1.45 % (t 2.51, 52 cases). After more than 100 cells read, these do not stand out from chance, they oppose the short side of this research, and the long rebound in falling agitated markets is already held by 5 strategies on the regime map.
- **F5:** Other regimes do not show the short-side effect either. Next-day excess was −0.25 % in falling calm (1,134 bars), +0.04 % in rising calm (849) and +0.03 % in rising agitated (1,706). This is against +0.42 % in falling agitated, so no regime shows closes followed by consistent falls that could be narrowed into falling agitated.

## Ideas
- No ideas: In falling agitated markets the next days rose on average (F1). Neither close location nor any of the other features read gives a short-side fall distinguishable from chance (F2, F3, F5), and the few cells near t 2 point long and fall within what many looks would produce (F4).

Explorations: `exploration/` (each round's function and its result). Ideas: `ideas/`.
