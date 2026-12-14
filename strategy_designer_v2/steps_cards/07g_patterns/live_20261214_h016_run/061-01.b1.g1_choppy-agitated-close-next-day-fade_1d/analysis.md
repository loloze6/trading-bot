---
line: 7.g patterns
backtest: 061-01.b1.g1_choppy-agitated-close-next-day-fade_1d
idea tested: 061-01.b1.g1_choppy-agitated-close-next-day-fade
step 5: confirmed
step 6: not profitable enough
mode: one call
explorations: 2
cost: 0.4658 USD
---
## Findings
- **F1:** In choppy agitated bars, the tested close-in-range effect is no stronger than in choppy calm bars, which is the brief's second way to be wrong: next-day excess return after a close in the top fifth of the day's range is -0.74 % (t -1.71, 147 cases) in choppy agitated and -0.70 % (t -1.58, 180 cases) in choppy calm.
- **F2:** The forecast is not graded across the upper half of the range: in choppy agitated, next-day excess returns by close position run +1.52 % (t 2.67, 90 cases) at the lowest bin, then -0.06 %, +0.78 %, +0.85 % (t 1.14) in the fourth bin and -0.74 % at the top, so only the very top bin falls.
- **F3:** The fade after a high close lives only on up days with a large daily rise. High closes on the top third of daily returns are followed by -1.20 % next day (t -2.30, 91 cases), but high closes on down days rebound +1.98 % (t 2.46, 39 cases). The book lost on both kinds of day: -29 bps per coin-day on down days (56) and -5 bps on up days (258).
- **F4:** The position of the close in its 20-day high-low range gives the strongest short-side gradient in choppy agitated, a 2-day slope of -5.45 % per unit (t -2.12, 133 cases on 108 days). It is weaker over 1 day (t -1.67) and 3 days (t -0.85), and absent in choppy calm (t 0.13).
- **F5:** Sizing the daily move by its 20-day swing adds nothing: up-day quartiles of the scaled one-day rise give -0.77 %, +0.51 %, +0.17 %, -0.71 % next day, all |t| < 1.3, and the slope t is -0.88.
- **F6:** The edge does not hold across years. High-close cases in choppy agitated are positive in 2017 (+1.41 %, 31 cases) and 2018 (+0.43 %), and negative only in 2019 to 2021 (-1.19 %, -0.08 %, -0.23 %, all |t| < 1.2). Coins are mixed too: BTC +0.01 %, ETH -0.14 %, LTC +0.14 %, ZEC +0.06 %.
- **F7:** The few patterns with |t| above 2 do not stand out against roughly 60 slopes and 150 bins examined:

## Ideas
- No ideas: Across the close position in the day's range, the size of the daily move, the 20-day range position, the distance from the 20-day mean, volume, range width, weekday, year and coin, no short-side pattern in choppy agitated markets stood out from what chance gives over that many angles (best |t| about 2.1 to 2.3, unstable across years and coins), so none supports a new idea.

Explorations: `exploration/` (each round's function and its result). Ideas: `ideas/`.
