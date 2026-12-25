# How many separate bets a day do coins, stocks and funds give? (Dig 21, part 1; asked by the study session, 25 December 2026, 22:50 Paris)
A count. No strategy, no signal.

# Written before any figure
**Why the square root.** Take a forecast with a link L to the next day's move of each of N things, always in the market, each bet at equal swing, its errors as alike from one thing to the next as the moves are (as in `prize/`, finding 90). Then the book's Sharpe before cost, a day, is
> L x N / square root of (the sum, over all pairs i and j, of link(i, j) squared) = **L x square root of K**, with **K = N x N / sum of link(i, j) squared** (each thing with itself counted, link 1).

**K is the number of separate bets of a day:** N things without a link give K = N; N copies of one thing give K = 1. It is the number of equal unlinked bets that would give this forecaster the same Sharpe.
**Two ways:**
- **Common move in:** K on the moves as they are: for one who bets each thing up or down.
- **Common move out:** each move less b times the average move of the list (b by thing, on the year): for one who buys some and sells others. Money counted on both sides, cost on each.

A third figure is shown for the eye, not used: *held all one way*, 1 / the average of all links: how many separate things one owns who buys the whole list.

**The noise, and its remedy.** With D days, two things without any link show a link of about 1 / square root of D by chance; squared and added over 500 x 500 pairs, it makes K far too LOW (K near D at most), not too high. (The brief says too high: that is true of other counts.) *Remedy:* the days of the year are cut in two halves at random; link(i, j) of one half is multiplied by link(i, j) of the other, instead of being squared: the noises of the two halves do not go together and leave on average nothing. 40 cuts, averaged.
**Proof asked first, on made-up days of known K:** 500 things x 250 days, 24 x 365, 100 x 365, with (1) no link, (2) one common move, (3) a common move and 11 groups, (4) the same with days of large and small swing shared by all and fat tails. **The estimator is accepted if its middle over 20 draws is within 10 % of the true K in every case, both ways;** else it is changed before any real day is read.

**Lists,** by calendar year, 2018 to 2026-08-31; a thing is in a year with 95 % of its days:
| | What | Prices |
|---|---|---|
| 24 coins | the live bot's | Binance spot, daily |
| 100 coins | the most traded over the 30 days before the year, dead ones in (then 95 % of days asked) | the same |
| 500 stocks | S&P 500 members of today; for 2018 also the members of January 2018 | Yahoo, closes with dividends |
| 26 funds | `elsewhere/run.py`'s list | the same |

