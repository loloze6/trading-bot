# The rest of the market's moves (bitcoin's trend, how many coins rise)

(A data card, `../data_card.md`. Filled 2026-12-21 by session D; each measure dated, its rule written before it was
measured: `runs/d1221_data_cards/c25_market_moves.py` and `c02_trade_count.py` (this card's), session D's
`price_stand_in.py` (2026-12-18). The five final coins: dates and counts only.)

| Element | What is known | How it was measured |
|---|---|---|
| **Business information** | For one coin, what the other coins are doing at the same time: bitcoin's trend, the market's average move, how many coins rise against how many fall (breadth), how one coin moves against the others. | the coins' own prices and volumes, the same bars the bot trades on |
| **Why it could matter** | Most coins follow bitcoin and the market: a coin rising alone is different from a coin rising with everything; when breadth narrows the market weakens; a coin that lags its group may catch up or keep lagging (relative value). | (the reasoning; no measure) |
| **Scope** | For each coin, the others (the coins of the same run's list). | |
| **Coin coverage** | **24 of 24** (every live coin's own price bars). | C02 (2026-12-21) |
| **Time coverage** | Each coin from its first trade on our venue's spot market: BTC 2013-10, LTC 2013-10, ETH 2015-08, XLM 2017-01, XRP 2017-05, BCH 2017-08, ADA 2018-09, ATOM 2019-04, LINK 2019-09, DOGE 2019-12, ALGO 2020-01, TRX 2020-03, DOT 2020-08, CRV 2020-09, FIL, UNI 2020-10, AAVE, GRT 2020-12, SOL 2021-06, INJ 2021-08, SHIB 2021-11, AVAX 2021-12, LDO 2022-05, NEAR 2022-06. So the "rest of the market" in 2016-2021 is fewer coins in the early years (3 in 2016, 10 by 2019, 22 by 2021). Another venue's prices start earlier for 10 coins (below). | C02 (rule: the first bar per coin) |
| **History source** | **Kraken spot's downloadable candles** (OHLCVT files, free), the bot's own bars. Before a coin's Kraken listing: **Binance's spot archive** (`data.binance.vision`, free): TRX 21 months earlier, NEAR 20, AVAX 15, INJ 10, ALGO 7, ADA 5, DOGE 5 (final SOL 10, LINK 8, SHIB 7). | read 2026-12-17/18 |
| **Live source** | Kraken's candles, the same as the bot's own price bars. | |
| **Frequency** | Any bar size. | |
| **Refresh time** | A closed candle at once (the count of a candle final 7 s after its close: see "How many trades"). | C (2026-12-18) |
| **Revisions** | **None found:** the stored daily closes against Kraken's live daily candles, the last 696 days of 19 coins: **0 of 13,224 differ**. | C25 (rule: differ by more than 1e-6 of the close) |
| **Stand-in** | **Price carries** (a trader earns when two venues' prices differ): Binance's close against Kraken's, 7 coins measured from Kraken's first day: **median gap 0.06 % to 0.14 %, daily return correlation 0.992 to 0.9995**, close on 7 of 7. Volume and trade counts do not carry (each venue's own crowd). | `price_stand_in.py` (2026-12-18; rule: close when the median gap is below 0.5 % and the return correlation above 0.95) |
| **Quality** | The downloadable files equal the live candles (above). | |
| **Why it can't leak** | A coin's closed bar is known at its close; a strategy reading other coins reads their bars that closed at or before its own bar's close, never a later one. | from the refresh time above |
