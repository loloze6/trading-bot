# Dig 2, calm (2026-12-24): what prices do when a coin is quiet, and why the bot earns nothing then
Observed: 2022-01 to 2026-08, each year apart (25 coins; prices from Binance perpetuals, the bot from its positions file). These years prove nothing alone. Where it could be done the same reading was repeated on 2018-21, which had no part in finding it.
**Calm** = the coin's average hourly move of the last 24 hours, over its own of the last 30 days, is in the lowest fifth of the year before. **Agitated** = the highest fifth. **Large day** = a day's move over twice the coin's usual day (the middle one of the 30 days before).

## In short
1. **In calm the moves are large enough to pay the cost, but nothing we read says which way they go.** The bot has nothing to follow there.
2. **The bot earns on large days, when they start from agitation.** Out of calm it is on the right side of a large day 49 times in 100; out of agitation 57 (67 in 2018-21).
3. **Flat months are not calm months.** They hold as many calm coin-days as the others (20 % against 18 to 22). The two enemies are different.
4. **Calm costs the bot very little:** -0.04 bps of the account a day. Leaving it out would not change the result.

## The bot by state
| 2022-26 | Money held | Coin's move a day, bps | Caught of it | Before costs, bps | Costs | Net, bps a unit held a day | 2022, 23, 24, 25, 26 |
|---|---|---|---|---|---|---|---|
| calm | 15 % | 245 | 2.9 % | 7.2 | 11.5 | **-4.5 ± 9.0** | 2, 12, 1, -25, -6 |
| between | 55 % | 287 | 9.4 % | 27.0 | 11.1 | 15.1 ± 6.3 | 35, 16, 38, **0, -9** |
| agitated | 29 % | 393 | 19.3 % | 75.9 | 10.8 | **63.8 ± 15.3** | 63, 58, 112, 63, 23 |

| The two factors, 2022-26 (2018-21), days with no position at midnight included | Net gain a dollar traded, bps | Dollars traded a day, % of the account | Gain a day, bps of the account |
|---|---|---|---|
| calm | -3.3 (4.6) | 1.27 (0.91) | -0.04 (0.06) |
| between | 9.1 (26.7) | 4.15 (3.42) | 0.41 (0.87) |
| agitated | 43.9 (115.1) | 2.09 (1.58) | 0.92 (1.67) |

At the size of the positions file (about 5 % of the account held). The fall between the two periods is in the gain a dollar, not in the dollars traded.

| Large days | Of that state's money | On the right side | Before costs, bps | 2018-21 |
|---|---|---|---|---|
| begun in calm | 16 % | 49 % | -2 ± 38 | 48 %, 91 ± 103 |
| begun between | 21 % | 53 % | 88 ± 23 | 54 %, 152 ± 48 |
| begun in agitation | 34 % | 57 % | 190 ± 40 | 67 %, 395 ± 69 |

Of the 70 bps a day between agitated and calm, 64 come from the large days, 6 from all the others (2018-21: 137 of 157).

## What was tried and did not hold
| Reading | On the years it was seen | Elsewhere |
|---|---|---|
| In calm, a coin ahead of the others over a day falls back the next | -0.037, 3.3 errors, 5 years of 5 | 2018-21: the other sign (+0.9 error). As pairs: 3.1 bps a dollar against a cost of 9.1; under 0 in 2025 and 2026 |
| Many dollars traded: the coin rises the next day | +0.042 in calm, +0.072 in agitation, 5 of 5 | 2018-21: +0.5 and +0.8 error |
| Large days begun in calm go the way of the day before | 56 ± 2 % | 2018-21: 55 ± 3 %, so it repeats; but once the day shows itself it is spent (next 24 h: 5 and 1 bps in 2022-26; 42 and 35 in 2018-21, all of it from 2018 and 2019) |
| In calm, falls go on (my finding to 2021, `size/`) | | 2022-26: -27 ± 15 beside the average day, 4 years of 5 under 0: same sign, weaker, not proven |

