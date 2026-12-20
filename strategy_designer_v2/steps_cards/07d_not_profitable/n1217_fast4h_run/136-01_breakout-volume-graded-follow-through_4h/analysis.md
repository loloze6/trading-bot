---
line: 7.d confirmed, not profitable
backtest: 136-01_breakout-volume-graded-follow-through_4h
idea tested: 136-01_breakout-volume-graded-follow-through
step 5: confirmed
step 6: not profitable enough
mode: one call
explorations: 2
cost: 0.5977 USD
---
## Findings
- **F1:** The short side carries the book's losses: short positions summed -0.65 in bar gains over 4,984 coin-bars, while long positions summed +12.70 over 9,310; the lightest fifth of breakouts falls only -0.42 % in excess over 12 hours (total -0.24 %, t -2.65, 519 cases), under the 0.31 % cost of a trade, against +1.84 % excess for the heaviest fifth (total +2.02 %, t 2.72, 519 cases).
- **F2:** The rise after heavy breakouts lives in rising markets, and heavy volume alone does not carry it: in a rising trend, breakouts at a log volume ratio above 0.9 gain +3.14 % excess over 12 hours (t 2.05, 218) and those at 0.5 to 0.9 gain +0.78 % (t 2.24, 209); the same volumes without a breakout gain -0.49 % (t -2.04, 529) and +0.20 % (t 0.90, 683); in a choppy trend, very heavy breakouts gain +0.01 % (t 0.01, 167).
- **F3:** Net of the 0.31 % cost, a 12-hour long on breakouts with a log volume ratio above 0.5 earns +1.86 % per case in rising markets (t 2.31, 427 cases), against +0.32 % in every other trend (691 cases).
- **F4:** The book's deepest fall is -13.1 %, and its falls of more than 5 % cluster in w2, w3, w12, w13 and w18 (77 %, 79 %, 59 %, 70 % and 61 % of their days); inside these falls both sides lose (shorts -0.74, longs -0.57 in summed bar gains), the longs in choppy and falling trends contributing -0.45 of that.
- **F5:** The volume gradient lives in the 12-hour horizon: at 24 hours, the heaviest fifth gains +0.71 % excess (t 1.06, 234 cases); at 48 hours the fifths are noise (t at most 0.62 in size).
- **F6:** The book trails holding because it is flat for most of the coin's rise: it is in a position on 45 % of days and earned 14.8 bps a day in 2017, against the coins' 122 bps, so its gain against holding has to come from bigger timing per case, not from more exposure.

## Ideas
- `136-01.d1_heavy-breakout-long-only` (from F1, F3, F5): After a 4-hour bar closes above the highest high of the prior 24 hours, the price over the next 12 hours rises more the heavier that bar's volume is against the coin's average 4-hour volume of the past 5 days.
- `136-01.d2_rising-market-heavy-breakout-long` (from F2, F3, F4, F6): In a rising market, after a 4-hour bar closes above the highest high of the prior 24 hours, the price over the next 12 hours rises more the heavier that bar's volume is against the coin's average 4-hour volume of the past 5 days.

Explorations: `exploration/` (each round's function and its result). Ideas: `ideas/`.
