# Information: what a strategy can read

(Shared definition. **Status: proposed 2026-12-09 (topic 72), for the operator's review; its catalogue built as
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
derivatives, on-chain, sentiment and news, macro and other markets, calendar). For each kind and each coin, it is
available when its history exists in the data the backtest reads, and readable when a component can turn it into a
forecast at a bar's close.** And **compared with** (`idea_category.md`, question 3): a strategy reads its own coin
only, or other assets at the same time.

## The catalogue (one table, rebuilt by code)
One row per kind x coin: `available` (yes / no), `from` and `to` (the history's first and last day), `bar`, `source`
(the file), `readable` (the components that read it: `idea_category_components.csv`), and one row for "other assets
at the same time": whether a strategy can read them (today: no; `idea_definition.md`). The catalogue changes nothing.

## Adding a source (the one standard way)
1. A hypothesis whose test needs a kind not available is set `untestable`, with an **information request**: the kind,
   the coins, the history needed (from when: the choose part must be covered), and the hypothesis it would test.
2. The operator decides. A new source is gathered apart from the backtest (topic 16), with its "why this cannot leak"
   note (CLAUDE.md), its history's start stated; then a component reads it, through the components step.
3. The catalogue is rebuilt; the hypothesis is reopened.

## What this definition does not do
It does not gather data, change the engine, or let a strategy read other coins: those are the operator's decisions
(shared code).
