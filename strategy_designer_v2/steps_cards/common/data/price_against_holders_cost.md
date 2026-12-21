# How far the price sits above what holders paid (market value against realised value)

(A data card, `../data_card.md`. Filled 2026-12-21 by session D; each measure dated, its rule written before it was
measured: `runs/d1221_data_cards/c17_network_use.py` (this card's), session D's `coinmetrics_revisions.py`
(2026-12-18). The five final coins: dates and counts only.)

| Element | What is known | How it was measured |
|---|---|---|
| **Business information** | The coin's market value (every coin at today's price) divided by its realised value (every coin at the price it last moved on its chain, roughly what holders paid): above 1, holders on average sit on a gain; below 1, on a loss. | the vendor's definition (Coin Metrics' MVRV, `CapMVRVCur`), computed from the chain's records and a price |
| **Why it could matter** | Holders far in profit tend to sell (tops form when it is high); holders at a loss stop selling (bottoms form near 1 or below): a value signal set by something other than the price's own path. | (the reasoning; no measure) |
| **Scope** | One value per coin and per day. | |
| **Coin coverage** | **15 coins** in the free tier: BTC, LTC, DOGE, XRP, ETH, BCH, ADA, ALGO, CRV, DOT, AAVE, LDO (final XLM, LINK, UNI); none for ATOM, AVAX, FIL, GRT, INJ, NEAR, TRX (final SOL, SHIB). | N1 (2026-12-21) |
| **Time coverage** | BTC from 2010-07-18, LTC 2013-04, DOGE 2014-01, XRP 2014-08, ETH 2015-08, BCH 2017-08, ADA 2017-12, ALGO 2019-06, CRV 2020-08, AAVE 2020-10, LDO 2021-09 (final XLM 2015-09, LINK 2017-09, UNI 2020-09), to 2026-12-19/20; **DOT only 2020-08-20 to 2022-06-03**. Choose years whole on BTC, LTC, DOGE, XRP, ETH. | N1 (rule: the first and last day served) |
| **History source** | **Coin Metrics' free API** (community tier; free, no key; non-commercial terms). From the raw chain (each output's price when created): possible for BTC, LTC, BCH, DOGE with Blockchair's transaction dumps, at 10 kB/s: not practical, not tried. | read 2026-12-21 |
| **Live source** | Coin Metrics, daily. | |
| **Frequency** | One value per day. | |
| **Refresh time** | About 26 hours after the day starts (Coin Metrics' status time for its daily network values, 2026-12-18). Not probed for this metric. | session D (2026-12-18) |
| **Revisions** | **Short-term none** (1 of 973 Coin Metrics values changed in 5 hours, MVRV among them, 2026-12-18), **but recomputed history**: the vendor corrects past values without keeping versions, and the realised value depends on its price history and its method (both can be revised). **Not point in time as served.** | `coinmetrics_revisions.py` (2026-12-18) |
| **Stand-in** | Not used. | |
| **Quality** | No second source measured. | |
| **Why it can't leak** | Day D's value is read only after the vendor publishes it (D + 1, about 02:00 UTC). **But a history read today may hold corrections made later**: a strategy chosen on it may use what nobody knew then; usable for research only once its revisions are measured over months (record each day's value as fetched, from now on). | from the refresh time and the revisions above |