**Survivors.** Today's members lived and grew. For links between moves it should matter little: *checked* by counting 2018 on the members of January 2018 too (Wikipedia's page as it stood then), those that can still be priced; how many cannot is said.
**The link needed for a Sharpe of 1 after cost,** a fresh forecast each day (finding 90's case):
> needed = link to pay + 1 / square root of (K x days in a year); link to pay = 1.128 x cost of a dollar traded / daily swing (of the move bet on: smaller with the common move out).

First check: on the 24 coins it must give finding 90's figures (hard years 0.061 own way, 0.060 coin against coin; within 0.01). Costs: coins ours; stocks and funds: 1, 3 and 5 bps a side, until the crowd session's part 2 gives its own. Also shown at a week held (cost a fifth as often, 52 bets a year).
**THE STOP RULE:** the 500 stocks give at least 5 times the K of coins. *Which K:* common move out, the use made of it in part 3; against **the larger of the two coin lists**; the middle of the nine years. The other way is shown and said.
**Expected.** Common move in: 24 coins 2, 100 coins 2.5, stocks 7 (3 in 2020, 12 in 2024), funds 6. Out: 24 coins 12, 100 coins 35, stocks 90, funds 9. Ratio 2.5 against the 100 coins, 7 against the 24. **So: the stop rule met against 24 coins, missed against 100.** Link needed, out: stocks at 3 bps 0.03, coins 0.06.
**Not said by a count:** whether any link exists. One who has none has none in 500 stocks.
**Why this can't leak:** moves of finished years, only counted. Nothing after 2026-08-31 is asked for.

# What came (25 December, 23:38 Paris; `count.py`, `read.py`, `tables/`)
**THE STOP RULE IS NOT MET. With the common move out, 500 stocks give 47 separate bets a day, 100 coins 58, our 24 coins 18: stocks are 0.8 of the larger coin list, 2.9 times ours; 5 was asked.** Coins look like one bet because they are held all one way; bought and sold against each other they are nearly as separate as stocks.

## The estimator, on made-up days of known count: ACCEPTED
24 cases (500 things x 250 days, 24 and 100 x 365; no link, one common move, 11 groups, shared swings and fat tails; common move in and out): found over true **0.956 to 1.028**. Without the remedy: 166 for 500 true, 104 for 174, 83 for 236. The noise makes this count too low, not too high (`tables/prove.csv`).

## Separate bets a day
| | 2018 | 2019 | 2020 | 2021 | **2022** | 2023 | 2024 | **2025** | **2026** | Middle |
|---|---|---|---|---|---|---|---|---|---|---|
| **Common move out** | | | | | | | | | | |
| 24 coins (listed then: 3, 8, 12, 22, then 23 or 24) | - | 6 | 8 | 18 | 19 | 20 | 18 | 17 | 18 | **18** |
| 100 coins (with a full year: 5, 17, 78, then 95 to 100) | 4 | 13 | 46 | 68 | 72 | 73 | 58 | 51 | 60 | **58** |
| **500 stocks** | 67 | 56 | 37 | 36 | 47 | 67 | 63 | 41 | 35 | **47** |
| 26 funds | 10 | 10 | 10 | 12 | 7 | 11 | 11 | 10 | 7 | **10** |
| **Common move in** | | | | | | | | | | |
| 24 coins | - | 2.0 | 2.1 | 3.3 | 1.9 | 3.0 | 2.9 | 1.8 | 2.3 | **2.2** |
| 100 coins | 1.6 | 2.2 | 3.6 | 4.1 | 2.4 | 4.0 | 3.1 | 2.1 | 4.4 | **3.1** |
| 500 stocks | 7.5 | 11.4 | 3.4 | 11.7 | 5.0 | 11.8 | 19.2 | 9.3 | 23.2 | **11.4** |
| 26 funds | 5.9 | 6.8 | 4.7 | 6.3 | 5.0 | 6.3 | 6.7 | 6.8 | 4.6 | **6.3** |

500 stocks over coins, middle year: out **0.8** (100 coins), 2.9 (24); in 4.4 and 4.6. **Under 5 each way, against each list.** The first years flatter stocks: few coins were listed; since 2021, out: 0.5 to 1.1 times the 100 coins.
- **For one who bets on direction** (common move in) stocks do give four to five times the bets: 11 against 2 or 3. It is the one place where the design session's idea holds, nearly to the mark.
- **Why stocks give so few of 500:** they move by sector too. *Seen after, decides nothing* (`after.py`): with the move of its sector out as well, 110 (75 to 186): 1.9 times the 100 coins, 6 times our 24. That is one more thing to sell against, and the moves left are 0.87 of the size. The rule was written on the common move alone, and against the larger coin list: it is still missed.

## The link needed for a Sharpe of 1 after cost, a fresh forecast each day (hard years 2022, 25, 26)
| | Cost, one way, bps | Common move in: a day; a week | Common move out: a day; a week |
|---|---|---|---|
| 24 coins | 8.5 to 14.8 | 0.065; 0.109 | 0.064; 0.052 |
| 100 coins | 8.6 to 15.4 (ours where known, the average of ours elsewhere: too low) | 0.054; 0.092 | 0.042; 0.031 |
| **500 stocks** at 1 bp | | 0.026; 0.048 | 0.016; 0.025 |
| **at 3 bps: 2,500 USD an order** (crowd session) | | 0.036; 0.053 | **0.028; 0.030** |
| **at 8.4 bps: 500 USD an order** | | 0.063; 0.065 | **0.061; 0.045** |
| at 15 bps: 250 USD an order | | 0.095; 0.080 | 0.101; 0.063 |
| 26 funds at 3 bps | | 0.047; 0.070 | 0.046; 0.061 |

- *First check:* the 24 coins give 0.065 and 0.064 where finding 90 gave 0.061 and 0.060 (25 coins, hourly file): inside the 0.01 allowed.
- **What makes stocks easier is the cost, not the count,** and only for large orders: at 2,500 USD the link needed is under half of our coins', at 500 USD it is the same, at 250 USD it is higher. At 2,500 USD, 100 lines are 250,000 USD.
- For memory, the largest links coin against coin measured here were 0.010 to 0.016 (finding 90). No link on stocks is measured by this count.

## Survivors
503 members today, 508 on 1 January 2018 (194 dated changes taken back, `Historical components of the S&P 500`, the crowd session's page), 373 in both. **71 of the 508 of 2018 have no price at Yahoo any more.** Counted in 2018: today's members (467) 67 out, 7.5 in; those of January 2018 that can be priced (427) 61 out, 7.6 in. **A tenth at most: it does not touch the answer.** The 71 are counted in neither.

## Against what I expected
Right: 100 coins above 24 by three; the rule missed against 100 coins; stocks at 3 bps need 0.03. Wrong: stocks 47 and not 90; so missed against our 24 coins too (2.9 and not 7); 100 coins 58 and not 35. The brief says this kind of count comes out too high by noise: here too low, and mended.
**Changed after the plan was committed:** coins without a cost of ours pay the average of ours and not the dearest (the first check asked for it: 0.072 and 0.077 with the dearest); closes corrected for splits, not for dividends (the site's request for many at once has no other; a day a quarter of about 0.4 %, nothing for a link).
**Limits:** links are read inside a year and change within it; the count is for one always in the market whose errors are as alike as the moves; the 100 coins ask for a whole year of prices, so those that died in the year are out.
**Sources:** Yahoo's public prices, Wikipedia's two pages, Binance's files; client "research-client". Wikipedia's data interface refused twice (too many requests) and was left alone; Yahoo refused often, asked again at 12 seconds. One small public list (today's members) was read once from another GitHub repository before I saw that they are out of bounds here: not used.

## The checker's points, put to the count (read after it was pushed; 23:40 Paris; `attack.py`, `tables/attack.json`)
The checker, on made-up data of its own and without having seen this, proposed the same count and the same remedy. What could still have moved the answer, 2021 to 2026 put together:
| 500 stocks over | 24 coins, out; in | 100 coins, out; in |
|---|---|---|
| As counted (error, months left out in turn) | 2.5 (0.2); 4.2 (0.5) | 0.7 (0.1); 3.3 (0.4) |
| Each move over its own swing of 60 days, capped at 3 | 2.3; 4.6 | 0.7; 3.6 |
| Without the 5 % of days of largest common move | 2.5; 4.8 | 0.7; 3.4 |
| **Moves of 5 days** (closing hours) | 2.7; 4.5 | 0.9; 3.7 |

**Under 5 everywhere.** One share class a company here (Alphabet, Fox and News Corp had two). Stock moves over 30 %: 118; none looks like a split left in: the seven largest are events (for instance KDP -82 % on 2018-07-10, a merger's special payment; Moderna +177 % on 2026-08-19, cause not looked at). The names counted, by year: `tables/names_by_year.csv.gz`.
**A trap found on the way:** at five days the 100 coins first fell from 63 to 11. LUNA collapsed in May 2022 and its name was given on the 31st to a new coin: a "move" of 177,000 times. Capped as the daily moves are (-50, +100 %), 54. The daily count never had it.
**Still true, and not answered by a count:** it counts separate moves, not separate forecasts; "needed" is not "available". The stocks are today's members, not each year's 500 largest.

## Facts for the register
| Fact | Size and error | Years, things | Why | Where it stops | What it can serve | File |
|---|---|---|---|---|---|---|
| **500 stocks give no more separate bets than 100 coins, once the common move is out** | 47 against 58 a day (24 coins 18, 26 funds 10) | 2018 to 2026-08; estimator proved within 5 % | stocks move by sector too | sector out as well: 110 | breadth is no reason to leave coins | `breadth/tables/counts.csv` |
| **For bets on direction, coins are 2 to 3 separate bets a day, stocks 11** | 24 coins 2.2 (1.8 to 3.3); stocks 3.4 to 23 | the same | the common move is 0.5 to 0.7 of the links in coins, 0.1 to 0.5 in stocks | 2020: stocks 3.4 | why the bot is one bet a day | the same |
| **Stocks ask half the link of coins only from about 2,500 USD an order** | 0.028 at 3 bps, 0.061 at 8.4, 0.101 at 15; our coins 0.064 | hard years, held a day | the minimum fee | - | size of account before kind of market | `breadth/tables/needed.csv` |

## Next question
By the brief, dig 21 stops here. **What it leaves: 100 coins, bought and sold against each other, give three times our separate bets (58 against 18) and would need a link of 0.042 a day or 0.031 a week instead of 0.064 and 0.052.** Finding 53 says that the bot's daily strategies do not earn on more coins; it does not say it of coin against coin. Before anything: the real cost of those 76 other coins, both sides, at our size. If it is over about 20 bps the advantage is gone.
