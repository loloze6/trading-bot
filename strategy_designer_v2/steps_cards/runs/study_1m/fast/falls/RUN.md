# Dig 7, `falls`, questions 1 and 2 (calm's session, 2026-12-24)
Observed, to 2026-08-31; nothing later read. The 24 live coins, equal parts, Kraken's hourly prices, bought one hour after the moment; % before costs unless said. No checker has rebuilt it.
**The list:** `moments.csv` (known at the hour) and `moments_after.csv` (what followed, never a condition). Column `list`: "cells" = `cells/tables/shared.csv` (96), "design" = `design_check` (195, reproduced to the digit). They are two different lists: 67 of the 96 have a design moment within 48 hours. On the same prices cells' moments give +0.37 (0.85) to 2021 and +1.27 (0.87) since.

## In short
1. **What comes back is the fall in a market already shaken. The more agitated the coins at that hour, the more they give back.** Since 2022: the more agitated moments +3.47 % in 24 h (39 moments), the others -0.08 % (70). All 8 of the worst falls since 2022 were among the less agitated.
2. **The bot is already in it:** a third of its whole gain falls in these 24 hours, on 6 % of the days.
3. Nothing else known at the time tells the falls that go on: 26 other things read.

## 1. Why some go on
**The losers** (`tables/why_losers.csv`): the 20 worst lose 188 points, all 195 together make 281. Beside the others at that hour: the market was down 17 % over 30 days (others 0), the last 4 hours were quieter (-1.7 % against -2.5), agitation lower (1.47 against 1.56). Depth, bitcoin's part, funding and stocks: about the same.
From memory, not checked: several sit inside one long event (May 2022 the Luna collapse, November 2022 FTX, June 2022 Celsius, April 2024 Iran, July 2024 sales by Mt. Gox and Germany). A fall with a cause that is still unfolding goes on; no price says it.

