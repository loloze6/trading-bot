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
| **A flat stretch is chance**: over 5 to 20 days the average coin goes 0.95 to 1.05 of the distance that the same moves would go with ways drawn at random; one stretch says nothing good of the next (link -0.06 to -0.12) | 2018-21 and 2022-26 | measured | coin by coin 6 to 11 % LESS straight than chance | no use waiting for "a market that goes somewhere": it cannot be seen coming from its own path | `straight_level.csv`, `straight_lasts.csv` |
| **Busy markets go no further, they shake more**: after the busiest fifth against the quietest, the next 5 days move 60 % more and end 20 % further; less straight, 0.084 against 0.108 | 2022-26; 2018-21: 76 %, 35 %, 0.084 against 0.106 | measured beyond luck (both periods); why: guess, traders answer each other | nothing for a follower | a stop or a target set by swing is hit more by noise after busy days | `straight_goes.csv`, `straight_luck_*.csv`, `straight_fifths_*.csv` |
| **The bot needs a rise, not a direction**: in 10-day stretches -7 bps a unit held a day when the average coin falls straight, 119 when it rises straight (link 0.53, 7.5 errors); straightness alone 0.15 | 2022-26; 2018-21: 26 and 195, link 0.51 | measured | straight falls are its worst stretches, not flat ones | what is missing is a gain in straight FALLS | `straight_bot.csv` |
| **What stopped in 2025 is its choice of days**: 41 ± 10 bps a unit held a day to 7 ± 11; the coin held (0 to 3) and the inside of the day (7 to 12) did not change | 2022-24 beside 2025 to 2026-08; 51 in 2018-21 | half measured: the plain trend it follows turned from +0.33 to -0.31 bps of the account a day; the rest from 1.55 to 0.73 | 2.2 errors, and the cut was chosen after seeing the years | drop or shrink the plain trend part; keep the rest | `longs_parts.csv`, `longs_timing.csv` |
| **The daily strategies choose days as well as before**, once the plain trend is taken out: 1.03, 1.04, 1.20, 1.01, 0.76 bps of the account a day from 2022 to 2026 (0.96 ± 0.32 in 2018-21, 0.90 ± 0.34 since 2025). The hourly ones went from 0.37 ± 0.16 to -0.22 ± 0.29 | every period | not known what they read: ten plain things of the market and eight of the coin do not hold it | chosen on all these years: flattered, by how much is not measured; hourly change 1.8 errors | weight by bar; where to look for what the bot knows | `rest.csv` |
| **Since 2022, agitated rises go on when bitcoin led them and come back when the other coins did**: next 5 days 415 bps (16 of 20 up) against -186 (6 of 21); link 0.43 (5.0 errors), 0 of 1,000 slides as high | 2022-26, 41 stretches, same way each year (2024: both rose) | guess: money now enters by bitcoin | **not so in 2018-21: -44 against 232, link 0**; few stretches; other coins cannot judge it, only new days | the first thing that separates good rises from bad: a condition for any bet on a rise, to be judged once on days since 2026-09-01 | `others_btc.csv`, `others_btc_years.csv`, `others_btc_slide.json` |
| **The rise in agitation holds on 37 other coins in the hard years**: 96 bps a day (3.1 errors) between agitated and calm coins up over 30 days; ours 76 (2.8) | 2022-26; -6 in 2025 | measured: common to the market (11, 1.1, less the average coin) | same weeks as ours | the fact is not made by our choice of coins | `others_fact.csv` |
| **Nothing else known at the time tells which rises go on**: age, speed, alikeness, dollars, funding, open contracts, 20 market signals: 13 cells of 136 at 2 errors, luck 6, 95th 14 | 2018-21 and 2022-26 | measured | half of the weeks go down: 45 % up; the mean is made by few | do not look for it there again | `goon_differ.csv`, `goon_count.csv` |
| **Daily ideas choose days beyond the plain trend, failures as much as the bot's**: 500 ideas not in the bot, Sharpe before costs 2.41 (5.4 errors), 91 first ideas 1.86 (4.0) | 2022 to 2026-08; 2018-21: 1.30 (2.1), 1.60 (2.8) | measured: falls bought back in agitation, and weekend days; many small unlike bets | writers knew 2018 to 2025; trend taken out after seeing it fail: with it, first ideas net and late 0.58 (1.3) | keep many ideas with equal weights; choosing among them adds nothing (link -0.21 from one period to the next) | `hind.csv`, `hind_what.csv`, `vote.csv`, `vote_age.csv` |
| **Falls in agitation are to be bought soon since 2022**: an hour after a coin passes one usual day down, next 24 h 65 bps (3.1 errors; an account 90, 4.1); at the midnight after 30 (1.3) | 2022-26; 2018-21: 100 (2.4) and 144 (4.1) | not known; bets being closed do not explain it | **2026: -8**, deeper falls -73 and -99; before 22 bps of cost | the entry of any strategy that buys falls: hours, not days | `bounce_entry.csv` |
| **The bot's fall strategies see the days, not the coins**: 59 bps (2.3) the day after when they hold much, 9 when little; the coins they hold more do worse, -35 (-2.3). Of what they read only the share of coins that fell says the next day: link +0.10 (2.0) | 2022-26; 2018-21: +0.13 (2.1), coins +4 | measured | strategies written knowing these years | after a fall, one bet on the average coin may do as well as many on coins: to be tried | `bounce_sees.csv`, `bounce_reads.csv` |
| **Shared falls make a third of the fall family's gain on 5 % of days** | 2022-26: 29 %; 2018-21: 40 % | measured | `cells`' stricter state is not the same days | the rest comes from falls of a few coins: 58 % | `bounce_bot.csv` |
| **Saturday goes the way of the last 7 days**: link +0.14 (2.1), 32 bps before costs (1.9) | 2022-26; 2018-21: +0.22 (2.9), 87 (3.1); 2025: -56 | guess: fewer traders against the week's way | about 22 bps of cost; no other weekday repeats | what the weekend family lives on; a reason to hold a weekly bet over Saturday, not to open one | `bounce_week.csv` |
| **When two thirds of the coins fall together, the market comes back within the day: buy 1 to 4 hours after, not the next day**: kept 24 h, 130 bps (2.7 errors) an hour after, 16 (0.4) a day after; net 104 (2.2) | 2022-26, 105 falls; 2018-21, 64 falls: 314 (3.6), 32 (0.5), net 293 (3.3); above 0 before costs every year | not known why; common to all coins | 2024 net 28, 2026 net -4; worst -18.5 % after a day, -27 % on the way (2020: -48 %); level and hour chosen among 24, luck 3 in 100 | about 6.6 bps of an account a day, on 22 days a year: a part, not the whole | `curve.csv`, `curve2_two.csv`, `curve2_worst.csv` |
| **2026 is not told from bad luck for shared falls**: as few falls do as badly 17 times in 100; they were fewer and none came with stocks | 2026, 22 falls at a third, 10 at two thirds | - | few cases | do not drop the fact for 2026, nor trust it | `curve_broke.csv`, `curve2_stocks.csv` |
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

