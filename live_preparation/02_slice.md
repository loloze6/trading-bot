# The slice: how a portfolio's money is shared between coins and strategies

(Shared definition for stage 2, `02_bot_portfolio.md`; written 2026-12-03 with the operator. It describes the
research's own portfolio arithmetic, `strategy_designer_v2/steps_cards/orchestration/combine/card.md`, rules 5 and 6,
in the words the operator used (rule 5 as in the set "brief_order"; since 2026-12-20 the set in force is "distinct_bets":
Open, below); it changes no rule. It could move to `steps_cards/common/` on the operator's go.)

## Business objective, one question
**When one account trades several strategies on several coins, how much of the money does each strategy trade on
each coin, so that the account earns what the research's portfolio earned?**

## The words
| Word | Meaning | Example (account 10,000 USD, 25 coins) |
|---|---|---|
| **The coin's slice** | the money given to trading one coin: the account's value ÷ N, N the number of coins of the portfolio | BTC's slice: 10,000 ÷ 25 = 400 USD |
| **A strategy's weight** | the part of a coin's slice given to one strategy, the same on every coin it trades; set once when the portfolio is built (below) | weight 0.2: 0.2 × 400 = 80 USD of BTC's slice |
| **A strategy's part** | weight × the coin's slice: the money the strategy trades on that coin, exactly as its backtest traded its own money | 80 USD |
| **What a strategy invests** | how much of its part the strategy puts in the coin, decided at each of its bars by its own rules (forecast, sizing, band, holding): from nothing to 200 %, **bought (long)** or **sold short** | it invests 80 % of its 80 USD: it buys 64 USD of BTC |
| **The account's position on a coin** | what all the coin's strategies hold, added (a short counts negative): the exchange holds one position per coin | below |

## The weight: how the research sets it (rule 5), step by step
The research places each strategy in "boxes": a box is a market regime and a side (long or short). A strategy is in
every box where its backtests held a position on at least 10 % of its days in a position (rule 1). Then:
**weight = 1 ÷ the number of strategies in the strategy's fullest box.** Why: strategies sharing a box split that
box's money, so a box never holds more than one full strategy.

**Example: 3 regimes (agitated rising, agitated falling, choppy), so 3 × 2 sides = 6 boxes; 4 strategies.**
S1 trades everywhere, long and short; S2 agitated rising long; S3 agitated rising long and short; S4 agitated falling
short.

Step 1, the boxes and who is in each:
| | Long | Short |
|---|---|---|
| Agitated rising | box 1: S1, S2, S3 → **3** | box 2: S1, S3 → **2** |
| Agitated falling | box 3: S1 → **1** | box 4: S1, S4 → **2** |
| Choppy | box 5: S1 → **1** | box 6: S1 → **1** |

Step 2, each strategy's weight = 1 ÷ the count of its fullest box:
- S1: its boxes count 3, 2, 1, 2, 1, 1; the fullest is 3: **1/3**
- S2: box 1 only (3): **1/3**
- S3: boxes 1 and 2 (3 and 2): **1/3**
- S4: box 4 only (2): **1/2**

**The weight is fixed.** It is computed once and never changes while the portfolio trades: on an agitated rising day
and on an agitated falling day, the weights are the same (1/3, 1/3, 1/3, 1/2). What changes with the market is what
each strategy **invests**: each strategy's own rules put it in a position or out; S4 is mostly out on an agitated
rising day, S2 and S3 mostly out on an agitated falling day; a strategy that is out holds nothing, whatever its
weight.
- Two different "regimes" exist: the research's six regimes (rising, choppy, falling × calm, agitated: used **once**,
  to place strategies in boxes and set the weights) and each strategy's own filter (inside its config, used **at
  every bar**, to decide when it invests).
- Because strategies of different regimes are rarely in a position at the same time, a coin's weights add up to more
  than 1 (the example: 1.5; v8: 1.97). Measured on v8: the strategies' positions on a coin add up to more than the
  coin's slice on 0.06 % of coin-days (`portfolios/v8/measures.json`, `overlap_share`).