**Of 27 things known, one passes the mark written before** (same sign in both periods and in cells' list, 2.5 errors): **agitation**, the coins' hourly moves of 24 hours over those of 30 days. Link with the next 24 h +0.27 (2.5) in 2018-21, +0.28 (2.9) in 2022-26, 4.2 errors over all years; cells' list +0.14 (1.3). At 2 errors: 5 things seen, 1.3 by luck (95th: 4).
| Next 24 h, cut known at the time (the middle one of all earlier moments) | More agitated (errors), up | Less agitated |
|---|---|---|
| Design list 2018-21 | +2.84 (2.5), 77 of 100; 35 moments | +1.93 (1.6), 61; 31 |
| **Design list 2022-26** | **+3.47 (4.7), 79; 39** | **-0.08 (-0.1), 59; 70** |
| cells' list 2018-21 | +2.94 (1.3); 11 | -0.27 (-0.2); 18 |
| cells' list 2022-26 | +1.42 (1.2); 26 | +1.08 (0.9); 21 |
| calm's list from minutes, 2018-21 | +5.14 (6.3); 22 | +1.70 (0.8); 22 |
| calm's list, 2022-26 | +1.82 (3.2); 42 | +1.03 (1.6); 63 |
- Same way 6 times of 6, but by far not the same size: on the other two lists the gap since 2022 is under 1 point. The three lists share most of their moments: not three proofs.
- By year, more agitated, from 2022: +4.8 (7), +1.6 (12), +4.9 (11), +3.9 (7), +0.4 (2). Less: -0.3, +0.6, -2.1, +0.2, +0.6.
- Without asking for a shared fall: on any day when the coins fell, the most agitated fifth gives +2.07 (3.2) and +0.93 (2.3), the four others about 0. After a rise, nothing (+0.40, +0.37). So it is falls, and it is agitation.
- Why, a guess: a shaken market has had its sellers; a quiet market that starts to fall has them still to come.

**Two factors, more agitated, since 2022:** net 164 bps a dollar x 4.6 % of the account traded a day = 7.5 bps a day (8 moments a year; worst -3.0 %). The others: -14 x 8.2 % = -1.1.

**Can the losers be left on the way? No.** A fall that is lower 4 hours after the buy then gives +1.89 (3.3) to 24 h, one that is higher +0.27 (0.4) (2022-26; to 2021 no difference). Leaving what goes down would leave the gain.

## The wait: why three counts seemed to disagree
They do not. Since 2022 the gain comes evenly over the 20 hours after the buy: +0.12, +0.23, +0.35, +0.29, +0.31, -0.09 by 4 hours; to 2021 it came late, +0.80 and +0.83 in hours 16 to 24.
- The design session's +0.12 after 4 h and +1.19 after 24 are the same line read at two places.
- `calm`'s curve moved the BUY and kept 24 h: waiting 1 to 4 hours loses little (0.1 of 1.2), waiting 24 loses all.
- `calm`'s 90 bps an hour after and 30 at midnight are counted coin by coin; midnight comes about 12 hours later on average, when half of it is gone.

## 2. Is the bot already in it? Yes
Its positions at midnight from `bot_by_strategy`; what it does inside a day is missing, so its hourly strategies are poorly seen. 24 h after each design moment, bps of the account at the file's size:
| | 2018-21 (72 moments) | 2022-26 (109) |
|---|---|---|
| Net side: ordinary day, then the midnight after | 1.75 %, 3.76 % | 1.96 %, 3.06 % |
| Net long at the midnight after | 86 of 100 | 75 of 100 |
| **Its gain in the 24 hours (errors); an ordinary 24 hours** | **14.8 (3.0)**; 2.5 | **7.3 (3.3)**; 1.4 |
| **Share of its whole gain; of the days** | **35 %; 5.9 %** | **33 %; 6.4 %** |
| Its fall family: share of that family's gain | 47 % | 40 % |
| Link of its gain with the moment's own | 0.53 | 0.59 |

What a bet added at each moment would bring, 2022-26 (0.19 % in and out), beside the bot (Sharpe 1.77 before the bet):
| Added | The bot's usual size (3.9 %) | Three times (11.6 %) |
|---|---|---|
| At every moment | 1.92 | 1.81 |
| At the more agitated ones | 2.07 | **2.32** |
2018-21: 2.95 becomes 2.97 and 2.63; 3.06 and 2.98. So little is new in 2018-21; since 2022 only the agitated moments add, **and they were named after these years were read.**

Withdrawn: a line "had the bot moved at the buy" (its midnight position held from the buy on). That position is chosen knowing which coins are still low; it was printed once and used nowhere.

## Facts for the register
| Fact, size and error | Years, coins | Why | Where it stops | What it can serve | File |
|---|---|---|---|---|---|
| **A shared fall comes back when the market is already shaken**: next 24 h +3.47 % (4.7 errors) in the more agitated half, -0.08 (-0.1) in the other; link +0.28 (2.9) | 2022-26, 109 moments; 2018-21 +2.84 and +1.93, link +0.27 (2.5) | guess: its sellers are done | two other lists, same way, smaller since 2022 (1.42 and 1.08; 1.82 and 1.03); 2026: 2 moments; one of 27 things read | the condition to freeze beside the plain rule | `agitated.csv`, `why_splits.csv`, `agitated_check.csv` |
| **A third of the bot's gain comes in the 24 hours after shared falls**, on 6 % of days | 2022-26 33 %; 2018-21 35 % | measured at its midnight positions | what it does inside the day is not seen | being out on those days is the dear mistake; the new part is small | `bot.csv` |
| **A fall that goes lower after the buy is not a loser**: lower after 4 h, then +1.89 (3.3); higher, +0.27 | 2022-26; no difference to 2021 | - | the worst still lose 14 to 18 % | no stop in the first hours | `why_early.csv` |

## The next questions
1. Freeze two rules side by side, every moment and the more agitated ones, cut as here, for a paper watch? 8 moments a year: about how long until told from 0 must be said first. 2. Is a shaken market the same thing as "a second leg": how many days since the shaking began? 3. Does agitation tell the other scales `cells` reads?
