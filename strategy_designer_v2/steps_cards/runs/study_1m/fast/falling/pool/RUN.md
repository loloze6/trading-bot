# Direction 25 (b), falling/pool: which of the ideas ever tried earn when coins fall? (2026-12-24)
**Limit, first of all:** the ideas were written by people and models who knew these years; the comparison counts, not the level. A measure: no strategy is proposed. Rules committed before any figure by kind of month (`pool.py`, `months.py`, `sides.py`).
Months: falling = the 25 coins most traded at the time lost over 5 %; flat; rising = gained over 5 %. In 2020-2025: 31 falling, 15 flat, 26 rising. 748 ideas, long and short sides apart: 919 sides with enough days.

## The answer
**None really does. The short sides that earned in past falling months go on earning in the next ones, but no more than selling the market blindly, and they give it all back, and more, in flat and rising months.**
Points of the account a month on unseen years, each book at 20 % a year of swing:
| Book | Falling | Flat | Rising | All months | Left once the market is out (t) | Really earns |
|---|---|---|---|---|---|---|
| **Shorts chosen on past falling months** (127 to 191 a year) | **2.71 +/- 0.69** | -2.16 +/- 0.52 | -4.37 +/- 0.76 | -0.86 +/- 0.56 | 0.1 (0.3) | no |
| Every short, no choice | 3.15 +/- 1.14 | -3.39 | -5.48 | -1.33 +/- 0.73 | 0.0 (0.0) | no |
| **Plain short**: the market sold all the time | **3.17 +/- 0.45** | -1.00 | -7.33 | -1.49 +/- 0.66 | - | no |
| Short under the 20-day average | 2.09 +/- 0.75 | -3.04 | -3.17 | -0.88 +/- 0.51 | 0.3 (0.6) | no |
| Longs chosen on past falling months (0 to 18 a year) | 1.27 +/- 1.17 | 0.30 | 1.61 | 1.17 +/- 0.58 | 0.7 (1.1) | no |
| Shorts chosen on ALL past days (23 to 38) | 2.71 +/- 1.18 | -1.35 | -1.09 | 0.49 +/- 0.61 | 1.0 (1.7) | no |
| Longs chosen on ALL past days, today's way | -1.43 +/- 0.47 | 0.93 | 6.78 | 2.03 +/- 0.67 | 1.0 (2.9) | no |

"Really earns" was fixed before: falling months 2 errors above 0, all months above 0, and t of 2 or more once the market is out.

## By luck?
If each family's side were drawn at random, 2 to 6 sides would pass the choice in a middle draw (under 15 in 95 draws of 100).
| | 2020 | 21 | 22 | 23 | 24 | 25 |
|---|---|---|---|---|---|---|
| Shorts that pass | 127 | 128 | 139 | 191 | 178 | 177 |
| Longs that pass; luck: middle, 95th of 100 | 0; 6, 15 | 14; 4, 12 | 18; 3, 10 | 15; 3, 8 | 14; 2, 9 | 13; 2, 7 |

The shorts pass because they are short, not by luck and not by skill. The longs that pass are a little more than luck gives, but what they do next is inside its error, and shrinks year after year: 5.8, 2.0, 0.5, 0.0, -0.9 points a falling month from 2021 to 2025.

## What it says
1. **A past gain in falling months does not find a skill; it finds a side.** Asked this way, the pool answers "sell".
2. **Flat months are the silent cost:** every short book loses 1 to 3.4 points in each, as much as it gains in a falling one.
3. The two least bad leads, neither passing: the few shorts chosen on ALL past days (rising months cost them only 1.1 points; left 1.0 point a month, t 1.7), and the few longs that buy falls. Nine books were read: the best of nine at t 1.7 among these is what luck gives.

## How it was checked
Long + short less costs gives each idea's own days back: 730 of 748 at a link over 0.99. The check led to 16 records with an account at 0 or under, which differ because they are cleaned here (and now in `choose`: same conclusions); 2 others stay under 0.99, not looked into. The months: 20 of the 36 of 2022-24 end under their start, the count given in the brief.

## Not looked at
Ideas that would sell only after the month has begun to fall (none was written so); coin against coin inside falling months; 2026 (too few records).

## Does the bot come near an account at 0? (`bankrupt.py`, `tables/bankrupt.json`; asked by the study session)
**None of the 16 records is among the 15 live strategies, v28's 36, or the 94 the replay ever held (76 from 2022): 0 accounts at 0 or under in 55,400 (one coin, one 4-month window).** Values are read at bars' closes: inside a bar an account can go lower.
| | Strategies | Accounts | Under 50 % of the start | Under 25 % | Lowest | Worst day |
|---|---|---|---|---|---|---|
| Live (v8) | 15 | 8,411 | 14 | 0 | 26 % (BCH, 2026-08-21, calm-chop-continuation-lean) | -61 % (the same) |
| v28 | 36 | 20,154 | 63 | 3 | 16 % (DOGE, 2021-04-17; XRP, 2020-11-22) | -70 % (TRX, 2024-12-03) |
| Replay, from 2022 | 76 | 44,240 | 140 | 9 | 13 % (DOGE, 2020-07-08, chop-continuation family) | -77 % (the same) |

Accounts are counted in both the strategy's own record and the common one. An account is one coin's share of one strategy, not the bot's money.
