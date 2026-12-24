# Dig 7, `falls`, questions 1 and 2 (calm's session, 2026-12-24)
Observed, to 2026-08-31; nothing later read. The 24 live coins, equal parts, Kraken's hourly prices, bought one hour after the moment; % before costs unless said. **The checker has since rebuilt the two facts (`checker/CHECKS.md`, part 14): read the next block first.**
**The list:** `moments.csv` (known at the hour) and `moments_after.csv` (what followed, never a condition). Column `list`: "cells" = `cells/tables/shared.csv` (96), "design" = `design_check` (195, reproduced to the digit). They are two different lists: 67 of the 96 have a design moment within 48 hours. On the same prices cells' moments give +0.37 (0.85) to 2021 and +1.27 (0.87) since.

## What the checker says of them (24 December, 12:45 Paris)
- **The shaken market (B26):** rebuilt to the digit, not broken on these moments (3.8 errors, and 3.2 on the coins of the time). **But the size is made by "24 hours over 30 days", the measure that shows it best:** over nine measures the gap since 2022 goes from 0.3 to 3.6 points, middle 1.3. **On about 90 moments nobody had used the gap is not told from 0.** So: expect 1.3 points, not 3.5, and call it a lead, not a fact.
- **Buying within hours (B19, `calm/RUN.md` part ten):** holds on the coins of the time (+1.14 % since 2022, net 0.84 % a fall), **within two hours only**: 4 hours after 0.58, 8 hours 0.22. Without its 5 best falls 0.33 net, not told from 0. Its costs in those hours are 1.3 times the year's.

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

## Is the bot larger in the agitated half? (`size.py`) Yes, twice; its fall family is not
Net side at the midnight after, % of the account; gain in the 24 hours after the buy, bps of the account (errors); cut known at the time:
| | More agitated: side | gain | Less agitated: side | gain | Worst, less agitated |
|---|---|---|---|---|---|
| The bot 2022-26 (39 and 70 moments) | **4.6** | **17.2 (4.1)** | 2.2 | 1.9 (0.8) | -66 |
| Its fall family | **1.3** | 5.9 (4.1) | **1.6** | 1.4 (0.6) | -75 |
| All the rest | 3.4 | 11.2 (3.4) | 0.5 | 0.5 (0.3) | -40 |
| The bot 2018-21 (35 and 31) | 4.5 | 22.3 (2.7) | 2.5 | 5.0 (1.7) | -24 |
| Its fall family | 1.9 | 9.3 (2.8) | 1.6 | 4.8 (1.8) | -23 |

- The bot is already the right way round: 669 of the 800 bps it made after these falls since 2022 came in the agitated half.
- **It is the OTHER strategies that make it so.** The fall family is as large or larger where falls go on (1.6 against 1.3 since 2022; link of its size with agitation -0.09), and its worst day of all, -75 bps, is there.
- By year since 2022 the whole bot gained in every year in the agitated half: 7, 5, 34, 20, 19 bps a moment; in the other 7, 2, -8, 1, 4.
- Sizing the fall family by it was then tried: see 2b, it does not pay.

## 2b. Should the bot hold less after the quiet falls? (`less.py`) No
**It would have cost gain in both periods and made the worst fall deeper, not shallower.** The bot after a quiet fall is not a loser: +1.0, +2.6, +1.5 bps on the three days after (70 falls since 2022), like an ordinary day (1.3); +5.8, +3.0, +2.1 to 2021. It holds 2.3 % there, long and short.
First way read, as written: the whole bot at half for 3 days from the first midnight after a quiet fall, true costs.
| | Change, bps of the account a day (errors) | Sharpe | Worst fall, bps | Gain a day at the same worst fall | Worst day |
|---|---|---|---|---|---|
| 2018-21 | -0.15 (-2.6) | 2.93 to 2.82 | 185 to 187 | 2.59 to 2.41 | -80, same |
| 2022-26 | -0.11 (-1.7) | 1.77 to 1.79 | 214 to **280** | 1.30 to **0.91** | -116 to -74 |

