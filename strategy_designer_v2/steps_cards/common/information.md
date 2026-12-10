# Information: what a strategy can read

(Shared definition. **Status: in force 2026-12-10 (the operator: "Go for both"; proposed 2026-12-09, topic 72); its catalogue built as
`reasoning/information/`.** Notion E. It uses the eight kinds of information already defined in `idea_category.md`,
question 1, and question 3's "compared with".)

## Business objective, one question
**What can a strategy read today, on which coins and from when, and what would it need to read to test a hypothesis we
cannot test now?**
Why: on 2026-12-09 every reading on price data was exhausted (regime, exits, precursors) and the next aspect was other
information (funding, open positions, forced sales, other coins), but nothing said what exists, from when, or how a
source is added; a hypothesis needing it could only stop.

## What information is
**A kind of information is one of the eight of `idea_category.md` (price, volume, trades and the order book,
derivatives, on-chain, sentiment and news, macro and other markets, calendar). For each kind and each coin, five
questions say whether a strategy can use it:**
| Question | Field | Business meaning |
|---|---|---|
| Is its history there? | `available`, `from`, `to` | a file the backtest's data folder holds has values for the coin, from that day to that day |
| How fine is it? | `bar` (granularity) | the bar the values come in (1h, 4h, 8h, 1d): a strategy cannot decide more often than its information changes |
| Is it handed to a strategy? | `read_by_the_workflow` | the workflow's backtest passes it to a strategy (its venue, its feeds); on disk is not enough |
| Can a strategy turn it into a forecast? | `readable` | a component reads that kind (`idea_category_components.csv`) |
| Can the live bot get it? | `live` | the live bot fetches it today, from which source, how long after the bar's close (the table below) |
A kind is usable for trading only when all five say yes: a source with history but no live feed can be studied,
never traded. And **compared with** (`idea_category.md`, question 3): a strategy reads its own coin only, or other
assets at the same time.

## What the live bot reads (the `live` field's one source)
Copied from the live preparation (`live_preparation/02_market_data.md`); a kind not in this table is not fetched live.
| Kind | Source | Bar | Known after the bar's close |
|---|---|---|---|
| price | Kraken Futures hourly candles of the coin's perpetual (`PF_<COIN>USD`), built into 4h and 1d bars | 1h | about 2 seconds |
| volume | the same candles | 1h | about 2 seconds |
| calendar | the bot's clock (UTC) | any | at once |

## When a value is known (the "why this cannot leak" note)
Every source states when each value becomes known: the bar it belongs to, and the delay after that bar's close until
it is published (CLAUDE.md, no lookahead). A backtest uses a value only at the first bar close after it is known.
Example of the trap: a funding rate published minutes after the period it belongs to cannot be used at that period's
close. The same fact gives the `live` delay: one note answers both.

## The catalogue (one table, rebuilt by code)
One row per kind x coin with the five questions' fields, its `source` (the files), and one row for "other assets at
the same time": whether a strategy can read them (today: no; `idea_definition.md`). The catalogue changes nothing.

## Adding a source (the one standard way)
1. A hypothesis whose test needs a kind not available is set `untestable`, with an **information request**: the kind,
   the coins, the history needed (from when: the choose part must be covered), the granularity, the live source it
   would trade on, and the hypothesis it would test.
2. The operator decides. A new source is gathered apart from the backtest (topic 16), with its note of when a value is
   known (above), its history's start and its live source stated; then a component reads it, through the components step.
3. The catalogue is rebuilt (and this table, when the live bot fetches it); the hypothesis is reopened.

## What this definition does not do
It does not gather data, change the engine, or let a strategy read other coins: those are the operator's decisions
(shared code).
