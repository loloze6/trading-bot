---
line: 7.g patterns
backtest: 134-01.g1.g1.g1.b1.b2_falling-calm-slide-twenty-days_1d
idea tested: 134-01.g1.g1.g1.b1.b2_falling-calm-slide-twenty-days
step 5: confirmed
step 6: not profitable enough
mode: one call
explorations: 2
cost: 0.6123 USD
---
## Findings
- **F1:** In falling calm, a sharp one-day fall (at most -2 usual daily moves) followed by a further two-day slide was followed by a short-side excess move of +11.6 % over 10 days (t 3.72, 15 cases) and +22.2 % over 20 days (t 3.89, 12 cases), while the same fall followed by a rebound gave -0.3 % (t -0.16, 13 cases) and -0.7 % (t -0.21, 10 cases).
- **F2:** The slide case's decline appears early: the long-side excess is -9.6 % after 5 days (day-clustered t -3.61, 16 cases on 12 days), -11.6 % after 10 days (t -3.07, 15 cases on 11 days) and -19.7 % after 20 days (t -3.00, 13 cases on 9 days); from 2020, the 5-day and 10-day moves still point down (-4.4 % and -0.5 %), but the 20-day move turns to +10.7 %.
- **F3:** A sharp fall in falling calm without regard to what follows is followed by a smaller move than the slide case: -3.8 % over 5 days (t -1.64, 32 cases) and -8.8 % over 20 days (t -2.09, 24 cases), against -9.6 % and -19.7 % for the slide case.
- **F4:** The book's profit rests on three coins only (LTC: 124 active days, summed daily return +0.40; XMR: 134 days, +0.28; XRP: 35 days, +0.09). Its best 5 % of active days come on coin days of -10.3 % and its worst 5 % on coin days of +8.3 %, so its losses are sharp rebounds against the short.
- **F5:** Other angles stand out less once the number of angles is counted. Any large day in falling calm (|z| ≥ 2) is followed by -9.6 % over 20 days (t -2.30, 35 cases), but -12.0 % of that falls up to 2019 and +0.1 % from 2020, and this repeats the calm-downtrend relief-fade family already held. The next-day return after Fridays is +0.84 % (t 4.36, 808 coin-days, not clustered by day), which echoes the late-week gain already held. A wide-range day in falling calm is followed by -8.3 % over 20 days (t -2.29, 36 cases).

## Ideas
- `134-01.g1.g1.g1.b1.b2.g1_falling-calm-slide-ten-days` (from F1, F2, F3, F4): In a falling calm market, after a one-day fall that is sharp against the coin's usual daily move, the further the coin's close two days later sits below the fall day's close (in usual daily moves), the larger its fall over the next ten days.

Explorations: `exploration/` (each round's function and its result). Ideas: `ideas/`.