- 36 ways a period were tried (whole bot, its longs, its fall family; half or none; 1 or 3 days; three kinds of falls): **none passes the mark** (0.05 of Sharpe in both periods and a smaller worst fall). The best since 2022, longs only at half, 1.77 to 1.88, is 2.93 to 2.87 to 2021. The same done at random midnights changes Sharpe by -0.04 in the middle, +0.10 at the 95th of 100 since 2022.
- The fall family at half: 1.77 to 1.71 and 2.93 to 2.87. **This answers the question left open above: do not size the fall family down after quiet falls.**
- After SHAKEN falls, holding less costs more (2.93 to 2.70; 1.77 to 1.68): the split is seen in the bot too, but as gain on one side, not as loss on the other.
- Why the 8 worst falls do not hurt it: they are the average coin's losses; the bot had 2.2 % of the account net long, and part of it short.
- **Its worst day, 2022-11-09 (-116), is one of them:** the second day after the quiet fall of 7 November 2022 14:00; the day before it (-70) the first. Of its 10 worst days since 2022, 4 follow a quiet fall within 3 days, 2 a shaken one, 4 none. To 2021: 0, 2 and 8.

## 1b. A fight or a slide? (`fight.py`) How much prices swing, not how they went down
Read on two lists: design's moments, and **the coins of the time** (each quarter the 25 most traded on Binance spot, 137 coins in all, dead ones in; the same sign made and paid on them): 75 moments to 2021, 109 since. My own rebuild of the checker's list: next 24 h +1.17 (1.4) and +0.94 (2.0); the checker has +1.15 and +1.02.

**The shaken market holds on the coins of the time**, cut known at the time, next 24 h %:
| | More agitated | Less | Link (errors) |
|---|---|---|---|
| 2018-21 | +3.31 (2.2); 26 | -0.65 (-0.5); 29 | +0.24 (2.1) |
| **2022-26** | **+3.65 (4.8); 34** | **-0.28 (-0.5); 75** | +0.33 (3.4) |
| Both | | | **+0.32 (4.3)** |
More less less by year from 2019: +1.5, +4.4, +4.5, +6.2, +1.4, +7.1, +4.1, -1.0. Of the 12 worst, 2 were in the more agitated half (22 May 2021, 26 November 2020). But 159 of the 184 moments lie within 48 h of a design moment: other coins, dead ones in, mostly the same days. On the 25 that are not, too few to tell: +2.55 (6) and +1.53 (16).

| Known at the sign | Link: design, both periods | Coins of the time, both | Reading |
|---|---|---|---|
| Swing of the average coin | +0.27, +0.11 | +0.17, +0.29 (all 3.5) | the same thing as agitation (0.85 alike) |
| **Dollars traded over 30-day usual** | +0.19, +0.14 (all 2.5) | +0.20, +0.25 (all **3.5**) | **named**: much traded +2.10 (3.1), little +0.13 since 2022 |
| **Straight** (distance over the sum of moves) | 0.00, -0.05 | +0.07, -0.13 | **nothing** |
| Up hours, in usual hours | +0.09, +0.09 | -0.02, +0.24 | not in both |
| Biggest hour's share | +0.02, -0.13 | +0.07, 0.00 | nothing |

