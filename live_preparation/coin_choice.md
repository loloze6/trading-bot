# Coin choice: which coins the live bot trades, and what the portfolio earns on them at the real account

Status: built 2026-12-07 (`strategy_designer_v2/steps_cards/runs/COIN_CHOICE_REPLAY_RUN.md`: the build, its proofs and
its first replay); the cut is the operator's decision. The live coins were decided without the ranking (the 24 tested
coins, `v8_24coins`, F4 done 2026-12-09; topic 71, "Why the coin ranking was not used", parked).  
Where: this card; its helper and files in `coin_choice/`. Unnumbered: it is not a stage of `00_plan.md`'s order but
the input of stage 3 (the bot's parameters: which coins, at which size), and can be run again for any portfolio
version (topic 69; next steps F4, F11, both done and removed from `topics/NEXT_STEPS.md` on 2026-12-09).  
Sources: topic 69 (`../strategy_designer_v2/steps_cards/topics/69_choosing-the-coins.md`: the words, the filters,
the ranking's formula, the decisions), `../strategy_designer_v2/steps_cards/common/sizing.md` (the multipliers, topic
66), `common/data_use.md` section 3 (the usable windows).

## Business objective, one question
**Which coins should the live bot trade, chosen by a rule rather than by hand, and what does the portfolio, unchanged,
earn on them at the real account, after rounding to the venue's units and after the costs of trading them?**

## Input
| Input | What | From |
|---|---|---|
| A portfolio version | its strategies and rule-5 weights | `orchestration/combine/portfolios/<version>/` |
| The candidate coins | every perpetual the venue lists, measured: order books, funding, daily closes, hourly coverage, step and price, the fee | `coin_choice/helper/measure.py` (public endpoints, no key) |
| The accounts | the amounts the operator considers (e.g. 100, 500 USD) | the operator |
| The cut sizes to read | the first N coins of the ranking to backtest (e.g. 12, 20, 25) | the operator |

## Output
One run folder (`steps_cards/runs/<name>/`, its run file `runs/<NAME>_RUN.md`): the ranking (`ranking.csv`,
`coins.csv`, `ranking.json`), the coins fetched (`prices.jsonl`), the backtest (`backtest.json`) and the new coins'
coin-days (`coin_days_tool_records.csv.gz`). The price files of new coins go to `trading-bot/local_data/` (with their
`coverage.yaml` ranges); the strategies' records on new coins to `coin_choice/records/` (git-ignored, kept between runs).

## What a coin choice is: the business definition
A **ranking** of the coins that pass the hard filters (topic 69), with, for a few first-N lists of it, the **live
backtest**: the version, unchanged, on those N coins, sized as the bot sizes them (`sizing.md`), rounded to the venue's
units at the account, after each coin's measured cost of trading. The operator reads the two together and decides the
cut. Nothing in it chooses a coin by its past profit (topic 69: that would fit the history).

## The rules (in this order)
1. **Hard filters** (topic 69): (1) the venue lists it as tradeable; (2) prices of the coin itself exist for the
   warm-up plus a year (962 + 365 days), from the source the **source rule** gives; (3) the venue's own hourly history
   covers the warm-up without a hole (only these coins are ranked); (4) the operator's exclusions by risk type
   (`ranking.EXCLUDED`).
2. **Source rule** (one rule, `ranking.source_rule`): a coin's prices come from the venue's futures when their history
   covers what the use needs; else from the longest history of the coin itself (Kraken spot, Binance spot); the source
   is named. Filter 2 needs the warm-up plus a year; a coin's backtest files need its whole history, so the futures
   are taken when they start within 90 days of the earliest source (the first 90 days are never used).
3. **Ranking** (topic 69, steps A and B): cost in Sharpe units = turnover x (half the book spread + slippage at 250
   USD + the fee) / volatility + funding paid / volatility; net = 1.3 − cost; the greedy order on
   Σ net / √(Σ correlations). Units are not a cut here.
4. **Records**: each strategy of the version on each coin of the lists, its plan unchanged, by step 9's runner
   (`common_record.backtest`: research windows, usable-window rule including the bar file, the plan's warm-up). Existing
   records are reused (step 9's, step 12's, this tool's).
5. **The portfolio of a list**: rule-5 weights; rule 6; the sizing factors measured on the list (coin factor on its
   own record, correlation factor, max drawdown factor at the accepted fall).
6. **Units at an account**: the coin's money = account / coins; units = round(allocation x money / (step x previous
   close)); the return scaled by rounded / unrounded allocation. Units per normal position are read per list (a
   reading, not a cut).
7. **Costs**: the engine's costs added back; then each coin's measured cost (taker fee + half the book spread + the
   slippage at the order size, the smallest measured size at or above the coin's typical order) charged on the rounded
   trades. Funding is not charged in the backtest (it is in the ranking's cost).
8. **References**: the version on its own coins (in-sample: its strategies were chosen there) and on the final test's
   coins (unseen), at the same accounts.

## The fields of a result (`backtest.json`, per list and account)
| Field | What it is for | Who uses it | Without it |
|---|---|---|---|
| columns (unrounded before costs; rounded before costs; after the fee; after measured costs; the engine's as recorded) | where the Sharpe goes, step by step | the operator, for the cut | the cost of trading cannot be told from the rounding's |
| factors (correlation, worst fall at the factors, max drawdown factor) | the list's own sizing | the bot's parameters (stage 3) | positions sized from another list (fault 1 of the replay) |
| held coin-days rounded to 0 | how often the account is too small for a coin | the operator | a coin traded on paper but not live |
| per year | the years a list loses | the operator | a weak recent period hidden in the average |
| per coin: Sharpe before and after costs, coin factor, units at a normal position, measured and engine cost | which coins carry the list, which cost most | the operator | — |

## Storage and naming
```
live_preparation/coin_choice.md         this card
live_preparation/coin_choice/helper/    measure.py (inputs), ranking.py, prices.py, backtest.py, coin_choice.py (the stages), test_coin_choice.py
live_preparation/coin_choice/records/   the strategies' records on coins with no step 9 or 12 record (git-ignored)
strategy_designer_v2/steps_cards/runs/<NAME>_RUN.md and runs/<name>/   a run: purpose and expected outcomes first, then the reading
```

## Quality criteria
- One rule for every coin: the same filters, the same source rule, the same cost formula, the same usable windows.
- Every number from a measured input or a record; every source named; nothing chosen by a backtest result.
- Resumable: a stage skips what exists.

## Who judges the output
The operator: the cut (how many coins, which account), from the ranking and the live backtest side by side.

## Done when
Built and replayed (2026-12-07): the five faults of `runs/F4_LIVE_BACKTEST_RUN.md` fixed at their rules, the replay's
reading in `runs/COIN_CHOICE_REPLAY_RUN.md`. **Untested:** `measure.py` was moved, not run (the replay used the
ranking's measured inputs of 2026-12-07); `prices.py`'s Kraken spot path ran on one coin (PAXG).

## Open
- The engine has no per-run slippage input; the measured costs are charged in the tool (rule 7). A proposal for the
  wrapper is in the replay's run file (shared code: the operator's go and a proof first).

## What this card does not do
Trade, change the version, choose the cut, or change `trading-bot/`.