Cells looked at: 210 (go on or come back; 33 at 2 errors, luck 12, 95th 19; the surplus is 15-minute returns and agitation), 48 (after bursts; 1), 240 (which way; 17, luck 14, 95th 21), 24 a period (crossings, two periods). Tables by state and by coin besides. For the way of the next move, calm shows what luck shows.

## Facts for the register
| Fact, size and error | Years, coins | Why | Where it stops | What it can serve | File |
|---|---|---|---|---|---|
| **Moves in calm are large for their cost**: a day 296, 208, 298, 321, 239 bps = 8 to 20 times the cost in and out; 4 hours 75 to 106 bps = 3 to 6.5 times. In agitation a day is 326 to 518 | 2022 to 2026, 25 coins; best for the cost ETH, XRP, AVAX (16 to 17 times), worst TRX, XMR, GRT (5 to 9) | measured: the state compares a coin with itself, and a quiet coin still moves 2 to 3 % a day | 1 hour: 1.7 to 3 times only | size and cost are not what blocks calm; any true sign of the way would pay | `tables/prices.md`, `coin.csv` |
| **In calm the last move says nothing of the next**, from 1 hour to 5 days: every cell under 2 errors; 0 coins of 25 at 2 errors for the day. At 15 min it comes back by 0 to 0.5 bps | 2022 to 2026 | measured: no link; guess: no one is forced to trade | does not cover news, order books, other markets | stop looking for the way in calm in the coin's own past price | `prices.md`, `coin.csv` |
| **The bot earns on large days begun in agitation**: 190 ± 40 bps before costs against -2 ± 38 when begun in calm. They make 64 of the 70 bps between the two states | 2022 to 2026; 2018-21: 395 ± 69 and 91 ± 103 | measured (second part): the market rises in agitation, the bot is long and longer on the right days | 2026: 99 only | judge a new strategy by which side it is on on large days | `large.csv`, `day.csv`, `ways.csv` |
| **Since 2025 the bot earns in agitation only**: between states 0 and -9 net, after 35, 16, 38; agitated 63 and 23 | 2025, 2026 | not known: its large days there pay 28 and 29 in place of 62 to 186 | errors 11 to 15 a year: a fall of that size could be partly luck | the state "between" holds 55 % of the money: the loss to explain is there, not in calm | `bot.csv`, `day.csv` |
| **What the state between lost since 2025 it lost on its longs**: 51 ± 11 bps before costs in 2022-24, 6 ± 14 since; shorts 17 ± 13 and 10 ± 17. In rising months (87 to 35) and falling ones (7 to -41) alike, in all three bars, on large days most (131 ± 28 to 16 ± 36) | 2022-24 beside 2025 to 2026-08 | half measured: the average coin-day in that state went from +11 to -10 bps, so the market explains about 21 of the 45 lost; the other 24 is a poorer choice of coin or day, inside the error | the cut at 2025 was chosen after seeing the years, so its 2.6 errors are flattered | size the longs by what the market itself gives; find what chose the good longs to 2024 | `between.csv`, `between.txt` |
| **An agitated coin that is up over 30 days goes on rising; a calm one does not**: 98 bps a day (3.1 errors) and 64 (2.9) against 17 and -21 | 2018-21 and 2022-26, 25 coins; the same on about 14 other coins to 2021: 87 against 9 | measured that it is the market and not the bot; why, a guess: many people trade at once and arrive over several days | 2022 (-41); 19 and 18 in 2025-26; half of it is the bot's own bet (link 0.52) | a condition for any bet on a rise: only in agitation | `anyone.csv`, `child.csv` |
| **The bot picks days, not coins**: of its 78 ± 15 bps a day in agitation, 44 come from being longer on the right days, 20 from being long, 14 from inside the day, **-1 ± 4 from the coin it holds** | 2022-26; 2018-21: 88, 66, 18, 7 ± 5 of 180 | measured | "coin" is against the average coin of the same state on the same day | the common question (when do coins rise) is what it answers; choosing coins is untouched ground, or empty | `who.csv` |
| **Its gain in agitation is a few days**: 61 of 1,222 make 116 % of it; all 25 coins are up | 2022-26; 2018-21: 80 % | measured | | never miss a day: being out is the dear mistake | `who_agitated.csv` |
| **Being in at the start of agitation is not shown to pay more**: bought an hour after it begins, 24 h: 24 bps (1.4 errors) | 2022-26; 2018-21: 104 (2.7) | not known | 5,809 beginnings, in clumps | no hurry; the bot already takes 24 % of its gain on that first day | `entry.csv`, `entry_market.csv` |
| **A bet begun in calm is as good as another once calm ends**: 40 ± 12 bps before costs, 30 net, against 34 ± 7 and 22 for bets begun between. While calm lasts: 11 ± 9, -1.5 net | 2022 to 2026; 2018-21: 120 ± 37 after, 14 ± 26 during | measured: what counts is the state today, not the day of entry | the position of a bar on a coin stands for a bet | do not refuse the bets begun in calm; leaving out only their calm days gives about 0.04 bps of the account a day: nothing | `bets.csv`, `ticket.csv`, `factors.csv` |
| **Flat months are not calm**: calm 20 % of coin-days (22 in falling, 18 in rising months), average move a day 308 bps (359, 310), large days 20 % (21, 23). The bot earns 25 ± 20 before costs in agitation there, against 112 ± 22 in rising months | 12 flat months of 56 (average coin within 5 %); 2018-21: 6 months, 66 ± 44 against 184 ± 40 | measured: prices move as much, but the moves cancel out | the month is named after it ends; few months | a cure for flat months must work on coins that MOVE and go nowhere, not on quiet ones | `months.csv` |
| **Calm lasts 18 to 20 hours (middle one), 1 in 10 over 58 to 90; the older, the longer it goes on**: chance to end within 24 h 57 % when under 12 h old, 37 % at 4 to 7 days, 31 % after 7 days | 2022 to 2026, 1,300 to 1,800 spells a year | guess: part comes from the 30-day yardstick, which falls slowly | spells by coin; coins go calm together | no spring that tightens: waiting longer does not bring the move nearer | `spells.json` |
| **Its end can be seen a little, not its way**: a burst (an hour 3 times the usual) follows within 24 h 28 % of the time when few dollars trade for the coin, 42 % when many; link 0.08 to 0.15 every year. Depth, age, takers' side, BTC's state: nothing steady | 2022 to 2026 | guess: trading comes back before price does | the way: 37 to 56 % up by year; after the burst nothing goes on or comes back | knowing WHEN: cheaper orders, rest or not to rest; the price of an option | `way.md`, `burst.md` |
| **Bursts out of calm have hours**: 00-01 UTC 1.5 to 1.6 times their share, 13-15 UTC 1.5 to 1.8, Monday 1.7, Saturday 0.4; 19 to 29 a coin a year | 2022 to 2026 | guess: the daily close and the American opening | says nothing of the way | when not to leave a resting order in the book | `burst.md` |

