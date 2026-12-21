# The size of moves the options market expects (implied volatility)

(A data card, `../data_card.md`. Filled 2026-12-21 by session D; each measure dated, its rule written before it was
measured: `runs/d1221_data_cards/c24_implied_vol.py` (this card's), session C's `live_and_revision.py` (2026-12-18),
session D's search (2026-12-18).)

| Element | What is known | How it was measured |
|---|---|---|
| **Business information** | How large a move of bitcoin (or ether) the options market prices for the next 30 days, in percent a year: what traders pay for protection and for bets on big moves. | the exchange's own index (Deribit's DVOL, computed from its option prices, as the VIX is for US stocks) |
| **Why it could matter** | High expected volatility is fear or excitement priced in; it tends to revert, and it leads the size of moves; for a coin other than BTC and ETH, it is a market-wide reading. | (the reasoning; no measure) |
| **Scope** | One value for the whole market (bitcoin's and ether's index; read as market-wide for the other coins). | |
| **Coin coverage** | BTC and ETH (their own); **SOL only from 2022-05-04 to 2022-11-25**; no other of our coins has an index. Options on AVAX, TRX, XRP, SOL are listed today, without an index or free history. | V1 (2026-12-21); session D (2026-12-18) |
| **Time coverage** | **BTC and ETH from 2021-03-24** to today, **0 days missing**. Choose years: 2021 only (from late March). | V1 (rule: the days missing between the first and last day) |
| **History source** | **Deribit's public API** (`get_volatility_index_data`, free, no key; daily and finer candles). Option trades with their implied volatility (history.deribit.com): from 2024-11-21 only. Binance's own index: from 2023-06-20 (its archive). | read 2026-12-17/18 and 2026-12-21 |
| **Live source** | Deribit's API, at once (the index is computed every second). | |
| **Frequency** | Continuous; a daily (or hourly) candle's close. | |
| **Refresh time** | The daily candle is served while the day runs and closes at 00:00 UTC (the closed day at once after). | C (2026-12-18) |
| **Revisions** | **None found: 0 of 2,093 stored days** differ from a new call (2026-12-21; and 0 of 2,093 on 2026-12-18, C). | V2 (rule: differ by more than 1e-9) |
| **Stand-in** | Not used for BTC and ETH. **For the other coins**, bitcoin's index is read as the market's expected volatility (a market-wide reading, not the coin's own: not measured how well it stands for a coin's own expected move; no free index exists to compare with). Across option venues it should carry (a trader earns if two venues' option prices differ): Binance's index against Deribit's not measured. | |
| **Quality** | Two fetches agree (above); no second source measured. | |
| **Why it can't leak** | The bot reads a closed day's (or hour's) close only, never the candle still forming. No revision found. | from the refresh time and the revisions above |
