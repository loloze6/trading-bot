# Liquidity near the price (order book depth, spread, cost to trade a size)

(A data card, `../data_card.md`. Filled 2026-12-21 by session D; each measure dated, its rule written before it was
measured: `runs/d1221_data_cards/c10_liquidity.py` (this card's), session D's search (2026-12-18). The five final
coins: dates and counts only.)

| Element | What is known | How it was measured |
|---|---|---|
| **Business information** | How much of a coin can be bought or sold close to the current price without moving it: the gap between the best price to buy and the best price to sell (the spread), the quantity resting within a small distance of the price (depth), and the price paid to trade a given size at once (slippage). | the exchange's own view of its order book (Kraken Futures analytics `orderbook`, `liquidity`, `slippage`, `spreads`) |
| **Why it could matter** | A thin book moves far on a modest order: moves are larger and faster; a book thinning before a move warns of it; it also sets the cost of the bot's own trades. | (the reasoning; no measure) |
| **Scope** | One value per coin and per period, on one market. | |
| **Coin coverage** | **Our perpetual: 24 of 24.** | L1 (2026-12-21) |
| **Time coverage** | **From 2023-05-31** to today on every coin, **0 days missing**. Every order event of our perpetual (placed, changed, cancelled; the book can be rebuilt from them) from 2022-03-23 in Kraken Futures' market history: not rebuilt, not measured. **None in the choose years 2016-2021.** | L1 (rule: the days missing between the first and last day) |
| **History source** | **Kraken Futures analytics** (free, no key; daily and hourly buckets); Kraken Futures' market history of order events (free, paged); cryptohftdata.com's full book from 2025-06-28 (free; internal use only); the operator's recorder of Kraken **spot**'s book (depth 10, 19 pairs, from 2026-07-27, on his host). Other venues: Binance's depth files from 2023-01; Tardis.dev the first day of each month only (free; other days paid). | read 2026-12-18 and 2026-12-21 |
| **Live source** | Kraken Futures analytics (hourly buckets) or its public order book (at once). | |
| **Frequency** | Hourly or daily buckets; **what moment of the bucket a value describes (a snapshot, an average) is not stated** by the venue: not measured. | |
| **Refresh time** | A closed bucket at once after it ends (as the venue's other analytics; not probed for this one). | not measured for this series |
| **Revisions** | **Not measured** (no stored copy to compare with). | |
| **Stand-in** | **Does not carry** (each venue's book is its own; no trader earns from a difference in depth itself). None used. | the rule (`data_card.md`, Stand-in) |
| **Quality** | **How deep each book is** (medians 2023-05 to 2026-12): the spread **0.002 % on BTC, 0.006 % on ETH**, 0.02 % to 0.08 % on most, **0.14 % to 0.18 % on ALGO, LDO, GRT**; the depth within 0.1 % of the best bid: **BTC $26 million, ETH $12 million**, XRP $3.1 million, DOGE $2.3 million, LTC $1.1 million, ADA, AVAX, DOT $0.5 to 0.75 million, the others $0.06 million (GRT) to $0.35 million. | L2 (rule: the median spread and the median depth within 0.1 % on the bid side, in dollars) |
| **Why it can't leak** | A closed bucket describes a past period; the bot reads closed buckets only. Until revisions are measured, a past day read today may differ from what was known then. | from the refresh time above |