## Why the bot catches in agitation (second part, asked by the study session; `look8.py`, `look9.py`)
**Because the market itself is easier there: an agitated market rises, and rises more when it already rose over 30 days. The bot is long and longer on the right days. It does not pick the right coins.**

| Before costs, bps a unit held a day (errors) | Calm 2022-26 | Agitated 2022-26 | Agitated 2018-21 |
|---|---|---|---|
| All | 8 (0.8) | 78 (5.0) | 180 (5.7) |
| Being long on average | -4 | 20 | 66 |
| **Being longer on days when these coins rise** | -1 (-0.1) | **44 (2.7)** | **88 (2.8)** |
| **Holding one coin of that state rather than another** | 3 (1.3) | **-1 (-0.2)** | **7 (1.4)** |
| Entries, exits and sizes changed in the day | 10 (1.4) | 14 (2.1) | 18 (2.0) |

The gain is on both sides and in all three bars, long after a fall (86) as after a rise (76). It is not a few coins (25 of 25 up; 5 best 30 %). It IS a few days: the best 5 % of days (61) make 116 % of it, the worst 5 % lose 60 %.

| A rule anyone could follow, midnight to midnight, bps before costs (errors) | Calm 2018-21, 2022-26 | Agitated 2018-21, 2022-26 |
|---|---|---|
| Long | -16 (-0.7), -19 (-1.6) | 99 (3.5), 37 (2.1) |
| **Long if up over 30 days** | 17 (0.6), -21 (-1.2) | **98 (3.1), 64 (2.9)** |
| Bought after a day's fall | -28 (-1.0), -34 (-2.2) | 191 (4.3), 55 (2.5) |
| With the last day | 12 (0.8), 16 (1.9) | -92 (-3.2), -17 (-1.2) |
| With the last 30 days, both sides | 31 (1.7), 4 (0.4) | 20 (0.8), 29 (2.3) |

