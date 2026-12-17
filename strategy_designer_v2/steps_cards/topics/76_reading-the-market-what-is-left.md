# Topic 76: reading the market, what is left after the layer

Status: open  
Where: the bot (`trading-bot/data/market.py`, the backtest's scoring) and steps 1 to 5 of the research  
Opened: 2026-12-17, by session 3 of the night (`runs/NIGHT_20261217_MARKET_LAYER_RUN.md`), from the market layer's
build and its trials

## Question
**Now that a strategy reads the market, what keeps an idea about the coin against the market from being tested as
what it is?**

## Seen
- The layer is built on branch `night20261217-market-layer` (the market's move, how many coins count, the coin's place
  among them; backtest and live; proven identical for strategies that do not read it).
- **A relative-value idea is tested as a bet on the coin.** The bot trades one coin; the market's own move stays in the
  coin's returns. The trial "a coin ahead of the market keeps its lead" (`market_trial_run`) was tested as "the coin
  rises when it led": step 5's slope was measured on the coin's return, not on its return against the market (t 1.20,
  3,419 cases). An idea right about the lead and wrong about the market's direction is judged wrong. Measured on the
  trial's own records (144 coin-windows, 16,804 bars with a forecast; indicative: no clustering): the forecast's
  correlation with the coin's next 5 days is +0.024; with the coin's next 5 days minus the market's, +0.040.
- **Another single coin's own bars are not readable** (BTC's trend for an altcoin, `idea_category.md`'s example of
  "macro and other markets"): the layer gives the market as a whole only.
- **Step 1 and the idea definition still refuse** a theory about coins compared with each other (`01_brief/helper/
  system_prompt.md` l. 3, `common/idea_definition.md` l. 8-9); wording proposed to the designer on 2026-12-17.
- Two pre-existing defects found on the way: `balances.USDT.free` and `postRebalance_balances.USDT.free` hold a run's
  final cash balance on every row of `bars.csv` and `portfolio_states.csv`; CLAUDE.md's cards test command stops at
  collection on `runs/reasoning_e2e/d1_test.py` and `premise_test.py` (scripts named like tests).

## Why it matters
Without a test on the coin's return against the market, the research cannot tell a real relative-value effect from
the market's direction, which is exactly what the portfolio lacks (it loses when the market falls).

## Options
| Option | Gain | Risk |
|---|---|---|
| A. Step 5 scores a relative-value idea on the coin's return minus the market's (the same verdict, another target) | the idea tested as written; no new trading | the book still trades the coin outright: step 6's pay mixes the market's move |
| B. The book trades the coin against the market (long the coin, short an equal value of the market's coins) | idea and book aligned | a new execution path (25 legs, or an index future Kraken does not list): large |
| C. Leave as is: the coin's own return | nothing to build | relative-value ideas judged on the wrong target |

Recommended: A first (one target in step 5, chosen by the idea's category "relative value between assets"), then
measure on the research run whether such ideas pay as a coin bet before deciding B.

## Decisions
| Date | Decision | By | Why | Rejected, and why |
|---|---|---|---|---|

## Status and next
Open for the operator's review of the night. Another coin's own bars: the same mechanism with one column per coin
(`data/feed_registry.py`, one entry per column), when a run shows the need.

## Links
`runs/NIGHT_20261217_MARKET_LAYER_RUN.md` (stages 6 and 7), `trading-bot/data/market.py`, `common/data_available.md`.