- v8's real weights (`portfolios/v8/portfolio.json`): 077-01 0.333 (its fullest box, choppy agitated long, holds 3);
  074-01 0.2 (falling calm short, 5); ten strategies 0.1 (falling calm long, 10).

**Confirmed twice (2026-12-03):** in the code, `combine.py` `choose` computes each weight once
(`1 / max(crowd[b] for b in boxes[k])`) and `per_coin` applies it on every day with no regime read (`update.py`
`measure` and `final_test.py` use the same function); in the data, v8 recomputed at its stored weights gives exactly
its recorded result (3,864 days, Sharpe 2.161, yearly 21.6 %, worst fall 6.57 %).

## One coin, several strategies
BTC's slice is 400 USD; three v8 strategies trade BTC (what they invest is an illustration):
| Strategy | Weight | Its part | What it invests now | What it holds |
|---|---|---|---|---|
| 077-01 | 0.333 | 133 USD | 60 %, bought | bought 80 USD of BTC |
| 074-01 | 0.2 | 80 USD | 50 %, sold short | sold short 40 USD of BTC |
| 001-01 | 0.1 | 40 USD | nothing | nothing |
| **The account's position on BTC** | | | | **bought 40 USD** (80 − 40) |

If BTC rises 2 %: 077-01 gains 1.60 USD, 074-01 loses 0.80, 001-01 nothing: +0.80 USD; the account's 40 USD bought
gains 0.80 USD too. This is rule 6: on a coin, each strategy's return × its weight, added. Holding the sum is holding
the strategies' backtests at once; and two strategies that partly cancel need one order, not two.

## Why each strategy keeps its own accounts
Each strategy decides as in its backtest, from **what it holds itself**. Example: its backtest refuses a change
smaller than 20 % of its part (the band, `risk/risk_manager.py`). 077-01 invests 60 %; if it now asks for 50 %, the
change is 10 %: no trade. To know it holds 60 %, it cannot ask the exchange: the exchange says "bought 40 USD of BTC",
the three strategies together. The same for its holding period ("hold 18 bars since my bet started") and its sizing.
So, for each strategy on each coin, the bot keeps the accounts its backtest keeps: its part, what it holds, its last
bet and for how long, run by the backtest's own code (the `live-kraken-futures` branch kept exactly this for its one
strategy: its "local book").

## Several coins
Each coin gets its slice and does the above. **Once a day (00:00 UTC) every slice is set back to the account's value
÷ N**: the research averages the coins' returns day by day (rule 6), which is the same as giving every coin its equal
share again each day. Between two resets, what a strategy holds moves with the price, as in its backtest.

## Open (sent to the research designer, 2026-12-03; not ruled)
The operator's remark: with 3 strategies in agitated rising long and a fourth trading in every box, rule 5 gives the
fourth 1/4 in every box, including the five where it is alone; three quarters of the coin's money then stay unused
there. A weight per box (1/4 in agitated rising long, 1 elsewhere) would use it. A research question (lookahead,
topic 53 option D, measured as a new version); the bot follows whatever weights the research fixes.

**Open (found 2026-12-21):** since 2026-12-20 the research's set of rules in force, "distinct_bets", sets rule 5's weight
by equal risk contribution (`combine.erc_weights`; `orchestration/combine/card.md`, "The rules, by version"), not by
the fullest box this card describes; the remark above is not ruled as such.

## What this card does not do
It does not set the weights (the research does) nor the coins or the account (stage 3).

## Decisions
| Date | Decision | By | Why |
|---|---|---|---|
| 2026-12-03 | The slice (account ÷ N per coin), the weight (a fixed part of the slice per strategy), each strategy deciding on its part as in its backtest, the account holding the sum per coin; this card | the operator | "Clear"; "create a dedicated card for the slice" (`02_bot_portfolio.md`, part D) |
