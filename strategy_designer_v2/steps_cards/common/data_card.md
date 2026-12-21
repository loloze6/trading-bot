# A data card: one business information a strategy could read

(Shared definition, `../HOW_WE_DESIGN_A_CARD.md`; a definitions card: its shape is the elements of a data card, each
with its business definition. Written 2026-12-19 by the designer, agreed by the operator 2026-12-20 ("ok"), from his
review of the night of 2026-12-18: "we need to sit on each and every of them. Starting by defining standard card
documenting a new data: business definition, way of retrieval, quality, etc.. For exemple wikipedia is not a data but a
source, we need to be clear on which business information we have for each "data"." and "Coverage coin and time are two
different characteristics. Sources history and live also. Live should have other characteristics as retrieval time
(refresh time) in a sense, as well as frequency - time to be linked to why it cant' leak. Artifacts component : no as
it will evolve. Make sure that each card element has its own business definition".)

## Business objective, one question
**For one piece of market information a strategy could read, what is it, where does it come from in the past and
live, for which coins and years, how good is it, and from what moment may the bot read each value?**

Why one card per business information, not per source: the strategy reads a meaning ("public attention to a coin"),
not a website ("Wikipedia"). One information can have several sources (history from one, live from another, a
stand-in before our venue existed); the card holds them all, so the choice of source is visible and can change without
changing what the strategy reads.

## Where the cards live
One card per business information, `common/data/<name>.md`, filled from this template. The list of candidates and
their order is `common/data_map.md`. The mechanism that brings any information into the bot (one standard way, the
same declarations for every series) is a separate topic: a card says what the information is; it does not describe the
code that reads it, which evolves (the operator: "Artifacts component : no as it will evolve").

## The elements

| Element | Business definition | Example (funding) |
|---|---|---|
| **Business information** | what the value tells about the market, in plain words, without naming a source | what holders of long positions pay holders of short positions to keep the perpetual's price near the coin's spot price |
| **Why it could matter** | who acts on this information, and why the coin's price would follow | a crowded, leveraged side pays to stay in; when it unwinds, the price moves against it |
| **Scope** | one value per coin, or one value for the whole market | one per coin |
| **Coin coverage** | which of our coins have it | 24 of 24 live coins |
| **Time coverage** | from which date the history exists, and its gaps | from 2020-01 through a stand-in; our venue's own from 2025-12 |
| **History source** | where the past values come from, how they are retrieved, and that they are free | Kraken's own history (one rolling year); before it, Binance's archive |
| **Live source** | where each new value comes from while the bot trades | Kraken Futures, the same call as its history |
| **Frequency** | how often a new value exists | every hour |
| **Refresh time** | how long after its period ends a value can be read live | at the hour (H:00:00) |
| **Revisions** | whether a value already published is changed later, and how that is known | not revised (0 of 166,229 hours) |
| **Stand-in** | when history comes from another venue or source than live: whether it carries (a trader earns if the two disagree) and how closely it matches, coin by coin | Binance for Kraken: good on 15 coins, poor on 10 |
| **Quality** | the checks made, with their rule written before measuring, and their results | gaps, outliers, agreement with a second source |
| **Why it can't leak** | from the frequency and the refresh time: the bot reads a value only from the moment it was published, never at the start of the period it describes | a funding hour is read at its end, H:00:00 |

## How a card is filled
- Each element is measured on real files, with the rule of the check written before the measure; an element not
  measured says "not measured", never a guess.
- An element that does not apply says why (a market-wide information has no coin coverage beyond "all").
- A card is dated; a measure that changes (a new stand-in check, a revision found) is added with its date, the old one
  kept.

## What it is not
- Not a source card: a source (Wikipedia, Binance, Kraken) appears inside the cards of the information it provides.
- Not a design of the bot's mechanism (how a series is joined to the bars, aggregated or carried): that topic is
  separate (`extra_series.md`, in this folder, D6 in its 4b; topic 77).
