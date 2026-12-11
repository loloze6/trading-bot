---
line: 7.c no effect
backtest: 122-02.e1_rising-market-swing-scaled-continuation_1d
idea tested: 122-02.e1_rising-market-swing-scaled-continuation
step 5: no effect
step 6: profitable enough
mode: one call
explorations: 2
cost: 0.4384 USD
---
## Findings
- **F1:** Inside the rising regime, among 5-day rises measured against the 20-day swing, the plan's 5-day horizon shows no slope: the day-clustered t is -0.72 over 405 grid cases on 161 days. The +3.5 % mean excess is carried by DOGE, whose cases average +35.5 %; without DOGE the excess is +1.9 % and the slope t is 0.09. The correlation is negative in every year from 2016 to 2021 (-0.48 to -0.01).
- **F2:** The same swing-scaled rise does predict over 10 days. The clustered slope t is 2.02 (175 cases, 74 days, Spearman 0.17). The top fifth of the rise averages +13.2 % excess over 10 days, against -2.3 % to +5.6 % for the other fifths. The slope holds in calm (t 2.43, 28 days) and agitated (t 2.80, 29 days) markets and in both halves of the windows (w1–w12 t 1.10, w13–w18 t 1.70). It holds without DOGE (t 1.72).
- **F3:** At the plan's 5-day horizon the effect shows only while the coin is calm: the slope t is 2.16 (99 cases, 64 days, Spearman 0.23) in calm against -1.05 in agitated (164 cases, 77 days).
- **F4:** The brief's volume mechanism is not in the data. Among rises in a rising market, the slope of forward excess on the 5-day volume ratio has a clustered t between -1.29 and +1.07 at every horizon from 1 to 10 days. A joint fit of the 5-day excess on rise and volume gives volume a t of -0.20. Within the rises, the heaviest-volume fifth earns +0.1 % over 5 days and the middle fifths +3.6 % to +6.4 %. The rises whose 5-day volume came mostly on up days (top quarter, 87 % up-volume) earn +0.5 %, against +2.5 % to +4.5 % for the other quarters.
- **F5:** Over shorter horizons the swing-scaled rise carries only weakly. Over 1 day the top fifth earns +0.93 % against -0.1 % to +0.5 % for the others, with a clustered t of 1.30 (2112 cases). Over 3 days the clustered t is 0.97.

## Ideas
- `122-02.e1.c1_swing-scaled-rise-ten-days` (from F2, F1, F5): In a rising market, the larger a coin's 5-day rise measured against its own usual daily swing, the larger its rise over the next 10 days.
- `122-02.e1.c2_calm-rising-swing-continuation` (from F3, F1): In a rising, calm market, the larger a coin's 5-day rise measured against its own usual daily swing, the larger its rise over the next 5 days.

Explorations: `exploration/` (each round's function and its result). Ideas: `ideas/`.