## What tells that moves will cancel out? (third part; `straight.py`, `straight2.py`)
**Nothing tells it well enough to use. A flat stretch is what chance makes of ordinary moves; and it is not flatness that hurts the bot, it is the lack of a rise.**
*Straight* = how far the price went over how much it moved, hour by hour, in stretches of 5, 10 and 20 days, one begun each day.

| Straightness over that of the same moves with their ways drawn at random | 2018-21: 5, 10, 20 days | 2022-26 |
|---|---|---|
| The average coin | 0.98, 1.00, 1.05: luck | 0.95, 0.95, 0.95: luck (6 to 23 draws of 100 below) |
| Coin by coin | 0.89, 0.90, 0.94 | 0.92, 0.92, 0.93: a little LESS straight than chance |

- **It does not last.** Link of a stretch with the next: average coin -0.06, -0.11, -0.12 in 2018-21 and -0.07, -0.07, -0.06 in 2022-26. If anything a straight stretch is followed by a less straight one.
- **What goes with it: noise before, less straight after.** After much swing (10 days over 90), agitation, or coins moving alike, the next 5 days are less straight: links -0.06 to -0.16, beyond luck in both periods. From the quietest fifth to the busiest, 0.108 to 0.084 (2022-26) and 0.106 to 0.084 (2018-21).
- **But the distance hardly changes:** the next 5 days end 688 bps away after the quietest fifth, 827 after the busiest, while the hourly moves add up to 6,037 and 9,633. Busy markets make 60 % more way to go 20 % further.
- **It gives nothing to a follower:** following the last stretch's way has no link that holds in both periods, whatever was known.
- 114 cells a period: 22 and 28 at 2 errors, 7 and 6 by luck (95th: 11 and 10). All those that hold in both speak of straightness, none of what following pays.

| The bot, bps a unit held a day before costs, 2022-26, stretches of 10 days | Fifth 1 | 2 | 3 | 4 | 5 | Link with its net gain |
|---|---|---|---|---|---|---|
| By straightness of the same stretch | 22 | 25 | 30 | 41 | 81 | +0.15 (2.6) |
| **By straight and UP, down to straight and DOWN** | **-7** | 3 | 18 | 51 | **119** | **+0.53 (7.5)** |
| By straightness of the stretch before | 29 | 33 | 41 | 48 | 50 | +0.07 (1.4) |
| By agitation before | 28 | 25 | 29 | 41 | 72 | +0.14 (2.5); 2018-21 +0.15 (2.5) |

