---
line: 7.c no effect
backtest: 122-02_floor-break-small-swings_1d
idea tested: 122-02_floor-break-small-swings
step 5: no effect
step 6: not profitable enough
mode: one call
explorations: 2
cost: 0.3838 USD
---
## Findings
- **F1:** The tested 5-day horizon misses the effect. With the 20-day low, break cases returned +0.69 % over 5 days against +2.20 % on other rising calm grid bars (Welch t -0.44, 10 cases). The gap only opens later: -2.3 % against +4.6 % over 10 days (t -1.51, 8 cases), and -12.4 % against +9.5 % over 20 days (t -2.08, 7 cases, 71 % of breaks down).
- **F2:** A shorter floor gives more cases and the same picture. With the 10-day low, breaks returned -3.5 % (median -11.3 %) over 20 days against +11.2 % on other rising calm bars (Welch t -2.00, 21 cases), and 52 % of them were down. Their deepest close within the 20 days averaged -15.8 %.
- **F3:** In the first days after a break the market bounces rather than slides. Over 1 day, 20-day-low breaks returned +1.9 % against +0.25 % (t +1.15, 80 % up). Over 2 days they returned +3.2 % against +0.45 % (t +1.33, 86 % up). The 10-day low shows the same (+2.3 % against +0.5 % over 2 days, t +1.49). This short-side short-horizon bet therefore loses first.
- **F4:** Despite the bounce, the broken floor is rarely regained. Only 7 % to 14 % of 20-day-low breaks closed back above the broken low at the end of horizons from 1 to 20 days, so the brief's "recovers above the lows as often as it falls" refutation is not met.
- **F5:** The tested grading points the wrong way, so the brief's sizing reason is not supported. Here "quiet" is the 120-day mean daily range over the 20-day mean, which is higher when the 20 days before the break were quieter. Across breaks, its rank correlation with the forward return is positive: +0.72 for 10-day-low breaks over 20 days (21 cases), +0.83 and +1.00 for 20-day-low breaks over 10 and 20 days. Quieter pre-break swings came with smaller falls, and busier ones with larger falls.
- **F6:** The 20-day slide is spread across coins and years, not one episode, though the evidence is thin. Mean excess returns over 20 days for 10-day-low breaks were negative on all five coins with breaks: ADA -20.6 %, BTC -15.6 %, ETH -11.4 %, XMR -22.1 %, XRP -6.6 %. They were negative in 2019 (-6.8 %), 2020 (-31.5 %) and 2021 (-13.6 %), and positive only in 2016 (+12.0 %, 2 cases). How deep the close sits under the low does not grade the move (rank correlation about -0.09 to +0.07).

## Ideas
- `122-02.c1_floor-break-slides-slowly` (from F1, F2, F3, F5, F6): In a rising, calm market, when a coin's daily close falls below its lowest low of the previous 10 days, the coin falls over the next 20 days. The fall is larger the larger its daily swings were over the 20 days before the break, compared with its own swings over the past 120 days.
- `122-02.c2_20-day-floor-20-day-slide` (from F1, F4, F5): In a rising, calm market, when a coin's daily close falls below its lowest low of the previous 20 days, the coin falls over the next 20 days. The fall is larger the larger its daily swings were over the 20 days before the break.

Explorations: `exploration/` (each round's function and its result). Ideas: `ideas/`.
