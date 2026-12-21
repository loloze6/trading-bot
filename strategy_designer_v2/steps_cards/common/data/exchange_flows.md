# Coins moving to and from exchanges

(A data card, `../data_card.md`. Filled 2026-12-21 by session D; each measure dated, its rule written before it was
measured: `runs/d1221_data_cards/c19_exchange_flows.txt` (this card's catalog query: which coins and days the free tier
serves), session D's `coinmetrics_revisions.py` (2026-12-18), the map (2026-12-17).)

| Element | What is known | How it was measured |
|---|---|---|
| **Business information** | How many coins moved in a day from holders' own addresses to exchanges' addresses (inflow: coins brought to be sold), how many left exchanges (outflow: coins taken away to hold), and how many sit on exchanges. | the vendor's definition (Coin Metrics: `FlowInExNtv`, `FlowOutExNtv`, `SplyExNtv`), from the chain's transfers and its own list of which addresses belong to exchanges |
| **Why it could matter** | Large inflows are coins arriving to be sold (selling pressure ahead); outflows are holders withdrawing to keep; a falling supply on exchanges leaves less to sell. | (the reasoning; no measure) |
| **Scope** | One value per coin and per day. | |
| **Coin coverage** | **2 coins** in the free tier: BTC, ETH. | catalog query (2026-12-21) |
| **Time coverage** | BTC from 2011-04-24, ETH from 2015-07-30, to 2026-12-20. | catalog query (rule: the first and last day served) |
| **History source** | **Coin Metrics' free API** (community tier; free, no key). Others (Glassnode, CryptoQuant): a key or payment. | read 2026-12-21; the map (2026-12-17) |
| **Live source** | Coin Metrics, daily. | |
| **Frequency** | One value per day. | |
| **Refresh time** | About 26 hours after the day starts (the inflow's own status time: ETH's 2026-12-16 at 2026-12-17 01:54 UTC). | session D (2026-12-18) |
| **Revisions** | **Recomputed history:** the vendor's list of exchange addresses grows over time and past flows are recomputed with it (the map, 2026-12-17; the vendor's own release note on recomputing Ethereum flows from the first block); its free values are all "flash" (preliminary: 45 of 45 days of BTC and ETH inflows in 2026-12). Its point-in-time flows (addresses known at each date) exist in the paid tier only. Short-term: 0 of 88 inflow values changed in 5 hours (2026-12-18). | the map; `coinmetrics_revisions.py` (2026-12-18) |
| **Stand-in** | Not used. | |
| **Quality** | No second source (the free alternatives need a key). | |
| **Why it can't leak** | Day D's value is read only after its publication (D + 1, about 02:00 UTC). **But the history is recomputed with exchange addresses identified later**: as served, it holds knowledge nobody had then; **not point in time**: not usable for choosing a strategy unless each day's value is recorded as fetched, from now on. | from the refresh time and the revisions above |