- **So not a fight against a slide.** (In a fall the up hours' share IS (1 - straight) / 2: one reading, not two.) The one place where a fight looks better: much swing since 2022 on the coins of the time, +3.12 against +0.36; to 2021 it is the other way, +1.35 against +2.46. Not in both: not kept.
- Dollars traded and agitation go together (0.61): put side by side, neither passes 2 errors in every case. One fact with two faces: a fall in which much is moved and much is traded comes back.
- 32 things read in all, 2 named; by luck 0.3.

## Three counts of falls: one line each, so that nobody mixes them
| Whose | A coin is in it when | The market falls when | One entry | Prices | How many |
|---|---|---|---|---|---|
| `cells` (96) | down over 24 h, and its next 4 hours are expected in the largest fifth of its year | 2 in 3 or more of the 25 coins most traded AT THE TIME, dead ones in, at an hour | after 48 h without | Binance spot | 49 to 2021 (from 2019-02), 47 since |
| design session (195) | agitated (24 h of hourly moves over 30 days, highest fifth), and down over 24 h, however little | over 67 % of the 24 live coins, at an hour | the next one 72 h later at least | Kraken joined | 86 to 2021 (from 2018-01), 109 since |
| `calm` (169) | agitated (same), and down over 24 h by MORE than its usual day | 2 in 3 or more of 25 research coins, at a minute | after 24 h without | Binance, by minute | 64 to 2021 (from 2018-09), 105 since |

## Does the bot follow a day's move in agitation? (`follow.py`, after fact A30 of `cells`)
**Half of its money does, and it earns less there than the half that goes against the day; but it is not on the wrong side: it still gains.** Shaken day = the coins' agitation in the highest fifth of the year before, at midnight. Before costs, bps a unit held a day (errors):
| On shaken days | Follow the day: money | gain | Go against it: money | gain | Followers by year 2022 to 26 | The others |
|---|---|---|---|---|---|---|
| 2018-21 | 43 % | 49 (1.5) | 57 % | **213 (6.0)** | | |
| 2022-26 | 50 % | 52 (2.1) | 50 % | **72 (4.2)** | 19, 40, 186, -13, 17 | 94, 80, 46, 99, 33 |
- **The side against the day is the steady one, every year; the followers live on 2024.** No family's followers are under 0 in both periods or by 2 errors: "wrong side" is not said of any (mark written before).
- Weakest: followers of the fall family 18 (0.5) on 29 % of its money, of the other daily ones 31 (0.9) on 60 %. The weekend family's followers 86 (2.0): 111 and 253 in 2023 and 2024, -36 in 2026.
- 18 strategies of 92 follow 60 times in 100 or more in each period they were held: 17 % of the money, 83 bps (2.6) since 2022, but 10 and 20 in 2025 and 2026.
- A30 on this measure: on shaken days a day's link with the next is -0.17 to 2021 and -0.09 since; following the average coin loses 57 (1.5) and 35 (1.6) bps; on other days 0. By year since 2022: -107, -56, +34, -38, +15.
- So a strategy that follows is not the market's day followed: its coins and hours carry it. Costs are not in this table.

## Facts for the register
| Fact, size and error | Years, coins | Why | Where it stops | What it can serve | File |
|---|---|---|---|---|---|
| **A shared fall comes back when the market is already shaken**: next 24 h +3.47 % (4.7 errors) in the more agitated half, -0.08 (-0.1) in the other; link +0.28 (2.9) | 2022-26, 109 moments; 2018-21 +2.84 and +1.93, link +0.27 (2.5) | guess: its sellers are done | two other lists, same way, smaller since 2022 (1.42 and 1.08; 1.82 and 1.03); 2026: 2 moments; one of 27 things read | the condition to freeze beside the plain rule | `agitated.csv`, `why_splits.csv`, `agitated_check.csv` |
| **A third of the bot's gain comes in the 24 hours after shared falls**, on 6 % of days | 2022-26 33 %; 2018-21 35 % | measured at its midnight positions | what it does inside the day is not seen | being out on those days is the dear mistake; the new part is small | `bot.csv` |
| **In agitation the bot's bets against the last day are the steady ones**: 72 bps a unit held (4.2 errors), above 0 every year; those that follow it 52 (2.1), made in 2024 (186), about 0 in 2025-26 | 2022-26; 2018-21: 213 (6.0) and 49 (1.5) | the market's day is partly undone then (A30) | before costs; no family of followers is proven to lose | less weight on followers in agitation: a question, not a rule | `follow.csv`, `follow_strategies.csv` |
| **The bot is twice as large in the agitated half of the shared falls, but its fall family is not**: 4.6 % against 2.2; the family 1.3 against 1.6 | 2022-26; 2018-21: 4.5 and 2.5, family 1.9 and 1.6 | measured; the rest of the bot grows there | the split is not yet confirmed (checker asked) | tried (2b): sizing it down after quiet falls costs in both periods | `size.csv` |
| **The bot does not lose after quiet falls, so holding less there does not help**: +1.0, +2.6, +1.5 bps on the 3 days after, an ordinary day 1.3; at half for 3 days Sharpe 1.77 to 1.79 and worst fall 214 to 280 bps | 2022-26, 70 falls; 2018-21: 2.93 to 2.82 | measured: its side is small and mixed there | its worst day (2022-11-09, -116) does follow one | leave its size alone | `less.csv`, `less_after.csv`, `less_worst_days.csv` |
| **The shaken market holds on the coins of the time, dead ones in**: +3.65 % (4.8) against -0.28; link +0.32 (4.3) over all years | 2022-26, 109 moments; 2018-21 +3.31 and -0.65, 75 | measured: it is swing, with dollars traded (3.5 errors), not the straightness of the fall (0.00 to -0.13) | 159 of 184 moments are the same days as design's; 2026 the other way (4 moments) | the split does not come from choosing today's coins | `fight.csv`, `fight_inside.csv` |
| **A fall that goes lower after the buy is not a loser**: lower after 4 h, then +1.89 (3.3); higher, +0.27 | 2022-26; no difference to 2021 | - | the worst still lose 14 to 18 % | no stop in the first hours | `why_early.csv` |
| **Taking the bot's own fall bets soon after the shared fall does not pass**: Sharpe 1.76 to 1.89 since 2022 (+0.13, error 0.07), 2.95 to 2.43 before (-0.52, error 0.45) | 2022-26, 98 falls; 2018-21, 61 | measured: 12 March 2020 alone costs 282 bps, the 60 others gain 82; since 2022 the gain sits in the first hour (+3.8 bps a fall, 2.3 errors; later +0.5) | 1.6 % of the account more a fall: 0.09 bps a day | leave the fall bets at midnight | `early_3h.csv`, `early_late_3h.csv` |
| **B19 as its own bet of fixed size adds a little to the bot at its live size**: +0.66 bps a day on 8.0 since 2022 (2.2 errors), Sharpe 1.75 to 1.82 (+0.07, error 0.06), worst fall 13.4 to 14.4 %; before 2.94 to 3.05 (+0.12, error 0.12), 11.6 to 15.9 % | 2022-26, 105 falls; 2018-21, 64; days already read; second reading, the unit corrected after the first | measured: the hour is right (random hours as good 0.5 times in 100); 63 of 100 dollars double what the bot holds, 18 are new | one size, 10.58 % of the account; 80 new falls for even odds of 2 errors, 3.8 years; nothing gained at an equal worst fall | no rule to write down; more of the bot's own bet at a better hour | `own_bet_live.csv`, `own_bet_x20.csv`; first unit `own_bet.csv` |

## The next questions
1. Freeze two rules side by side, every moment and the more agitated ones, cut as here, for a paper watch? 8 moments a year: about how long until told from 0 must be said first. 2. Is a shaken market the same thing as "a second leg": how many days since the shaking began? 3. Does agitation tell the other scales `cells` reads?

## The bot's own fall bets taken soon after the shared fall instead of at midnight: the mark is missed
**In short: no. Since 2022 it adds +0.13 of Sharpe, before 2022 it takes 0.52 off, all of it on one day, 12 March 2020. The bot should not move its fall bets earlier as they are.** Terms fixed in `early.py` before any result (exits unchanged, only the falls shared by two thirds move, mark +0.1 of Sharpe in both periods and not less in more than one year).

**What "earlier" means.** At the first of 8 clocks a day (every 3 h) after the fall, each daily strategy decides as at midnight, on the 24 hours that end there, its 5, 20 or 60 days counted on that clock. None reads the weekday, so all can. 22 of the 32 moved (96 % of the family's money); the 10 others, held in fewer than 4 windows, keep midnight.
**Proof.** Six strategies run at midnight by the same code against the bot's record: link 1.0000 in both periods for five, 0.9991 since 2022 for the sixth. 374 coin-days of about 134,500 are held here and not in the record.

| Full reading, 8 clocks | 2018-21, exits unchanged | kept 24 h | 2022-26, exits unchanged | kept 24 h |
|---|---|---|---|---|
| Falls, moved | 64, 61 | | 105, 98 | |
| Net a fall, bps of the account | -3.3 | -2.8 | +1.6 | +1.5 |
| Bps of the account a day (errors) | -0.17 (-0.7) | -0.14 (-0.6) | +0.09 (+1.9) | +0.09 (+1.2) |
| Sharpe of the bot | 2.95 > 2.43 | 2.95 > 2.46 | 1.76 > 1.89 | 1.76 > 1.86 |
| Its change, error | -0.52, 0.45 | | +0.13, 0.07 | |
| Gain a day at the bot's worst fall, bps | 2.62 > 0.94 | 2.62 > 1.00 | 1.30 > 1.39 | 1.30 > 1.23 |
| Years less | 1 (2020: 3.36 > 2.17) | 1 | 1 (2026: -0.05 > -0.13) | 2 |
| Same move on random days, change of Sharpe: middle, 95th | -0.01, +0.05 | | -0.03, +0.03 | |

Other years, exits unchanged: 2018 2.84 > 2.84, 2019 2.68 > 2.74, 2021 3.04 > 3.10, 2022 1.57 > 1.57, 2023 2.62 > 2.90, 2024 3.02 > 3.34, 2025 0.99 > 1.12.

| The clock came after the fall | 2018-21: falls, net bps a fall (errors) | 2022-26 |
|---|---|---|
| 0 to 1 h | 22, -10.0 (-0.8) | 34, **+3.8 (+2.3)** |
| 1 to 2 h | 14, +0.3 (+0.1) | 25, -1.0 (-1.2) |
| 2 to 3 h | 19, +1.8 (+1.0) | 36, +1.3 (+0.7) |
| over 3 h | 6, -3.2 (-0.9) | 3, few |

**Why**
- **12 March 2020.** The line came at 08:01 UTC; at 09:00 the family would have held 9.4 % of the account long in place of 0.8. The coins fell a further third by midnight: -282 bps in one day, against +82 on the 60 other falls together. At midnight the bot bought nearly as much (8.5 %), after the fall. Waiting for the close is what protected it.
- Described after the result, so not a pass: without that day the change to 2021 is +0.05 (error 0.06), still under the mark; within the hour +3.0 bps a fall, near the +3.8 since 2022.
- **What is gained sits in the first hour.** Since 2022 the 34 falls with a clock within the hour give +0.11 of the +0.13; the 64 later ones +0.02 (error 0.05). It agrees with the checker: two hours, no more.
- **Why so little a day: both factors.** The earlier bet adds 1.6 % of the account to the side held, gains 1.2 % on it, 21 falls a year: 0.09 bps a day. The bot makes 1.30.
- Since 2022 the three best falls make 107 of the 159 bps.

| Whom does the hour add? | 2018-21 | 2022-26 |
|---|---|---|
| Side held before the fall, at the hour, after midnight, % of the account | 1.3, 3.0, 1.7 | 1.1, 2.7, 1.5 |
| Long at the hour, not after midnight: falls, net bps a fall | 10, +2.3 | 10, +6.4 |
| Long after midnight, not at the hour | 0 | 1 |
| Long at both: falls, net bps a fall | 49, -4.5 | 83, +1.2 |
| Traded more a fall, % of the account | 2.4 | 2.5 |

- Falls bought at the hour and missed at midnight are the ones that come back before the close; 10 in each period, too few to build on.

**Read again how:** the mark was judged once, on way A with every fall in. Seen besides: way B, 4 lateness lines a period, the 4-clock grid (2.95 > 2.75 and 1.76 > 1.88, same answer). Files: `early.py`, `early_read.py`, `proof.py`; `tables/early*_3h.csv`, `early*_6h.csv`.
**Next question:** the bet at the hour is largest when the fall is deepest (9.4 % on 12 March 2020). Is a bet of the same size at every fall, bought within the hour, worth its worst day? A new rule, seen after the fact: to be written and judged on days not yet read.

## B19 as its own small bet of fixed size beside the bot: small and real beside the bot at its live size, too slow to prove
### Second reading: the bot at the size it is held (the one to use)
**In short: Sharpe 1.75 > 1.82 since 2022 (+0.07, error 0.06) and 2.94 > 3.05 before (+0.12, error 0.12); +0.66 bps a day on 8.0. The mark is still missed, and 3.8 years of new falls are needed: no rule to write down.**
Second reading of the same days, made AFTER the first result because its unit was wrong: a bet in % of the account was laid beside the bot at its natural size (14 bps a usual day), at which nobody holds it. Same bet, only the bot is multiplied: x 6.25 brings its days to the live bot's swing (0.88 % a day, `outlook/RUN.md`; it is v28's replay, the live bot is v8), x 9.47 to a 20 % worst fall (`two_factors.json`).

| | 2018-21, live size | at the 20 % worst fall | 2022-26, live size | at the 20 % worst fall |
|---|---|---|---|---|
| Bot, then bet, bps a day | 16.2; +1.51 | 24.6; +1.51 | 8.03; +0.66 | 12.18; +0.66 |
| **Sharpe** | **2.94 > 3.05** | 2.94 > 3.02 | **1.75 > 1.82** | 1.75 > 1.80 |
| Its change: error, 5 to 95 of 100 | +0.12: 0.12, -0.07 to +0.31 | +0.09: 0.08, -0.04 to +0.21 | +0.07: 0.06, -0.02 to +0.17 | +0.05: 0.04, -0.01 to +0.12 |
| Worst fall, % of the account | 11.6 > 15.9 | 17.5 > 21.9 | 13.4 > 14.4 | 20.2 > 20.9 |
| Gain a day at the bot's worst fall, bps | 16.2 > 12.9 | 24.6 > 20.9 | 8.03 > 8.05 | 12.18 > 12.47 |
| Same bet at random hours: middle, 95th; as good, of 100 | -0.05, +0.06; 0 | -0.03, +0.05; 0 | -0.06, +0.02; 0.5 | -0.04, +0.02; 0.5 |
| 10 Oct 2025 bought 13 % dearer | | | 1.80 | 1.79 |
| **Of 100 dollars: double a long, cancel a short, new** | 51, 9, 40 | 54, 10, 35 | **63, 19, 18** | 66, 21, 13 |

| Year | Sharpe, live size | Worst fall, % | Sharpe, 20 % size | Worst fall, % |
|---|---|---|---|---|
| 2019 | 2.67 > 2.75 | 9.2 > 8.6 | 2.67 > 2.73 | 13.9 > 13.3 |
| 2020 | 3.34 > 3.23 | 11.6 > 15.9 | 3.34 > 3.28 | 17.5 > 21.9 |
| 2021 | 3.03 > 3.62 | 10.5 > 7.0 | 3.03 > 3.45 | 16.0 > 12.4 |
| 2022 | 1.57 > 1.71 | 13.4 > 14.0 | 1.57 > 1.67 | 20.2 > 20.9 |
| 2023 | 2.61 > 2.71 | 11.4 > 12.5 | 2.61 > 2.68 | 17.2 > 18.3 |
| 2024 | 3.01 > 2.92 | 11.9 > 14.4 | 3.01 > 2.96 | 18.0 > 20.6 |
| 2025 | 0.99 > 1.16 | 7.9 > 8.8 | 0.99 > 1.10 | 12.0 > 12.9 |
| 2026 | -0.05 > -0.03 | 9.1 > 8.8 | -0.05 > -0.04 | 13.8 > 13.4 |

- **The first reading's "60 of 100 dollars are new" was wrong by the same unit:** at its live size the bot already holds most of these coins: 18 new. The bet is mostly more of what the bot has, at a better hour.
- The gain a fall, the two factors, the split by the fall family and the number of new falls do not depend on the bot's size: tables below.
- **Mark at the live size:** +0.1 of Sharpe in both periods: NO (+0.12 and +0.07); not less in more than one year of each: yes (2020, 2024); 63 new falls or fewer: NO (80).
- 12 March 2020 still takes the worst fall from 11.6 to 15.9 %: at an equal worst fall the bet loses before 2022 and gives nothing since.

### First reading, kept as it was: the bot at its natural size (wrong unit for the Sharpe, the worst fall and the new money)
**In short: the bet gains (+0.66 bps of the account a day since 2022, half of what the bot makes), but it doubles the worst fall and leaves the Sharpe where it was: 1.75 > 1.79 since 2022, 2.94 > 2.90 before.** All these days had been read: it could not be a pass. Terms, size and mark written and pushed before the result (`own_bet.py`): the average coin bought one hour after the fall, kept 24 h, 10.58 % of the account each time (2 % of the account at -18.9 %), Kraken's mark (94 coins of 100 since 2022), costs x 1.07. One correction made before any result: the first day of each window is missing in the bot's record (23 days), counted 0.

| | 2018-21 | 2022-26 |
|---|---|---|
| Falls, up after costs | 64, 46 | 105, 66 |
| Net a fall, % of the bet (error) | 2.72 (0.82) | 1.01 (0.44) |
| Bot, then bet, bps of the account a day (errors) | 2.60; +1.51 (3.0) | 1.29; +0.66 (2.2) |
| **Sharpe, bot > bot + bet** | **2.94 > 2.90** | **1.75 > 1.79** |
| Its change: error, 5 to 95 of 100 | -0.04: 0.54, -0.85 to +0.88 | +0.04: 0.26, -0.38 to +0.46 |
| Worst fall, bps | 185 > 623 | 214 > 447 |
| Gain a day at the bot's worst fall, bps | 2.60 > 1.22 | 1.29 > 0.93 |
| Worst single fall, bps | -282 (2020-03-12) | -169 (2024-04-12) |
| Traded a day, % of the account x net bps a dollar | 1.11 x 136 | 1.31 x 51 |
| Without its 5 best falls, net % | 1.78 | 0.51 |
| Same bet at random hours, change of Sharpe: middle, 95th | -0.61, 0.00 | -0.54, -0.13 |
| New falls for 2 errors: even odds, 8 in 10 | 23, 47 | **80, 161** |

| Year | Falls | Net a fall, % | Bot, bet, bps a day | Sharpe | Worst fall, bps |
|---|---|---|---|---|---|
| 2019 | 18 | 1.80 | 1.91, 0.94 | 2.67 > 2.70 | 147 > 176 |
| 2020 | 26 | 0.88 | 3.69, 0.66 | 3.34 > 2.35 | 185 > 623 |
| 2021 | 20 | 5.93 | 1.92, 3.44 | 3.03 > 4.14 | 168 > 86 |
| 2022 | 22 | 1.71 | 1.37, 1.10 | 1.57 > 1.91 | 214 > 274 |
| 2023 | 25 | 0.96 | 1.42, 0.70 | 2.61 > 2.67 | 182 > 314 |
| 2024 | 18 | 0.54 | 2.51, 0.28 | 3.01 > 2.13 | 190 > 447 |
| 2025 | 30 | 1.14 | 0.70, 0.99 | 0.99 > 1.61 | 126 > 267 |
| 2026 | 10 | 0.09 | -0.03, 0.04 | -0.05 > 0.02 | 146 > 147 |

| The bot's fall family at the buy | Falls | Net a fall, % (error) | Bps a day | Bot's side then, % of the account |
|---|---|---|---|---|
| 2022-26, already long | 79 | 1.03 (0.57) | 0.51 | 4.0 |
| 2022-26, not long | 26 | 0.97 (0.50) | 0.16 | 0.0 |
| 2018-21, already long | 55 | 2.54 (0.82) | 1.21 | 2.8 |
| 2018-21, not long | 9 | 3.82 (3.22) | 0.30 | 2.7 |

**New money or the same twice?** Coin by coin since 2022, 60 of 100 dollars are on coins the bot does not hold, 33 double a long, 8 cancel a short (2018-21: 74, 24, 2). Against the fall family alone 81 are new. Gains of the bet and of the bot on the same days: link 0.38 (0.16 before).

**Why the Sharpe does not move.** One fall moves the account by about 48 bps, an ordinary day of the bot by 14: some 22 days a year then carry more risk than all the others. The hour itself is right: the same bet at random hours takes 0.54 off; only 1.5 of 100 random draws do as well since 2022, 8 of 100 before. The gain is real money and too few days.
**The size does not hold 2 %:** set on days since 2022, it lost 2.8 % on 12 March 2020. If the empty book of 10 October 2025 is paid (13 % dearer), 1.75 > 1.67.
**Mark, written before:** +0.1 of Sharpe in both periods: NO. Not less in more than one year of each: yes (2020, 2024). 63 new falls or fewer: NO, 80 at even odds, 3.8 years at 21 a year; 161 for 8 chances in 10, 7.7 years. I expected the Sharpe to pass: wrong.
**What is not said:** a smaller size was not looked at (one size asked): the falls to wait for would be the same whatever the size.
Files: `own_bet.py`; `tables/own_bet.csv`, `own_bet_years.csv`, `own_bet_split.csv`, `own_bet_falls.csv`.
