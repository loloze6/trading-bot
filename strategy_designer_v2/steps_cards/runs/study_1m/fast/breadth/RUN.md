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
