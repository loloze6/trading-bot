---
line: 7.g patterns
backtest: 133-03.b1_thin-hour-falls-rebound_1h
idea tested: 133-03.b1_thin-hour-falls-rebound
step 5: confirmed
step 6: not profitable enough
mode: one call
explorations: 2
cost: 0.4221 USD
---
## Findings
- **F1:** Over the next day, a coin's past 24-hour fall is followed by a rebound that grows with the fall's depth, and a rise is not followed by any move: on the 24-hour grid, the slope of the excess next-24h return on the fall z is -95 bps per usual move (t -7.98, n 8176) against +3 bps for rises (t 0.35); falls of at least 3 usual moves gain +459 bps (t 4.99, 148 cases), and falls of 1.5 to 2 gain +140 bps (t 4.01, 348).
- **F2:** That rebound is a move of several percent per case, against a trade cost of 0.31 %, while the tested 4-hour idea moves only +0.07 % per case; the tested book lost -0.66 bps a day against the coins' +42.6 bps, over 74,085 trades whose mean of +0.08 % before fees turned into -0.02 % after.
- **F3:** The day-scale rebound after a deep fall (z24 < -1.5) lives in agitated markets and is absent in calm ones: +433 bps in agitated (t 4.84, 152 cases), +0.2 bps in calm (t 0.01, 272), +204 bps where the agitation is unknown (t 4.65, 370); it appears in every trend (rising +210 bps t 3.92, choppy +161 t 2.54, falling +98 t 2.46).
- **F4:** Among deep 24-hour falls, the rebound rises with the volume traded during the fall: from the lowest to the highest tercile of 24-hour volume against its usual level, +96 bps (t 2.10), +173 bps (t 3.71) and +266 bps (t 4.26), about 265 cases each; this is the opposite of the brief's thin-book reasoning.
- **F5:** The rebound is not steady across years: +447 bps in 2017 (t 3.96), +161 in 2018 (t 2.25) and +355 in 2021 (t 5.93), but -4 bps in 2019 and +7 bps in 2020; it is positive on all 10 coins (+111 to +492 bps).
- **F6:** Four-hour falls of more than 2 usual moves rebound most when they end in the busy UTC afternoon, not in the quiet hours: +127 bps over the next 4 hours after falls ending 12-16 UTC (t 4.41, 489 cases) and +81 bps after 16-20 UTC (t 5.13, 564), against +0.6 bps after 04-08 UTC (t 0.03, 437) and +16 bps after 20-24 UTC (t 0.74, 410); 4-hour rises ending 12-24 UTC show no reversal (-10 bps t -0.64, +7 bps t 0.42).
- **F7:** Over 4 hours, only the deepest falls rebound: the lowest decile of the past 4-hour return gains +38.8 bps in excess (t 6.75, 5004 cases), and every other decile lies between -11 and +5 bps.

## Ideas
- `133-03.b1.g3_busy-hour-deep-fall-rebound` (from F6, F7, F2): A coin's fall over the past four hours that ends in its habitually busiest hours of the day is followed by a rise over the next four hours, and the rise is larger the deeper the fall and the busier those hours habitually are compared with the whole day.

## Discoveries (off the brief's theme: each becomes a brief, `discoveries/`)
- `133-03.b1.g1_agitated-deep-day-fall-rebound` (from F1, F2, F3, F5): In an agitated market, a coin's fall over the past day, counted in its usual one-day moves, is followed by a rise over the next day, and the rise is larger the deeper the fall.
- `133-03.b1.g2_heavy-volume-fall-rebound` (from F1, F4, F5): A coin's fall over the past day is followed by a rise over the next day that is larger the heavier its volume during that day, compared with its usual daily volume, for a fall of a given size.

Explorations: `exploration/` (each round's function and its result). Ideas: `ideas/`.
