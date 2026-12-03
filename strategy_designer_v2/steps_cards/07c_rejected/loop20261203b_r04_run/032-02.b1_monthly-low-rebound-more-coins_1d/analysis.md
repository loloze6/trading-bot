---
line: 7.c no effect
backtest: 032-02.b1_monthly-low-rebound-more-coins_1d
idea tested: 032-02.b1_monthly-low-rebound-more-coins
step 5: no effect
step 6: not profitable enough
mode: one call
explorations: 2
cost: 0.3707 USD
---
## Findings
- **F1:** In falling agitated markets the regime itself rose: on the non-overlapping grids, days that were not new 30-day closing lows returned +2.6 % over 3 days (111 cases), +3.7 % over 5 days (63) and +3.8 % over 10 days (29). The monthly-low cases at 3 days did no better: 2 grid cases averaged -3.6 %, and step 5 found -0.66 points against the others with Welch t -0.63 on 53 cases. The tested gap is therefore measured against a market that was already bouncing.
- **F2:** The rebound after a fresh 30-day closing low grows with the horizon. Grid cases in falling agitated markets returned +1.2 % over 1 day (n 15, t 0.80), +11.3 % over 5 days (n 6, t 2.19) and +35.5 % over 10 days (n 5), against +0.9 %, +3.7 % and +3.8 % for the other days of the regime. The 10-day Welch t is 8.39, but it rests on 5 cases.
- **F3:** All 14 case bars of the explore half fall in 2021 and form only 5 episodes, one per coin, and every coin's cases rose. Over 3 days they returned +1.6 % to +15.3 %; over 10 days they returned +14.6 % (ZEC) to +42.5 % (XRP). The longer-horizon rebound may be one market-wide event, not five independent ones.
- **F4:** The grading the idea claims does not show at 3 or 5 days. The Spearman correlation between the position in the 30-day range and the forward return was 0.080 at 3 days (n 113) and 0.065 at 5 days (n 69), and step 5's depth correlation among cases was 0.04. At 10 days it leans the idea's way: rho -0.202 (n 34, p 0.25, a lower position comes with a larger rise). Closes at or just under the prior low (n 5) rose +35 % to +49 %. Closes 5–15 % above it fell 7 % (n 10).
- **F5:** The deeper 30-day fall does not grade the regime's rise. Over 5 days, the quartiles of the 30-day return, from deepest to shallowest, returned +5.8 %, -1.3 %, +6.6 % and +6.2 % (about 17 cases each).

## Ideas
- `032-02.b1.c1_monthly-low-ten-day-rebound` (from F2, F3, F4): In a falling, agitated market, when a coin closes below the lowest close of its previous 30 days, it rebounds over the next 10 days, and the further the close sits below that prior 30-day low, the larger the rebound.
- `032-02.b1.c2_range-bottom-ten-day-rise` (from F4, F2): In a falling, agitated market, the closer a coin's close sits to the bottom of its 30-day closing range, the more it rises over the next 10 days.

Explorations: `exploration/` (each round's function and its result). Ideas: `ideas/`.
