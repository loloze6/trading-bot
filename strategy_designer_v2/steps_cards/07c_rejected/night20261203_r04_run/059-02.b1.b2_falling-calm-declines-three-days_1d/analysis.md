---
line: 7.c no effect
backtest: 059-02.b1.b2_falling-calm-declines-three-days_1d
idea tested: 059-02.b1.b2_falling-calm-declines-three-days
step 5: no effect
step 6: not profitable enough
mode: one call
explorations: 3
cost: 0.6068 USD
---
## Findings
- **F1:** Inside falling calm markets the depth-graded effect over 3 days is weak in the explore half. The Spearman correlation of depth with the next 3-day excess move is 0.09 (p 0.13, 262 cases); the forecast-weighted short score has a day-clustered t of 1.93 averaged over the three grid offsets (lowest 1.19). Step 5's t of 0.82 on every window says the windows not shown here weaken it further.
- **F2:** The fall that is there sits in the deepest declines. Over 3 days the deepest tercile of swing-scaled depth moved −1.97 % against the coin's drift (t −1.73, 87 cases on 52 days; total −1.12 %), the middle tercile −0.98 % (t −1.16), and the shallowest +0.03 % (total +0.90 %, t 1.30). In the shallow cases the market rose rather than fell.
- **F3:** The effect grows with the horizon and is clearest at 10 days. In the most-short tercile of the strategy's forecast (depth standardised against the coin's own past 60 days), the excess move was −3.73 % over 5 days (t −2.36, 52 cases, 33 days) and −7.53 % over 10 days (t −2.33, 26 cases, 16 days; total −4.72 %, about 15 times the 0.32 % cost of a trade). The 3-day reading was only −1.65 % (t −1.47).
- **F4:** Measured as the brief states it, the swing-scaled 14-day return also gives its largest fall at 10 days. The most-down tercile moved −5.14 % against drift (t −2.12, 26 cases on 16 days, strength −0.41), against −1.90 % over 3 days (t −1.69). Its grading is not monotonic: the middle tercile moved −0.26 % and the least-down −3.61 %.
- **F5:** The effect lives in a few windows and turns into a rebound in others. Over 10 days in falling calm, w8 (−6.5 %, t −1.97), w9 (−7.8 %, t −1.47) and w12 (−6.9 %, t −2.76) fell against drift. w13 (+6.3 %), w14 (+8.5 %), w18 (+7.9 %, t 2.38) and w10 (+9.9 %) rose. Over 3 days the deepest tercile moved −2.53 % in the early windows (t −1.66) and only −0.95 % in the late ones (t −0.60).
- **F6:** Across coins, the deepest 3-day tercile fell for BTC (−2.20 %, 27 cases), LTC (−2.06 %, 42 cases) and XMR (−1.88 %, 14 cases). Over 10 days the most-down 14-day tercile fell for BTC (−7.2 %, t −3.40, 7 cases), LTC (−6.1 %, 13 cases) and XMR (−5.2 %, 4 cases). XRP and ADA have too few cases (1 to 2) to read.
- **F7:** Falling calm is the only regime whose short side beat the coin's drift over 3 days at all. Its excess was −0.97 % (t −2.32, 262 cases), against +1.32 % in falling agitated (t 2.25) and +1.12 % in rising agitated (t 2.10). Much of the book's short gain is the regime's own weak drift, not the depth grading (the 3-day total move is only −0.11 %).

## Ideas
- `059-02.b1.b2.c1_falling-calm-depth-ten-days` (from F3, F2, F6, F1): In a falling, calm market, the further a coin's close sits below its highest close of the past 14 days, measured in units of its own 30-day daily swing and against how deep that gap has been over the past two months, the larger its fall over the next 10 days.
- `059-02.b1.b2.c2_two-week-decline-ten-days` (from F4, F6, F5): In a falling, calm market, the larger a coin's fall over the past 14 days, measured in units of its own 30-day daily swing, the larger its further fall over the next 10 days.

Explorations: `exploration/` (each round's function and its result). Ideas: `ideas/`.