So my "prices move and go nowhere" describes flat months, and does not explain the bot: with 5-day stretches the straight falls are its worst (-43), worse than the flat ones (27). Of all that is known before, only agitation tells its next gain, in both periods.

**Is agitation easier to read for anyone?** No, it only rises more. In agitation neither the coin's own last day nor the market's says the way of the next day: links by year 2022 to 2026 -0.03, -0.02, 0.00, -0.10, +0.08 and -0.03, -0.02, +0.01, -0.12, +0.09 (`way.md`).

## What chose the good longs to 2024? (fourth part; `longs.py`)
**The choice of days, and most of it is not a plain trend.** Before costs, bps a unit held a day:
| | 2018-21 | 2022-24 | 2025-26 | Change since 2025 |
|---|---|---|---|---|
| All | 91 ± 14 | 53 ± 9 | 21 ± 10 | -32 (2.3 errors) |
| **Longer on the right days** | 51 ± 14 | 41 ± 10 | **7 ± 11** | **-33 (2.2)** |
| Long on average | 21 | 5 | -2 | -7 |
| Coin held | 0 ± 3 | 0 ± 2 | 3 ± 3 | +4 (1.1) |
| Inside the day | 19 ± 6 | 7 ± 4 | 12 ± 6 | +5 (0.6) |

