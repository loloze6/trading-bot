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
| **The bot earns on large days begun in agitation**: 190 ± 40 bps before costs against -2 ± 38 when begun in calm. They make 64 of the 70 bps between the two states | 2022 to 2026; 2018-21: 395 ± 69 and 91 ± 103 | half measured: large days out of agitation go up 55 ± 3 % of the time and the bot is long 77 %; the rest of its choice is not explained | 2026: 99 only | judge a new strategy by which side it is on on large days | `large.csv`, `day.csv`, `ways.csv` |
| **Since 2025 the bot earns in agitation only**: between states 0 and -9 net, after 35, 16, 38; agitated 63 and 23 | 2025, 2026 | not known: its large days there pay 28 and 29 in place of 62 to 186 | errors 11 to 15 a year: a fall of that size could be partly luck | the state "between" holds 55 % of the money: the loss to explain is there, not in calm | `bot.csv`, `day.csv` |
| **What the state between lost since 2025 it lost on its longs**: 51 ± 11 bps before costs in 2022-24, 6 ± 14 since; shorts 17 ± 13 and 10 ± 17. In rising months (87 to 35) and falling ones (7 to -41) alike, in all three bars, on large days most (131 ± 28 to 16 ± 36) | 2022-24 beside 2025 to 2026-08 | half measured: the average coin-day in that state went from +11 to -10 bps, so the market explains about 21 of the 45 lost; the other 24 is a poorer choice of coin or day, inside the error | the cut at 2025 was chosen after seeing the years, so its 2.6 errors are flattered | size the longs by what the market itself gives; find what chose the good longs to 2024 | `between.csv`, `between.txt` |
| **A bet begun in calm is as good as another once calm ends**: 40 ± 12 bps before costs, 30 net, against 34 ± 7 and 22 for bets begun between. While calm lasts: 11 ± 9, -1.5 net | 2022 to 2026; 2018-21: 120 ± 37 after, 14 ± 26 during | measured: what counts is the state today, not the day of entry | the position of a bar on a coin stands for a bet | do not refuse the bets begun in calm; leaving out only their calm days gives about 0.04 bps of the account a day: nothing | `bets.csv`, `ticket.csv`, `factors.csv` |
| **Flat months are not calm**: calm 20 % of coin-days (22 in falling, 18 in rising months), average move a day 308 bps (359, 310), large days 20 % (21, 23). The bot earns 25 ± 20 before costs in agitation there, against 112 ± 22 in rising months | 12 flat months of 56 (average coin within 5 %); 2018-21: 6 months, 66 ± 44 against 184 ± 40 | measured: prices move as much, but the moves cancel out | the month is named after it ends; few months | a cure for flat months must work on coins that MOVE and go nowhere, not on quiet ones | `months.csv` |
| **Calm lasts 18 to 20 hours (middle one), 1 in 10 over 58 to 90; the older, the longer it goes on**: chance to end within 24 h 57 % when under 12 h old, 37 % at 4 to 7 days, 31 % after 7 days | 2022 to 2026, 1,300 to 1,800 spells a year | guess: part comes from the 30-day yardstick, which falls slowly | spells by coin; coins go calm together | no spring that tightens: waiting longer does not bring the move nearer | `spells.json` |
| **Its end can be seen a little, not its way**: a burst (an hour 3 times the usual) follows within 24 h 28 % of the time when few dollars trade for the coin, 42 % when many; link 0.08 to 0.15 every year. Depth, age, takers' side, BTC's state: nothing steady | 2022 to 2026 | guess: trading comes back before price does | the way: 37 to 56 % up by year; after the burst nothing goes on or comes back | knowing WHEN: cheaper orders, rest or not to rest; the price of an option | `way.md`, `burst.md` |
| **Bursts out of calm have hours**: 00-01 UTC 1.5 to 1.6 times their share, 13-15 UTC 1.5 to 1.8, Monday 1.7, Saturday 0.4; 19 to 29 a coin a year | 2022 to 2026 | guess: the daily close and the American opening | says nothing of the way | when not to leave a resting order in the book | `burst.md` |

## Corrected on the way
- The brief ties calm to flat markets and calls it the bot's real enemy. Calm does pay nothing, but it holds 15 % of the money and costs almost nothing, and flat months are something else.
- The first form of the months table counted missing coins as days without a large move (2018-21 showed 8 to 11 % of large days; it is 19 to 25). Rerun.

## What was not done
No order book, news or options were read for the way out of calm. No checker has rebuilt these figures. The bot's strategies were chosen on all these years, so its level is flattered; only the differences between states are read.

## The questions this opens
1. **Moving and going nowhere:** in flat months agitated coins move as much and pay a quarter. What tells, during the month, that moves will cancel out? (12 months only: it needs days or weeks as the unit.)
2. **The state between since 2025:** 55 % of the money, from about 30 bps net to under 0. The longs lost it, about half with the market. What made the other half of their gain to 2024, and is it gone or only unlucky?
3. **How is the bot right on large days out of agitation?** Being long explains part. If the rest is one simple thing, it can be bought more often, on more coins.

Why nothing here leaks: each state, last move and usual day is read at a close, the next move starts one bar later; "large day" and the kind of month use what follows, so they describe and are never a rule.
