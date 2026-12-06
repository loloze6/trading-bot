---
line: 7.g patterns
backtest: 099-01_close-location-two-day-fade_1d
idea tested: 099-01_close-location-two-day-fade
step 5: inconclusive
step 6: not profitable enough
mode: one call
explorations: 2
cost: 0.4440 USD
---
## Findings
- **F1:** In rising calm bars of the explore half, where the close sits in the day's range is graded against the next 2 days: the excess-return quintiles from the low to the high close are +1.32, +1.19, +0.41, -0.76 and -1.09 %. The top-minus-bottom Welch t is -2.61, the Spearman rho is -0.166 (p 0.0003), on 458 grid cases. The full test was weaker (thirds t -1.20; size +0.02 %, t 0.08), so the check half does not carry it as strongly.
- **F2:** The effect is short-lived, as the brief says. At 5 days the close-location quintiles have no order (t +1.01, rho 0.007, 181 cases), and at 10 days none either (t -0.88, 90 cases).
- **F3:** The book loses because it holds a short nearly every regime day against the uptrend. On the 932 position bars the mean allocation is -0.67, the coin's next-day return is +37.7 bps and the book's gain is -23.4 bps. The gain is negative in every close-location quintile (-11.4 to -42.6 bps), and the 2-day drift is +0.46 to +0.65 % on BTC, ETH, XMR and ZEC.
- **F4:** The fade is largest when a high close follows a weak five days. With the 5-day return below the median, a close in the upper half of the range is followed by -0.895 % excess over 2 days (86 cases). With a strong five days it is followed by -0.238 % (133 cases). A low close after a strong five days is followed by +1.648 % (86 cases).
- **F5:** A long upper wick is followed by strength, not weakness: the upper-wick quintiles run from -0.08 % to +2.15 % excess over 2 days (Welch t +2.48, 458 cases). So what fades is a day that closes at its top, not a day that tested higher and was rejected.
- **F6:** Over 5 days a large one-day rise is followed by more rise: one-day-return quintiles run from -2.82 % to +3.37 % excess (Welch t +2.29, 174 cases). The coin continues once the 2-day giveback has passed, which works against holding a short longer.
- **F7:** The book's largest losses are not set apart by close location. The worst 5 % of position bars have a mean close location of 0.767, the best 5 % have 0.766, and all bars 0.581. The worst bars carry a next-day rise of +9.29 %.
- **F8:** Of the other angles, the Sunday 2-day excess of -1.66 % (t -2.30, 64 cases) does not stand out among 7 weekdays. Distance from the 20-day high or mean, relative range, relative volume and up-streak length showed no 2-day effect (|t| ≤ 1.51).

## Ideas
- `099-01.g1_weak-week-high-close-fade` (from F1, F2, F3, F4, F5): In a rising, calm market, a day that closes near its high after the coin has fallen over the previous five days is followed by a fall over the next two days. The nearer the close sits to the day's high, and the deeper the five-day fall before it, the larger that two-day fall.

Explorations: `exploration/` (each round's function and its result). Ideas: `ideas/`.