What the choice of days earns, in bps of the account a day, cut between ten plain things known the midnight before (the average coin's moves of 1 to 90 days, distance under its high, share of coins up, agitation, swing, how alike) and the rest:
| | 2018-21 | 2022 | 2023 | 2024 | 2025 | 2026 | 2022-24 | 2025-26 |
|---|---|---|---|---|---|---|---|---|
| All | 1.85 ± 0.52 | 1.74 | 1.46 | 2.02 | 0.31 | 0.58 | 1.88 ± 0.36 | 0.41 ± 0.50 |
| The ten | 0.56 ± 0.25 | 0.16 | 0.30 | 0.28 | **-0.55** | 0.04 | 0.33 ± 0.15 | **-0.31 ± 0.21** |
| **The rest** | 1.29 ± 0.41 | 1.58 | 1.17 | 1.74 | 0.86 | 0.54 | **1.55 ± 0.30** | 0.73 ± 0.44 |

The bot does follow the plain things: its net side goes with the closeness to the 30-day high (link 0.33, 0.46, 0.42 in the three periods), the share of coins up (0.27, 0.45, 0.41), the 7-day move (0.30, 0.37, 0.33). But those said nothing of the next day (links -0.05 to +0.05 in every period), and since 2025 they cost. What earned is the rest, four fifths of it to 2024. It halved since, which is inside the error (1.5).
**Caution:** the bot's strategies were chosen on all these years; part of "the rest" is that choice, and this table cannot tell how much.

### What is "the rest"? (`rest.py`)
**It sits in the DAILY strategies, and there it has not stopped.** Bps of the account a day earned by the choice of days:
| | 2018-21 | 2022 | 2023 | 2024 | 2025 | 2026 | 2025-26 |
|---|---|---|---|---|---|---|---|
| **Daily strategies, the rest** | 0.96 ± 0.32 | 1.03 | 1.04 | 1.20 | **1.01** | **0.76** | **0.90 ± 0.34** |
| Hourly strategies, the rest | 0.27 ± 0.24 | 0.55 | 0.11 | 0.34 | -0.15 | -0.32 | -0.22 ± 0.29 |
| 4-hour strategies, the rest | 0.08 ± 0.04 | -0.04 | 0.02 | 0.14 | -0.03 | 0.03 | -0.01 ± 0.05 |
| Daily strategies, the ten plain things | 0.49 ± 0.19 | 0.11 | 0.25 | 0.22 | -0.42 | -0.01 | -0.26 ± 0.17 |

So what 2025 took is the plain trend part (daily strategies mostly) and the hourly strategies. I expected the hourly ones to carry the rest by buying after falls: wrong on both (it earns after falls and after rises alike). Each coin's own plain things add nothing: what is left stays 1.44, 1.59, 0.59. What the daily strategies read that these things do not hold is not known.

## Which rises in agitation went on? (fifth part; `goon.py`, `others.py`, `btcslide.py`)
**Since 2022: those that bitcoin led. Those in which the other coins ran ahead of bitcoin came back. It was NOT so to 2021.**
A *hot* coin is agitated and up over 30 days. The question asked at the start of each stretch, and at each hot midnight.

**1. How few they are.** 190 weeks hold the 1,047 beginnings of 2022-26. Next 5 days: 48 % of coins and 45 % of weeks up, mean 93 bps (1.3 errors), 30 without the 3 best weeks. The gain is in rare large weeks. By year, every hot midnight, 5 days: -401, 350, 724, 60, -136; that is close to the year of the whole market.
At the beginning of a stretch agitation adds nothing in 2022-26 (93 bps against 116 for coins that turn up quietly); it did to 2021 (370 against 74). The gain is on the days after.

**2. What was known at the time.** 14 things of ours, 20 signals of `rise`, next 1 and 5 days, two readings: 188 cells. At 2 errors: 3 of 52 to 2021 (luck 2, 95th 8), 13 of 136 since (luck 6, 95th 14). **As a whole, luck; none passes the mark in both periods**, so the other coins were not asked. Age of the rise, how fast it came, how alike the coins moved, dollars traded, funding, open contracts, straightness: nothing that holds.

**3. The one that stands out: who led.** Bitcoin's 30-day move less the average coin's, on days when a quarter of our coins or more are hot; the average coin's next 5 days:
| | Hot stretches | Bitcoin ahead: next 5 days, up | Coins ahead | Link on hot days (errors) |
|---|---|---|---|---|
| 2022 | 5 | 339 bps, 2 of 2 | -255, 0 of 3 | too few days |
| 2023 | 13 | 403, 6 of 7 | -359, 1 of 6 | 0.40 (3.0) |
| 2024 | 9 | 222, 3 of 5 | 395, 3 of 4 | 0.51 (5.5) |
| 2025 | 7 | 567, 2 of 2 | -223, 2 of 5 | 0.43 (2.3) |
| 2026 | 7 | 641, 3 of 4 | -483, 0 of 3 | 0.62 (4.8) |
| **2022-26** | **41** | **415, 16 of 20** | **-186, 6 of 21** | **0.43 (5.0)** |
| **2018-21** | **46** | **-44, 11 of 23** | **232, 12 of 23** | **0.00 (0.0)** |

- Luck: the signal slid in time 1,000 times gave a link as high 0 times (99th of 100: 0.35). I had set 0.1 of 100 because 56 readings had been looked at.
- On all days, not only hot: 0.07 (3.1) at 1 day, 0.10 (2.1) at 5 days since 2022; 0.01 and 0.01 to 2021. **My mark asked both periods: it fails.** A fact of these years only.
- It fits the bad years: in 2022 and 2025, 8 of 12 hot stretches were led by the other coins. In 2026, 3 of 7.
- Why: a guess, not measured. New money may now come in by bitcoin, and a rise of the other coins alone may be the end of one. The funds of January 2024 do not explain it alone: 2023 shows it already.
- Against: 41 stretches; ahead and behind are cut at the middle of all of them, which is known only afterwards; other coins cannot judge a figure of the whole market. Only new days can.
- Two factors, roughly, one account long the average coin for 5 days after each start with bitcoin ahead: 20 stretches in 1,698 days: about 200 net bps a dollar traded x 2.4 % of the account a day = 5 bps a day. Large per dollar, rare.

**4. This morning's fact on 37 other coins, in years never read on them** (the most traded in December 2021 that are not ours, dead ones kept):
| Up over 30 days, bps a day (errors) | Calm | Agitated | Difference | 2022, 23, 24, 25, 26 |
|---|---|---|---|---|
| 37 others | -41 (-2.0) | 55 (2.4) | **96 (3.1)** | 15, 55, 228, -6, 48 |
| Ours | -14 (-0.9) | 61 (2.7) | 76 (2.8) | -40, 68, 162, 28, 50 |
**It holds**, by the mark written before. Same weeks as ours, so it judges the coins, not the years. Less the day's average coin 11 (1.1) is left on the others, 17 (2.0) on ours: it is the market's move.

**5. Hours when a burst is likely, with the 20 signals of `rise`:** 40 differences, the largest 1.3 errors: nothing more is said of the way then.

**6. Open contracts and the straightness of the next stretch** (the line that was missing): after they grew, the next stretch is a little straighter (average coin 0.10 at 5 days, 3.1 errors, 5 years of 5; 0.22 at 20 days), but following gains nothing (-0.03). From 2022 only.

## Does "the rest" exist without hindsight, and what is it? (sixth part; `hind.py`, `vote.py`, `age.py`)
**It is not made by choosing the strategies: all the daily ideas ever tried, failures in, share it. How large it truly is, these files cannot say. In plain words: buying falls back in agitated markets, and the days around the weekend.**
Each idea's net side at midnight, less the part that ten plain things of the market explain (fitted before 2022), times the average coin's day. Every idea weighs the same, by its swing before 2022. Yearly Sharpe before costs (t from weeks):

| Daily ideas | Number | 2018-21 | 2022-24 | 2025 to 2026-08 | 2022 to 2026-08 |
|---|---|---|---|---|---|
| All, no choice | 573 | 1.45 (2.3) | 2.75 (4.9) | 1.89 (2.6) | **2.49 (5.6)** |
| **Not in the bot (failures)** | 500 | 1.30 (2.1) | 2.59 (4.7) | 1.92 (2.5) | **2.41 (5.4)** |
| In the bot | 73 | 1.89 (3.2) | 2.92 (5.4) | 1.28 (2.1) | 2.21 (5.5) |
| Chosen on their gain before 2022 (t of 2) | 260 | 1.41 (2.3) | 2.39 (4.2) | 1.80 (2.3) | 2.25 (4.9) |
| **First ideas, no parent** | 91 | 1.60 (2.8) | 1.98 (3.3) | 1.61 (2.2) | **1.86 (4.0)** |
| Hourly ideas, all | 99 | 1.58 (2.5) | 2.09 (3.6) | 0.19 (0.2) | 1.57 (3.2) |

By the mark written before (chosen on the past, or all, t of 2): **it exists without choice.** 93 of 100 daily ideas are above 0. Slid in time 500 times, the same book gives 2.6 at the 99.8th of 100 against 5.6 seen. The bot's own choice of ideas added nothing here.

**What still flatters it, most important first**
1. **The writers had 2018 to 2025 in front of them** (`common/unseen_dates.md`). It is twice as strong in 2022-26 as in 2018-21, when ordinary effects lose half: a sign of it.
2. **I took the plain trend out after seeing that it failed in 2025.** With it, net and an hour late: 1.15 (t 2.6) for all ideas and **0.58 (1.3) for first ideas**, against 1.96 and 1.16 without.
3. Only 161 of 602 daily ideas reach 2026.
4. Does it grow with the research's age, as something learnt would? No: first ideas of the four quarters of briefs give 1.20, 1.62, 1.62, 1.18 in 2022-25. But the children of the first quarter give 2.56 against 1.20 for their parents: there, results were learnt.
5. A rule written by nobody (the ten things, the weekday, falls in agitation, fitted before 2022) gives 0.67 (1.5) in 2022-26, and explains little of the ideas' rest (link 0.23).

**All daily ideas as one vote** on the average of our coins, renewed at midnight, true costs, an hour late:
| | Net Sharpe 2018-21 | 2022 | 2023 | 2024 | 2025 | 2026 | 2022-26 | Net bps a dollar x traded a day, % | Link with the bot |
|---|---|---|---|---|---|---|---|---|---|
| Whole | 1.72 | 0.87 | 1.65 | 2.37 | -0.17 | 1.00 | 1.15 | 56 x 56 | 0.56 |
| Trend out | 0.92 | 1.52 | 2.01 | 2.98 | 1.95 | 1.03 | 1.96 | 77 x 65 | 0.48 |
| First ideas, trend out | 1.24 | 1.18 | 1.62 | 1.26 | 0.83 | 1.07 | 1.16 | 38 x 95 | 0.39 |
(Bps a dollar are before the hour's delay; the share traded is at an average position of 1.) Without its 5 % best days it loses (-1.10). Without its 3 best families of 126 it stays (1.82). One voice a family: 1.65.

**What it is, in the bot's own daily strategies** (bps of the account a day):
| | 2018-21 | 2022-24 | 2025-26 |
|---|---|---|---|
| All | 0.89 (2.6) | 1.09 (4.2) | 0.90 (2.6) |
| 32 strategies named after a bounce or a fall | 0.50 (2.2) | 0.29 (1.6) | **0.61 (2.4)** |
| 16 named after a weekday or the weekend | 0.39 (2.3) | **0.62 (3.7)** | 0.24 (1.3) |
| 27 others (volume, breakouts, chop, rest) | 0.00 | 0.18 | 0.05 |
| On days after agitation (highest third) | 1.52 (2.2) | 2.27 (3.2) | 1.65 (2.0) |
| After calm (lowest third) | -0.09 | 0.19 | 0.21 |

- **Many, and unlike each other:** 38 of 54 strategies above 0, then 40 of 54, then 19 of 28; middle link of two of them 0. The five best make 40 to 61 %.
- **No use choosing among them:** a strategy's rest in 2022-24 says nothing of its rest in 2025-26 (link -0.21).
- **Few days:** the best 5 % of days make more than all of it (122 to 171 %).
- The families are read from the ideas' names, by words I chose: rough.

## The bitcoin rule, frozen, and what it would take to judge it (seventh part; `frozen_bitcoin_leads.md`, `frozen_bitcoin.py`)
The rule was committed before any figure with its cut at 0. Its record on days already seen, net of true costs and funding, one unit in the average coin for 5 days:
| Net bps in 5 days (errors), up | Bitcoin leads | The others lead |
|---|---|---|
| **The rule, 2022 to 2026-08** | **474 (3.3), 15 of 18** | -184 (-1.3), 7 of 23 |
| The rule, 2018-21 | 64 (0.3), 12 of 22 | 269 (1.6), 17 of 30 |
| Companion: days NOT hot, 2022 to 2026-08 | 1 (0.0), 95 of 186 | -75 (-1.1), 60 of 137 |
| Companion, 2018-21 | 123 (1.3), 66 of 113 | 45 (0.4), 65 of 124 |

- **It is about agitation:** without the hot state bitcoin's lead gives nothing (1 bps).
- By year with bitcoin leading: 383, 567, 212, 581, 678 (2, 5, 5, 2, 4 stretches).
- **New days cannot judge it in useful time.** A stretch swings by 611 bps and there are 3.9 a year with bitcoin leading. To tell 200 bps from 0: **58 stretches, about 2041.** To tell the size seen (474), which is flattered: 11, about April 2029. The four months since September hold one or two.
- (2018-21 has 52 stretches here and 46 in the table before: that one dropped the days on which its swing could not be computed.)

**Does "the rest" hold more when bitcoin leads? No.** Yearly gain over swing, all daily ideas, 2022-26: 2.01 on days when bitcoin leads, 3.13 when the others do (difference -1.3 errors); the bot's own daily strategies 1.60 and 2.97 (-1.6). In 2018-21 the other way (0.9 and 2.8 errors). No sign that holds. They are two different things: what the rest earns does not need bitcoin's lead.

## Falls bought back, and the weekend (eighth part; `bounce.py`, `bounce2.py`; `frozen_vote.md` beside)
**The bot's fall strategies see one thing that says the next day: how many coins fall together. They do not see which coin. Since 2022 the return comes sooner: bought an hour after the fall it pays, at the next midnight hardly.** A *fall* = an agitated coin down over 24 hours; *shared* = two thirds of the coins or more; one day, one vote.

**1. Whose gain is it?** The fall family (29 daily strategies by name; 3 more held too few days and are counted with the others), before costs:
| Day after | Days | Its money | Its gain 2018-21 | Its gain 2022-26 | Bps a unit held, 2022-26 (errors) |
|---|---|---|---|---|---|
| a shared fall | 5 % | 9 % | 40 % | **29 %** | 90 (2.2) |
| a part of the coins (a tenth to two thirds) | 16 % | 22 % | 31 % | 36 % | 49 (2.0) |
| one or two coins | 21 % | 20 % | 2 % | 22 % | 33 (1.8) |
| no fall in agitation | 58 % | 49 % | 27 % | 12 % | 7 (0.6) |
So shared falls explain a third of it, not most.

**2. What do the strategies see that a plain rule does not?** Days, not coins.
- Among coins falling the same day, those it holds more do no better the next day: +4 (0.1) in 2018-21, **-35 (-2.3)** since.
- Days: when it holds much the falling coins give 59 bps (2.3), when it holds little 9 (0.3); in shared falls 165 (2.1) and -98 (-1.4). In 2018-21 the same way, less clear: 145 and 88.
- What it holds by: a close near the low of the day (link -0.48, -0.51), the depth (0.52, 0.45), dollars traded (0.40, 0.28), the share of coins that fell (0.39, 0.34), bitcoin falling less (0.28, 0.28). Of these nine things only **the share of coins that fell** says the next day in both periods: +0.13 (2.1) and +0.10 (2.0). Depth does not (0.08, -0.04).

**3. When to buy.** A coin passes one usual day down while agitated; kept 24 hours; before costs, bps (errors):
| | 2018-21, each hour one vote | 2022-26, each hour one vote | 2022-26, an account, 1/25 a buy | 2022, 23, 24, 25, 26 |
|---|---|---|---|---|
| **An hour after** | 100 (2.4) | **65 (3.1)** | **90 (4.1)** | 32, 89, 204, 99, **-8** |
| At the midnight after | 144 (4.1) | 30 (1.3) | 38 (1.5) | -56, 70, 140, 27, -24 |
Two or three usual days down: about the same (61 and 92 an hour after), and worse in 2026 (-73, -99). Cost in and out is about 22 bps. Two factors, rough: 20 to 35 net bps a dollar x 16 % of the account traded a day = 3 to 5 bps a day. Waiting orders UNDER the price (`limits/`) gave 19 a fill: they are filled inside the fall; this buys an hour after the line is passed. That this is the reason is a guess.

**4. How deep, how long, why** (bought at midnight, 2022-26 beside 2018-21)
- Shared falls: 32 (0.7) against 259 (3.5). `cells` finds +236 with a much stricter state, on 7 blocks of 3 days; mine has 77 days in 57 weeks. The two do not contradict each other, but **the plain shared fall no longer pays at midnight.**
- How long, shared: 1, 2, 3, 5, 10 days: 32, 69, 126 (1.7), 91, 402 (2.8); to 2021 best at 3 days (341, 2.9).
- Why: bets being closed do not explain it: open contracts cut that day 40 (1.7), not cut 27 (1.4); on deep falls 4 and 19. Funding under 0: 63 (2.1) against 5; to 2021 362 (2.1) against 206 (3.9): same way, funding known for few days then. Who led: bitcoin falling less 40, more 22; to 2021 87 and 177: no sign that holds.
- Weekday bought: none holds in both periods (since 2022 Thursday -89, -2.0).

**5. The weekend family: Saturday goes the way of the week.** Link of the last 7 days with Saturday's day: **+0.22 (2.9) in 2018-21, +0.14 (2.1) since**; one of 14 links a period, the only one that holds in both. In money, following it: 87 bps (3.1), then 32 (1.9): 80, 53, 57, -56, 22 by year. The cost in and out takes most of it now. The family earns there: 1.43 bps of the account each Saturday (2.3), beside 0.00 to 0.74 the other days. No other weekday repeats. Why: a guess, fewer traders to stand against the week's way.

**Withdrawn:** the two "entry" lines of `tables/bounce_falls.csv` (145 and 67 bps inside the fall). They shared a day's vote among the coins of the whole day, which is not known when buying. Point 3 counts it again without that.

## Could the bot hold the vote? (ninth part; `hold_vote.py`; the frozen file is untouched)
Yes. Orders netted by coin, true costs, funding, from 01:00 to 01:00 UTC; the book sized to a swing of 20 % a year on the days before 2022:
| 2022 to 2026-08 | Net Sharpe (t) | 2022, 23, 24, 25, 26 | Net bps a dollar x traded a day | Gain a day, bps of the account | Held |
|---|---|---|---|---|---|
| **The frozen vote**, one position in the average coin | 1.16 (2.6) | 0.88, 1.66, 2.38, -0.17, 1.00 | 50 x 10 % | 5.1 | 18 % |
| The same voices heard coin by coin | 1.30 (3.3) | 1.33, 1.06, 2.14, 0.53, 1.62 | 47 x 12 % | 5.9 | 32 % |

- Coin by coin is above 0 in all five years; the difference between the two is not tested. **The judge stays the frozen one:** this table came after.
- In dollars, 2024-25: an account of 538 USD trades 65 USD a day in 24 orders, the middle one 2 USD; 10,000 USD trades 1,211 a day, middle order 38. Kraken's smallest order in value is 0.01 USD, so 2 USD passes; but a coin's smallest STEP (0.0001 BTC is several dollars) is larger than some of these orders: not simulated.
- Against the compass: 5 bps a day is 0.05 % a day, a fortieth of the 2 % asked.
- It needs 573 ideas to be computed each night, on every coin of each: not built, not asked.
- The version with the trend out has its constants saved: `tables/frozen_vote_trend_out.csv` (each idea's coefficients) and `frozen_vote_plain_things.csv.gz` (the values the ranks are read against).

## Shared falls bought within hours (tenth part; `curve.py`, `curve2.py`, `min1.py`)
**When two thirds of the coins have fallen, buying one to four hours later and keeping a day has paid in both periods, after costs. A day later it is over. When fewer coins fall, little is left after costs.** A curve, not a rule.
*Line*: an agitated coin down more than one usual day over 24 hours, read every minute. *A fall* is counted once: the first minute the share of coins under their line reaches a level, none in the 24 hours before.

**1. The curve.** Kept 24 h from the buy, before costs, bps (errors), one fall one vote:
| Coins fallen | Falls | 1 min | 15 min | 1 h | 2 h | 4 h | 8 h | 24 h |
|---|---|---|---|---|---|---|---|---|
| 2022-26: one | 307 | 48 (1.8) | 44 | 35 (1.3) | 38 | 27 | 34 | 9 (0.3) |
| a tenth | 271 | 63 (2.4) | 56 | 66 (2.4) | 53 | 50 | 58 | 41 (1.5) |
| a third | 177 | 94 (2.3) | 89 | 75 (2.1) | 75 | 72 | 72 | 34 (1.0) |
| **two thirds** | 105 | 97 (2.0) | 92 | **130 (2.7)** | **125 (2.8)** | 107 (2.4) | 80 | **16 (0.4)** |
| 2018-21: a third | 105 | 83 (1.3) | 94 | 85 (1.4) | 75 | 62 | 125 | 102 (2.0) |
| **two thirds** | 64 | 199 (2.5) | 203 | **314 (3.6)** | 269 (3.6) | 318 (5.4) | 287 | **32 (0.5)** |

- No hurry within the hour: the first hour's wait costs nothing at two thirds. **By a day it is gone, in both periods:** the bot's daily strategies, at midnight, come on average half a day late.
- One hour after, by year: 2019 229, 2020 125, 2021 636; 2022 222, 2023 133, 2024 50, 2025 144, 2026 18: above 0 every year.
- It is the whole market: buying all coins alike gives the same (295 and 134).
- **A price one can have:** at Kraken's mark, 174 falls at a third or more, the gain is within 2.3 bps of Binance's at every delay.
- **Luck of choosing the best** level and delay (4 x 6, dates slid 300 times, on the average coin): the best cell is as high 0 times in 100 in 2018-21 and **3 in 100** in 2022-26.

**2. The two factors**, two thirds, an hour after, true costs and funding, one whole account a fall:
| | Falls | Net bps a fall (errors), up | Net bps a dollar x traded a day | Gain a day, bps | Without the 3 best |
|---|---|---|---|---|---|
| 2018-21 | 64 | 293 (3.3), 46 | 146 x 10.6 % | 15.5 | 221 |
| **2022-26** | 105 | **104 (2.2), 64** | 52 x 12.6 % | **6.6** | 68 |
By year net: 189, 104, 28, 125, **-4**. About 24 % a year of a whole account in 2022-26: 0.07 % a day, a thirtieth of the 2 % asked, with the money at work one day in 16.
Cheapest coins for their moves (at a third): 62 net (0.9) against 69 (2.0) for the others: **nothing to gain there**, the whole market moves.

**3. What broke in 2026?** Perhaps nothing.
- Fewer: 10 falls in 8 months, where 2022 to 2025 had 22, 25, 18, 30 a year. Shallower at a third: -4.4 % against -4.8 to -6.6.
- At a third, 22 falls with a mean of -3 bps: as few drawn from 2022-25 do as badly **17 times in 100**. Not told from luck.
- They go on more often: after 72 h -105 bps on average; 2025 was already -80; 2022 to 2024 -16, 220, 382. So in the hard years the bounce lasts a day and is then lost.
- Led by whom: bitcoin fell less than the coins in every year, 2026 no more than others (1.2 points against 1.7 to 2.9). No link with what follows.
- Stocks: in 2026 none of the 10 came on a day when the S&P 500 fell over 0.5 %. Falls with stocks came back more since 2022: 231 (2.3) on 19 falls, against 92 (1.6) on 67; to 2021 no such difference (253 and 295). Stocks' close can come after the buy: a description.

**4. The falls that went on.** Bought an hour after, a whole account in it:
| % of the account | 2018-21: middle, worst tenth, worst | 2022-26 |
|---|---|---|
| Lowest point within 24 h | -2.9, -10.9, **-48** | -2.1, -8.1, **-27** |
| Kept 24 h | 2.8, -2.8, -27 | 1.8, -3.8, -18.5 |
| Held to its end (the coins back over their price of a day before, or 10 days) | 1.4, -1.4, -24 | 1.3, -1.4, -6.8 |
| Lowest point within 10 days | -7, -26, -56 | -7, -23, -46 |
The worst: 12 March 2020 (-48 % on the way, -24 % at its end); 12 April 2024 (-18.5 % after a day); 4 July 2024 (-12 %). With twice the account borrowed, March 2020 ends it. Holding on to the end does not cost more than leaving after a day.

**Against it:** four levels and seven delays were seen before two thirds and one hour were named; 2024 and 2026 pay nothing after costs; the coins are today's 25; part of the bot already lives on the same falls (its fall family), so it is not a new bet by its whole size.

## Corrected on the way
- The brief ties calm to flat markets and calls it the bot's real enemy. Calm does pay nothing, but it holds 15 % of the money and costs almost nothing, and flat months are something else.
- The first form of the months table counted missing coins as days without a large move (2018-21 showed 8 to 11 % of large days; it is 19 to 25). Rerun.

## What was not done
No order book, news or options were read for the way out of calm. No checker has rebuilt these figures. The bot's strategies were chosen on all these years, so its level is flattered; only the differences between states are read.

## The questions this opens
1. **How large is the vote of all daily ideas on days no writer had seen?** Only new days say. The ideas are frozen; the vote needs their positions after 2026-08-31, days that `common/path_to_live.md` keeps for the final test: the operator's decision.
2. **The plain trend part since 2025:** the bot's net side still follows closeness to the 30-day high (link 0.42) and it now costs. Would the bot be better without it on coins and years not used to see it?
3. **Straight falls** are its worst stretches. What gains then?
4. **Who leads a rise:** did it change when bitcoin's funds came (January 2024), or before? 2022 and 2023 already show it, so perhaps not the funds. What else separates 2018-21?

Why nothing here leaks: each state, last move and usual day is read at a close, the next move starts one bar later; "large day" and the kind of month use what follows, so they describe and are never a rule.
