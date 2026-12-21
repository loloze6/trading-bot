---
line: 7.c no effect
backtest: 134-01.g1.g1_calm-downtrend-failed-rebound-slide_1d
idea tested: 134-01.g1.g1_calm-downtrend-failed-rebound-slide
step 5: no effect
step 6: not profitable enough
mode: one call
explorations: 2
cost: 0.4618 USD
---
## Findings
- **F1:** In the explore half, the tested situation does carry the graded effect when the slide is read raw: the 2-day return from the fall day's close in 20-day usual daily moves gives a slope of +4.82 % of 10-day excess return per usual move (t 3.30, 27 cases on 20 days; +5.25 %, t 3.42 with the slide clipped at ±3; at 20 days +5.98 %, t 2.29, 24 cases), the idea's direction.
- **F2:** The plan graded on a different value: the slide standardised against its own past 60 values, which is the recorded `last_history_value`. That z-score of a rarely active component no longer measures distance below the fall day's close, and on it step 5's slope read t +0.39 on 140 cases. The recorded value could not be read here (its column parsed to no number), so the link stays an inference.
- **F3:** The grading is monotone across slide groups after a sharp fall in falling calm. The 10-day excess return is +0.29 % after a bounce (t 0.16, 13 cases), −8.43 % for a slide of 0 to −1 usual moves (t −1.95, 9 cases) and −17.29 % for a slide below −1 (t −2.61, 5 cases). At 5 days the deepest group is already −9.97 % (t −3.36).
- **F4:** Without the sharp fall there is no grading. Over every falling calm bar, the slope of the 10-day excess return on the slide is +0.71 % (t 0.54, 102 cases) and −0.21 % at 20 days (t −0.10). Two-day slides with no sharp fall still sit lower (−3.23 % over 10 days, t −1.71, 49 cases), as does falling calm as a whole (−6.48 % over 20 days, t −2.53, 89 cases). That level is the regime's drift in these windows, not a graded effect.
- **F5:** Entering on the fall day itself shows nothing: after a fall of −2 to −3 usual moves the next 10 days return −0.49 % excess (t −0.13, 17 cases). The information arrives with the next two days' slide, not with the fall.
- **F6:** The effect is thin and concentrated in LTC (−8.58 % over 10 days, t −2.05, 9 cases) and XMR (−4.29 %, t −1.08, 12 cases). It sits mostly in 2018–2019 and windows w3, w8, w9 and w12, where falling calm lost 8 % to 20 % over 20 days; w14 went the other way (+18.7 %, t 2.74). The book's own short bets earned −12.05 % excess per case over 10 days (t −2.33, 14 cases).
- **F7:** Outside falling calm, a sharp fall followed by two days shows no 10-day effect: rising agitated +9.21 % (t 1.47), choppy calm −2.49 % (t −0.59), rising calm −0.60 % (t −0.18). This is consistent with the brief's calm, downtrend reading.

## Ideas
- `134-01.g1.g1.c1_raw-slide-after-sharp-fall` (from F1, F2, F3, F4, F5, F7): In a falling, calm market, after a one-day fall that is sharp against the coin's usual daily move over the past twenty days, the further the coin's close two days later sits below the fall day's close, counted in those same usual daily moves (from a strong rebound down to a further slide), the larger its fall over the next ten days.

Explorations: `exploration/` (each round's function and its result). Ideas: `ideas/`.
