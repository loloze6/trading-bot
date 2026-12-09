---
line: 7.b inconclusive
backtest: 115-01.g1_swing-scaled-choppy-depth-slide_1d
idea tested: 115-01.g1_swing-scaled-choppy-depth-slide
step 5: inconclusive
step 6: not profitable enough
mode: one call
explorations: 1
cost: 0.3832 USD
---
## Findings
- **F1:** In the choppy regime, the effect sits only at the deep end: the deepest fifth of depth has a 10-day excess return of -8.5 % (t -3.85, 37 grid cases) and the second fifth -5.3 % (t -3.29), while the three shallower fifths are near zero (-0.5 %, +0.3 %, +0.7 %, all |t| < 0.4); the rank correlation of depth with the 10-day excess return is 0.28.
- **F2:** The forecast's own scale shows the same split: the most negative fifth of choppy forecasts has a 10-day excess return of -9.7 % (t -5.09, 34 cases), but the other four fifths are mixed (-4.2 %, +1.0 %, -2.8 %, +0.1 %). The step-5 measure counts 604 cases, most of them shallow and weighted by |forecast|, which dilutes it to +1.75 % short gain, t 1.50.
- **F3:** The deep choppy cases fall in every year shown: -2.7 % in 2018 (8 cases), -8.2 % in 2019 (t -3.19, 7), -20.8 % in 2020 (t -9.5, 9) and -3.6 % in 2021 (13). The pooled strength rests heavily on 2020's 9 cases.
- **F4:** The deep choppy cases fall on most coins: ZEC -15.5 % (t -4.75, 5 cases), LTC -10.7 % (t -2.12, 6), XMR -10.7 % (4), BCH -9.2 % (3), ADA -14.3 % (3) and BTC -2.5 % (t -0.48, 8). With only 2 to 8 cases per coin, the coin count is what limits how sure the result can be.
- **F5:** The verdict's result is on the predicted side but short of the bar: a short gain of +1.75 % against drift, t 1.50 over 251 case-days, with the supporting check passed (deepest minus shallowest fifth -1.72 %). The unusual move per case is -1.10 % (t -1.30) and the total move is -2.60 %, 8.6 times the 0.30 % cost of a trade.
- **F6:** The same deepest fifth in a falling regime also falls (-4.0 %, t -1.56, 53 cases), as it does in a rising one (-4.1 %, t -1.97, 69 cases), each about half the choppy figure of -8.5 %. The brief's contrast with falling markets therefore shows only weakly.

## Ideas
- `115-01.g1.b1_choppy-depth-slide-more-coins` (from F5, F4, F3): In a choppy market, the further a coin's close sits below its highest close of the past 30 days, measured in units of the coin's own typical 30-day swing, the larger its fall over the next 10 days.

Explorations: `exploration/` (each round's function and its result). Ideas: `ideas/`.
