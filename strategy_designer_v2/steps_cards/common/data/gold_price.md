# The price of gold

(A data card, `../data_card.md`. Filled 2026-12-21 by session D; each measure dated, its rule written before it was
measured: `runs/d1221_data_cards/c23_gold.py` (this card's), session C's `paxg_check.json` (2026-12-18).)

| Element | What is known | How it was measured |
|---|---|---|
| **Business information** | The dollar price of an ounce of gold, the classic safe haven, read here through a token backed by gold (one PAXG = one ounce held in a vault) traded on our venue. | the token's traded price on Kraken spot (the token tracks gold through redemption against the metal) |
| **Why it could matter** | Gold and bitcoin compete as stores of value: money fleeing to gold in a scare may leave crypto, or move to both against the dollar; a market-wide regime reading. | (the reasoning; no measure) |
| **Scope** | One value for the whole market. | |
| **Coin coverage** | All coins (market-wide). | |
| **Time coverage** | **Tokenised gold on Kraken from 2019-10-29** to 2026-11-26 (2,586 days), **0 days missing**, 14 days with fewer than 10 trades. Choose years: 2020-2021 (from late 2019). Gold's own price before 2019: **not reached** (below). | A1 (rule: the days missing between the first and last day; thin when fewer than 10 trades) |
| **History source** | **Kraken spot's downloadable candles** of PAXG/USD (free; the same files as the bot's own bars). **Gold itself: not measured: the LBMA's price files refused this host (403); FRED's gold series is discontinued; Yahoo refused (429).** | read 2026-12-18 (C) and 2026-12-21 |
| **Live source** | Kraken spot's public candles, at once. | |
| **Frequency** | Any bar size (a thin market: on hourly bars, 4,233 hours without a trade to 2026-11, C). | C |
| **Refresh time** | A closed candle at once (as the bot's own price candles; not probed for this pair). | |
| **Revisions** | Not measured for this pair (trades are final; the downloadable files and live candles agree on the coins measured: see "How many trades"). | |
| **Stand-in** | The token stands for gold: **how closely is not measured** (no free gold price reached). | |
| **Quality** | **Coinbase's PAXG** (the same token on another venue) against Kraken's: 568 common days from 2025-05-08, median gap **0.036 %**, 0 days beyond 2 % (C). **Bitfinex's XAUT** (another gold token) against Kraken's PAXG: 2,498 common days from 2020-01-24, median gap **0.39 %** (0.14 % in 2026 to 0.81 % in 2023), **2.2 % of days beyond 2 %**: not a close second source (each token's own market). | C's check (rule: median gap below 0.5 % and fewer than 1 % of days beyond 2 %); A2 (the same rule) |
| **Why it can't leak** | A candle's close is known when the candle closes; the bot reads closed candles only. | from the refresh time above |
