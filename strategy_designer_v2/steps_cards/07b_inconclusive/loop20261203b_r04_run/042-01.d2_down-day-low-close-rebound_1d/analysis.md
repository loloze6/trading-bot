---
line: 7.b inconclusive
backtest: 042-01.d2_down-day-low-close-rebound_1d
idea tested: 042-01.d2_down-day-low-close-rebound
step 5: inconclusive
step 6: not profitable enough
mode: one call
explorations: 2
cost: 0.3736 USD
---
## Findings
- **F1:** On down days in the falling agitated regime (explore half, 161 cases), the next-day excess return is graded by the size of the day's fall (slope t 2.80) but not by where the close sits in the range (slope on 1 − location t 0.81). Fitted together, fall keeps t 2.77 and low close turns negative at t −0.73, so the close-location half of the forecast adds only noise to the tested product.
- **F2:** Sorted by fall size, the next-day excess rises from +0.07 % (t 0.09) in the smallest quintile to +2.15 % (t 2.79) and +2.48 % (t 3.49) in the two largest. The top fall tercile holds on 31 separate days, with a day-clustered t of 2.66. These moves are several times the 0.33 % cost of a trade, while the tested idea's all-case total move is +0.18 % (0.5× cost).
- **F3:** By close location, the lowest quintile of closes gives only +0.27 % (t 0.32) against +1.46 % and +1.55 % for the second and third. The brief's "close at the very bottom gives the strongest rebound" is not seen. Instead, the fall slope lives on closes in the lower half of the range (124 cases, t 2.89) and not in the upper half (37 cases, t 0.36).
- **F4:** The tested forecast is on the predicted side but weak overall. Its slope t is 1.30 on all windows (step 5), against 3.00 on the explore half; that gap means the effect is weaker in the hidden windows. The size is +0.08 % unusual move per case (t 0.31, 378 days, strength 0.013).
- **F5:** The effect is uneven across periods and coins:
- **F6:** The fall-size gradient also exists outside the regime: 1,890 non-regime down days have a slope of t 4.27, about a third of the in-regime slope (0.0092 vs 0.026 per usual move). So the regime sharpens the effect rather than holding it alone, against the brief's claim that the effect lives only there.

## Ideas
- `042-01.d2.b1_graded-fall-low-close-rebound` (from F1, F2, F3, F5): In a falling, agitated market, on a day the coin closes lower than the day before with its close in the lower part of that day's high-low range, the larger that day's fall, counted in the coin's usual daily moves, the larger its rise over the next day.
- `042-01.d2.b2_low-close-rebound-more-coins` (from F4, F5): In a falling, agitated market, on a day the coin closes lower than the day before, the lower its close sits within that day's high-low range and the larger that day's fall, the larger its rise over the next day.

Explorations: `exploration/` (each round's function and its result). Ideas: `ideas/`.
