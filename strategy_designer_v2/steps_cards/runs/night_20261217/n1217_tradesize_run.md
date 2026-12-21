# Research run `n1217_tradesize_run`: trade count and average trade size (night of 2026-12-17)

## The need
Make the live trading (the portfolio and its coins) stronger: a higher yearly return at the accepted worst fall, on
years not used to choose.

## Purpose and expected outcomes (written before the launch, 2026-12-17)
The first research run on ideas reading the number of trades in a bar and the average trade size (volume over trades),
on the branch where session 4 made the `trade_count` feed readable (`AverageTradeSizeComponent`). Theme:
`night_20261217/themes/tradesize.theme.txt`; `--data-use 2`; budget 35 USD; no target box, no need.
Expected, one of:
- (a) at least one idea really reading the trade count is real and paying, unrelated to the held strategies;
- (b) ideas read it and some are real, but not paying or related to a held one;
- (c) nothing real;
- (d) the data layer fails: step 1 or 2 refuses, ideas do not read the count, or a step fails on the feed.
Compared with the night's other runs by finds per USD.


## Results (run stopped 2026-12-18 02:05 UTC: budget reached, 27.30 of 27.00 USD)
Stopped twice by the account's usage limit on the way (components step refused a call, exit 75: 2026-12-17 04:00 UTC and 2026-12-18 00:37 UTC); resumed each time with the same command, same brief.

### The brief (133_large-trades-persist-crowd-reverts), quoted
A coin's price move says more about what comes next when it is read through who made it. The same volume can come from a few large trades or from many small ones. The theory is this: a move made while the coin's average trade size rises well above its own past tends to continue over the following bars. A move made while the number of trades jumps and the average trade size shrinks tends to be partly given back.

The reason, which is mine and not measured here, is about who trades and how they trade. Larger trades are more likely to come from traders with capital, conviction or information: funds, desks and whales. Such traders cannot fill their whole order at once without moving the price against themselves, so they split it over many bars or days. When they are present, the pressure they put on the price is unfinished, and it keeps pushing the same way. A surge of small trades is the crowd reacting to a move it has just seen. That flow arrives in a burst, carries little information and runs out quickly. Liquidity providers absorb it at a discount and are paid when the price drifts back.

The price only gives the direction of the bet. The situation itself is read from the trade count and the average trade size, each against the coin's own history.

The theory is wrong if either of two things holds. Moves made on unusually large average trades may continue no more than moves made on unusually many small trades. Or the small-trade moves may not reverse more than ordinary moves.

### Counts
| | |
|---|---|
| Ideas in the table | 20 (14 reached step 3 plan and a backtest; 6 stopped at step 3 "missing-components") |
| Step 5 verdicts (14) | confirmed 4; inconclusive 5; no effect 4; mismatch 1 |
| Step 6 (14) | profitable enough 3; not profitable enough 11 |
| Real and paying | 3 ids, but 2 distinct books (see below) |
| Unseen-test / judge | none (no need set: "the run serves no need") |

### Real and paying (step 5 confirmed, step 6 profitable enough; all 1d, long, 12 research coins, no box)
| Id | One line | Common record folder 04_backtest/n1217_tradesize_run/common/backtests/ | Register key |
|---|---|---|---|
| 133-02.g2.d1_crowd-up-burst-keeps-rising | a 3-day rise made with trade count above its 30-day norm and average trade size below it keeps rising over 10 days | 133-02.g2.d1_crowd-up-burst-keeps-rising_1d | n1217_tradesize_run__133-02.g2.d1_crowd-up-burst-keeps-rising_1d |
| 133-02.g2.d2_crowd-up-burst-in-uptrend | same, only in a rising market | 133-02.g2.d2_crowd-up-burst-in-uptrend_1d | n1217_tradesize_run__133-02.g2.d2_crowd-up-burst-in-uptrend_1d |
| 133-02.g2.g1_rising-crowd-burst-rise-continues | same as d2, reworded (a 7.g line) | 133-02.g2.g1_rising-crowd-burst-rise-continues_1d | n1217_tradesize_run__133-02.g2.g1_rising-crowd-burst-rise-continues_1d |

Similarity check: g1 vs d2 share explained 1.00 (the same book, 0.0000 % left); d1 vs d2 0.50; d2's nearest other held book is a retest_learned_run range-expansion book (0.63); d1 and g1 against their relatives leave about 0 (t < 1). So 2 distinct strategies, d1 and d2, both partly explained by the other books.

### Components built
TradeCountRatioComponent (period 30) and SmallTradeBurstScaledReversalComponent (periods 30/30/30), both for 133-03; each build record shows "failed (exit 75)" (the model service refusal), so read their state in components/builds/ before relying on them. Not merged anywhere.

### USD by step (table, 19.70 USD for the 20 ideas; the rest of the 27.30 is step 1, step 2, discovery briefs and components)
step 3 plan 6.03; step 5 2.88; step 7.g 5.09; 7.b 3.01; 7.c 2.12; 7.d 0.56; steps 4, 6, charts, common record, portfolio update, similarity check 0.00.

### Failures and ideas cut by the stops
- 6 ideas stopped at step 3 for missing components: 133-01.c1, c2, c3, 133-02.g1, 133-02.g2.g2.g1, 133-02.g2.g2.g2.
- The 133-02.g2.g1 step 7.g found "no ideas: the backtest record passed to this step was empty (0 coins, 0 windows, no columns)": a defect to look at (its record folder was written after its verdict).
- Budget stop: 23 candidate ideas left unrun (queue.md), among them 133-03.g2, 133-03.b2.b1.b1, 133-03.g1.b1.b1, and discoveries 134-01, 134-02, 135-01, 136-01 to 136-04.
- The loop's discoveries wrote briefs 134, 135, 136 (it did not write a second brief for the theme).

### Reading (five lines)
1. Outcome (a) in a narrow form: the paying idea is the opposite of the brief's theory: a rise on many small trades continues (crowd), while large-trade moves (133-01, 133-02) show no effect.
2. Only 2 distinct paying books (d1, d2), both long-only, both on the same crowd-burst signal; the third id is a copy of d2.
3. The "small-trade moves revert" half (133-03 and its 8 descendants) gave 5 inconclusive and 3 no-effect, none paying: the line is spent.
4. 2 of 3 paying books share 50 to 63 % with other held books; the new value is the crowd-burst signal, not new return, until the portfolio step says otherwise.
5. Cost: 27.30 USD for 2 distinct paying books; the run served no need, so none was judged for the portfolio.
