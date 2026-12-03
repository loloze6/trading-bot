---
line: 7.c no effect
backtest: 098-01_choppy-calm-close-location-fade_1d
idea tested: 098-01_choppy-calm-close-location-fade
step 5: no effect
step 6: not profitable enough
mode: one call
explorations: 3
cost: 0.5668 USD
---
## Findings
- **F1:** Over every window the plan's size-weighted short excess next-day gain is +0.005 % (t 0.03, 837 cases per third), and the unusual move is -0.07 % per case (t -0.34, 649 days, strength -0.013), against a trade cost of 0.34 %. In the explore half alone (w1–w18, only BTC, LTC, XMR, ADA) the same measure is +0.62 % (t 2.24, 349 days, 486 cases). So the next-day fade seen there reverses on the windows and coins it does not show, and at its size it could not pay for a trade anyway.
- **F2:** In choppy calm on the explore half, the next-day fade is a top-of-range effect, not a steady grade. By close-location quintile the short's excess gain is +0.53 %, -0.17 %, +0.42 %, +0.16 % and +1.41 % (top quintile t 2.15, 97 cases). The grading with close location centred is only +0.07 % (t 0.98).
- **F3:** The fade is larger and better graded over the next two days than over the next day. Over 2 days the top quintile's short excess gain is +3.05 % (t 2.81, 49 cases, 40 days, strength 0.43, total short move +2.54 %), about 9 times the 0.34 % trade cost. The centred grading is +0.25 % (t 1.89, 176 days). The Spearman of close location with the excess move is -0.175 (p 0.006, 244 cases) over 2 days, against -0.111 over 1 day. The effect is gone by 3 days (centred -0.04 %, t -0.19) and 5 days (Spearman +0.03).
- **F4:** The two-day grading lives only on days that closed above the previous close. There it is +0.21 % (t 2.30, 128 cases, 98 days); on down days it is -0.03 % (t -0.33, 113 cases). The day's own open-to-close return does not grade the next day (quintiles from -0.02 % to -0.63 %, none with |t| above 1.6).
- **F5:** Part of the explore-half "fade" is the coins' drift, not timing. The plain short's excess next-day gain is +0.47 % (t 2.05), but its total next-day gain is only +0.19 % (t 0.83). Over 2 days the plain short's excess is +0.90 % (t 1.93) and its total +0.36 % (t 0.78).
- **F6:** The two-day top-minus-bottom tercile gap is widest in choppy calm, at +1.86 points (top +2.24 %, bottom +0.38 %). It is +0.89 in falling calm and +0.98 in rising calm, and reversed in rising agitated (-1.19). By coin, the top tercile's two-day short excess is positive on all four coins (BTC +2.40 %, LTC +2.25 %, XMR +1.47 %, ADA +6.24 % on 3 cases). By year it is positive in 4 of 6 years (2016, 2018, 2020, 2021) and negative in 2017 (3 cases) and 2019.

## Ideas
- `098-01.c1_up-day-high-close-two-day-fade` (from F3, F4, F6): In a choppy calm market, after a day that closes above the previous day's close, the higher the coin closes within that day's range (from the low to the high), the larger its fall over the next two days.
- `098-01.c2_close-location-fade-two-days` (from F2, F3, F6): In a choppy calm market, the higher a coin closes within its day's range (from the low to the high), the larger its fall over the next two days, with a close at the day's high followed by the largest fall.

Explorations: `exploration/` (each round's function and its result). Ideas: `ideas/`.