"Long if up over 30 days" caught 15 % of the move in 2022-26, the bot 19 %. By year 2022 to 2026: -41, 92, 133, 19, 18; the bot had 73 in 2022, where its shorts made 140.

**On coins not used to find it** (the 25 most traded at the time less ours, about 14 a day, 2018-09 to 2021; an hour late):
| Long if up over 30 days | Net bps a dollar traded x traded a day, % of the account | Gain a day, bps | t | Link with the bot |
|---|---|---|---|---|
| Others 2018-21, agitated | 72 x 12.0 | 8.6 | 2.1 | 0.38 |
| Others 2018-21, calm | -4 x 12.2 | -0.7 | -0.2 | 0.18 |
| Ours 2022-26, agitated | 46 x 10.4 | 4.5 | 2.0 | 0.52 |
| Ours 2022-26, calm | -28 x 9.3 | -2.5 | -2.1 | 0.20 |

Same way in all three groups (ours 2018-21: 89 and 16 a dollar), as written before. It is a fact about the market, not a strategy: t 2, and half of it is the bot's own bet.

**The first hours.** The day on which the coin becomes agitated has the largest moves (483 bps); the bot then holds 0.051 a coin, against 0.087 after four days, and catches 14 %, then 13, 25, 12, 19, 27, 20 %: no order. That first day already gives 24 % of its whole gain. A unit bought an hour after agitation begins and kept 24 hours: 104 (2.7) in 2018-21, 24 (1.4) in 2022-26; 72 hours: 204 (4.0) and 48 (1.3). **Being in sooner is not shown to pay since 2022.**

**Likely bursts.** At calm hours when much is traded for the coin, or just before 00 and 13 UTC, my 12 signals say no more of the way than at other calm hours: 24 differences, the largest 1.2 errors. The signals of dig `rise` were not published yet: this table is ready for them (`look8.py moments`).

## Corrected on the way
- The brief ties calm to flat markets and calls it the bot's real enemy. Calm does pay nothing, but it holds 15 % of the money and costs almost nothing, and flat months are something else.
- The first form of the months table counted missing coins as days without a large move (2018-21 showed 8 to 11 % of large days; it is 19 to 25). Rerun.

## What was not done
No order book, news or options were read for the way out of calm. No checker has rebuilt these figures. The bot's strategies were chosen on all these years, so its level is flattered; only the differences between states are read.

## The questions this opens
1. **Moving and going nowhere:** in flat months agitated coins move as much and pay a quarter. What tells, during the month, that moves will cancel out? (12 months only: it needs days or weeks as the unit.)
2. **The state between since 2025:** 55 % of the money, from about 30 bps net to under 0. The longs lost it, about half with the market. What made the other half of their gain to 2024, and is it gone or only unlucky?
3. **Why does an agitated market that is up go on rising,** and what was different in 2022, 2025 and 2026? The bot's gain hangs on that one question.
4. **Is there anything in choosing the coin?** The bot gets nothing from it on 25 coins.

Why nothing here leaks: each state, last move and usual day is read at a close, the next move starts one bar later; "large day" and the kind of month use what follows, so they describe and are never a rule.
