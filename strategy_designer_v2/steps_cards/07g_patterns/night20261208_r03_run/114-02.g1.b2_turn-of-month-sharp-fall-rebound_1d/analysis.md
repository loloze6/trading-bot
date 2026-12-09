---
line: 7.g patterns
backtest: 114-02.g1.b2_turn-of-month-sharp-fall-rebound_1d
idea tested: 114-02.g1.b2_turn-of-month-sharp-fall-rebound
step 5: no effect
step 6: not profitable enough
mode: one call
explorations: 2
cost: 0.4449 USD
---
## Findings
- **F1:** Across every regime, the next day's return above the coin's mean rises with the size of the day's fall scaled by its 20-day swing. Falls under -2.5 swings are followed by +3.05 % (73 cases on 42 days, day-clustered t 1.85) and falls of -2.5 to -2 swings by +1.50 % (79 cases, t 1.57). Falls of -0.5 to 0 swings are followed by -0.18 % (1141 cases, t -0.72). On all down days the slope is +0.91 % per unit of scaled fall (t 6.1, n 2385, not day-clustered). The tested idea fails because it confines this rebound to the turn of the month: only 15 falls of 1.5 swings or more land there (+1.07 %, t 0.97), against 281 elsewhere (+1.41 %, t 1.90).
- **F2:** Down days on heavy volume rebound and down days on light volume do not. A down day in the top fifth of volume, measured against the coin's own median volume over the past 20 days, is followed by +1.57 % above the coin's mean (491 cases on 297 days, day-clustered t 3.38). Down days in the lowest fifth are followed by -0.27 % (t -0.93), and the middle fifths by +0.11 %, +0.34 % and +0.02 %. Up days on heavy volume are followed by -0.21 % (t -0.70).
- **F3:** Among falls of 1.5 swings or more, heavier volume and a close near the low both strengthen the rebound. Above-median volume gives +1.94 % next day (148 cases, t 1.87) against +0.84 % below the median (t 1.13). A close in the bottom third of the day's range gives +1.53 % (241 cases on 131 days, t 2.37) against +0.79 % otherwise (t 0.46).
- **F4:** The rebound after sharp falls is largest in a rising market. Falls of 1.5 swings or more in a rising trend are followed by +1.75 % (139 cases on 82 days, t 1.97), against +1.30 % in a falling trend (t 1.49) and +0.85 % in a choppy one (t 0.62). In rising agitated bars, falls beyond 2 swings are followed by +3.87 % (24 cases, t 2.28). Per case, this is several times the 0.34 % cost of a trade.
- **F5:** The brief's turn-of-month lift is weak and its volume premise is contradicted.
- **F6:** Up days scaled at 1.5 swings or more in a choppy trend are followed by -1.42 % (83 cases, t -1.90). Given how many angles were read, this does not stand out from chance, and I write no idea from it.

## Ideas
- No ideas: every idea is a discovery

## Discoveries (off the brief's theme: each becomes a brief, `discoveries/`)
- `114-02.g1.b2.g1_heavy-volume-down-day-rebound` (from F2, F3): The heavier a coin's volume on a down day, measured against its own median daily volume over the past 20 days, the more its price rises over the next day.
- `114-02.g1.b2.g2_rising-agitated-sharp-fall-rebound` (from F1, F4): In a rising, agitated market, the larger a coin's one-day fall relative to its typical daily swing over the past 20 days, the more its price rises over the next day, on any day of the month.
- `114-02.g1.b2.g3_scaled-fall-low-close-rebound` (from F1, F3): The larger a coin's one-day fall relative to its typical daily swing over the past 20 days, and the nearer that day's close sits to its low, the more its price rises over the next day.

Explorations: `exploration/` (each round's function and its result). Ideas: `ideas/`.
