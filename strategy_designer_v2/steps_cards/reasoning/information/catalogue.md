# Information catalogue: what a strategy can read

(Written by `helper/catalogue.py` from the disk; card: `card.md`. Do not edit by hand.)

Data: `trading-bot/local_data`, 232 csv files, 48 coins. The workflow's venue: kraken, feeds dropped: none.

## By kind

| Kind | Coins on disk | Read by the workflow | From | Bars on disk | Files | Components that read it | Live (source, bar, known after the close) |
|---|---|---|---|---|---|---|---|
| price | 48 | 48 | 2013-10-06 | 1d, 1h, 4h | 134 | 172 | yes: Kraken Futures hourly candles of the coin's perpetual (`PF_<COIN>USD`), built into 4h and 1d bars, 1h, about 2 seconds |
| volume | 48 | 48 | 2013-10-06 | 1d, 1h, 4h | 182 | 35 | yes: the same candles, 1h, about 2 seconds |
| trades and the order book | 48 | 48 | 2017-08-17 | 1d | 48 | 2 | no |
| derivatives | 48 | 48 | 2020-01-01 | 1h, 8h | 50 | 3 | no |
| on-chain | 0 | 0 | - | - | 0 | 0 | no |
| sentiment and news | 0 | 0 | - | - | 0 | 2 | no |
| calendar | 48 | 48 | 2013-10-06 | 1d, 1h, 4h, 8h | 232 | 7 | yes: the bot's clock (UTC), any, at once |
| macro and other markets (other assets at the same time) | - | no | - | - | - | 3 | no |

**Other assets at the same time: no** (the engine runs one symbol per backtest and an idea is about one coin): `trading-bot/core/launcher.py:598` "Wire and run a single-symbol backtest"; `strategy_designer_v2/steps_cards/common/idea_definition.md:8` "is about one coin at a time".

## Kinds on disk beyond price, volume and calendar

| Kind | Coin | From | To | Bar | Source (venue) | Read by the workflow |
|---|---|---|---|---|---|---|
| trades and the order book | AAVE | 2020-10-15 | 2026-11-30 | 1d | `binance_AAVEUSDT_taker_1d.csv` (binance) | yes |
| trades and the order book | ADA | 2018-04-17 | 2026-11-30 | 1d | `binance_ADAUSDT_taker_1d.csv` (binance) | yes |
| trades and the order book | ALGO | 2019-06-22 | 2026-11-30 | 1d | `binance_ALGOUSDT_taker_1d.csv` (binance) | yes |
| trades and the order book | ALICE | 2021-03-15 | 2026-11-30 | 1d | `binance_ALICEUSDT_taker_1d.csv` (binance) | yes |
| trades and the order book | APT | 2022-10-19 | 2026-11-30 | 1d | `binance_APTUSDT_taker_1d.csv` (binance) | yes |
| trades and the order book | ARB | 2023-03-23 | 2026-11-30 | 1d | `binance_ARBUSDT_taker_1d.csv` (binance) | yes |
| trades and the order book | ATOM | 2019-04-29 | 2026-11-30 | 1d | `binance_ATOMUSDT_taker_1d.csv` (binance) | yes |
| trades and the order book | AVAX | 2020-09-22 | 2026-11-30 | 1d | `binance_AVAXUSDT_taker_1d.csv` (binance) | yes |
| trades and the order book | AXS | 2020-11-04 | 2026-11-30 | 1d | `binance_AXSUSDT_taker_1d.csv` (binance) | yes |
| trades and the order book | BAT | 2019-03-04 | 2026-11-30 | 1d | `binance_BATUSDT_taker_1d.csv` (binance) | yes |
| trades and the order book | BCH | 2019-11-28 | 2026-11-30 | 1d | `binance_BCHUSDT_taker_1d.csv` (binance) | yes |
| trades and the order book | BTC | 2017-08-17 | 2026-11-30 | 1d | `binance_BTCUSDT_taker_1d.csv` (binance) | yes |
| trades and the order book | CFX | 2021-03-29 | 2026-11-30 | 1d | `binance_CFXUSDT_taker_1d.csv` (binance) | yes |
| trades and the order book | COMP | 2020-06-25 | 2026-11-30 | 1d | `binance_COMPUSDT_taker_1d.csv` (binance) | yes |
| trades and the order book | CRV | 2020-08-15 | 2026-11-30 | 1d | `binance_CRVUSDT_taker_1d.csv` (binance) | yes |
| trades and the order book | DASH | 2019-03-28 | 2026-11-30 | 1d | `binance_DASHUSDT_taker_1d.csv` (binance) | yes |
| trades and the order book | DOGE | 2019-07-05 | 2026-11-30 | 1d | `binance_DOGEUSDT_taker_1d.csv` (binance) | yes |
| trades and the order book | DOT | 2020-08-18 | 2026-11-30 | 1d | `binance_DOTUSDT_taker_1d.csv` (binance) | yes |
| trades and the order book | ETC | 2018-06-12 | 2026-11-30 | 1d | `binance_ETCUSDT_taker_1d.csv` (binance) | yes |
| trades and the order book | ETH | 2017-08-17 | 2026-11-30 | 1d | `binance_ETHUSDT_taker_1d.csv` (binance) | yes |
| trades and the order book | FET | 2019-02-28 | 2026-11-30 | 1d | `binance_FETUSDT_taker_1d.csv` (binance) | yes |
| trades and the order book | FIL | 2020-10-15 | 2026-11-30 | 1d | `binance_FILUSDT_taker_1d.csv` (binance) | yes |
| trades and the order book | GRT | 2020-12-17 | 2026-11-30 | 1d | `binance_GRTUSDT_taker_1d.csv` (binance) | yes |
| trades and the order book | ICP | 2021-05-11 | 2026-11-30 | 1d | `binance_ICPUSDT_taker_1d.csv` (binance) | yes |
| trades and the order book | INJ | 2020-10-21 | 2026-11-30 | 1d | `binance_INJUSDT_taker_1d.csv` (binance) | yes |
| trades and the order book | LDO | 2022-05-09 | 2026-11-30 | 1d | `binance_LDOUSDT_taker_1d.csv` (binance) | yes |
| trades and the order book | LINK | 2019-01-16 | 2026-11-30 | 1d | `binance_LINKUSDT_taker_1d.csv` (binance) | yes |
| trades and the order book | LTC | 2017-12-13 | 2026-11-30 | 1d | `binance_LTCUSDT_taker_1d.csv` (binance) | yes |
| trades and the order book | NEAR | 2020-10-14 | 2026-11-30 | 1d | `binance_NEARUSDT_taker_1d.csv` (binance) | yes |
| trades and the order book | OCEAN | 2020-08-19 | 2024-07-01 | 1d | `binance_OCEANUSDT_taker_1d.csv` (binance) | yes |
| trades and the order book | ONDO | 2025-04-11 | 2026-11-30 | 1d | `binance_ONDOUSDT_taker_1d.csv` (binance) | yes |
| trades and the order book | PAXG | 2020-08-28 | 2026-11-30 | 1d | `binance_PAXGUSDT_taker_1d.csv` (binance) | yes |
| trades and the order book | PEPE | 2023-05-05 | 2026-11-30 | 1d | `binance_PEPEUSDT_taker_1d.csv` (binance) | yes |
| trades and the order book | QNT | 2021-07-29 | 2026-11-30 | 1d | `binance_QNTUSDT_taker_1d.csv` (binance) | yes |
| trades and the order book | SHIB | 2021-05-10 | 2026-11-30 | 1d | `binance_SHIBUSDT_taker_1d.csv` (binance) | yes |
| trades and the order book | SNX | 2020-07-09 | 2026-11-30 | 1d | `binance_SNXUSDT_taker_1d.csv` (binance) | yes |
| trades and the order book | SOL | 2020-08-11 | 2026-11-30 | 1d | `binance_SOLUSDT_taker_1d.csv` (binance) | yes |
| trades and the order book | STORJ | 2020-07-30 | 2026-09-03 | 1d | `binance_STORJUSDT_taker_1d.csv` (binance) | yes |
| trades and the order book | SUI | 2023-05-03 | 2026-11-30 | 1d | `binance_SUIUSDT_taker_1d.csv` (binance) | yes |
| trades and the order book | TAO | 2024-04-11 | 2026-11-30 | 1d | `binance_TAOUSDT_taker_1d.csv` (binance) | yes |
| trades and the order book | TRX | 2018-06-11 | 2026-11-30 | 1d | `binance_TRXUSDT_taker_1d.csv` (binance) | yes |
| trades and the order book | UNI | 2020-09-17 | 2026-11-30 | 1d | `binance_UNIUSDT_taker_1d.csv` (binance) | yes |
| trades and the order book | XLM | 2018-05-31 | 2026-11-30 | 1d | `binance_XLMUSDT_taker_1d.csv` (binance) | yes |
| trades and the order book | XMR | 2019-03-15 | 2024-02-20 | 1d | `binance_XMRUSDT_taker_1d.csv` (binance) | yes |
| trades and the order book | XRP | 2018-05-04 | 2026-11-30 | 1d | `binance_XRPUSDT_taker_1d.csv` (binance) | yes |
| trades and the order book | XTZ | 2019-09-24 | 2026-11-30 | 1d | `binance_XTZUSDT_taker_1d.csv` (binance) | yes |
| trades and the order book | YFI | 2020-08-10 | 2026-11-30 | 1d | `binance_YFIUSDT_taker_1d.csv` (binance) | yes |
| trades and the order book | ZEC | 2019-03-21 | 2026-11-30 | 1d | `binance_ZECUSDT_taker_1d.csv` (binance) | yes |
| derivatives | AAVE | 2020-10-16 | 2026-12-17 | 1h | `krakenfutures_AAVEUSD_funding_1h.csv` (krakenfutures) | yes |
| derivatives | ADA | 2020-01-19 | 2026-12-17 | 1h | `krakenfutures_ADAUSD_funding_1h.csv` (krakenfutures) | yes |
| derivatives | ALGO | 2020-06-01 | 2026-12-17 | 1h | `krakenfutures_ALGOUSD_funding_1h.csv` (krakenfutures) | yes |
| derivatives | ALICE | 2021-03-15 | 2026-12-17 | 1h | `krakenfutures_ALICEUSD_funding_1h.csv` (krakenfutures) | yes |
| derivatives | APT | 2022-10-18 | 2026-12-17 | 1h | `krakenfutures_APTUSD_funding_1h.csv` (krakenfutures) | yes |
| derivatives | ARB | 2023-03-23 | 2026-12-17 | 1h | `krakenfutures_ARBUSD_funding_1h.csv` (krakenfutures) | yes |
| derivatives | ATOM | 2020-02-06 | 2026-12-17 | 1h | `krakenfutures_ATOMUSD_funding_1h.csv` (krakenfutures) | yes |
| derivatives | AVAX | 2020-09-22 | 2026-12-17 | 1h, 8h | `AVAXUSDT_funding_8h.csv` (binance), `krakenfutures_AVAXUSD_funding_1h.csv` (krakenfutures) | yes |
| derivatives | AXS | 2020-11-20 | 2026-12-17 | 1h | `krakenfutures_AXSUSD_funding_1h.csv` (krakenfutures) | yes |
| derivatives | BAT | 2020-02-13 | 2026-12-17 | 1h | `krakenfutures_BATUSD_funding_1h.csv` (krakenfutures) | yes |
| derivatives | BCH | 2020-01-01 | 2026-12-17 | 1h | `krakenfutures_BCHUSD_funding_1h.csv` (krakenfutures) | yes |
| derivatives | BTC | 2020-01-01 | 2026-12-17 | 1h | `krakenfutures_BTCUSD_funding_1h.csv` (krakenfutures) | yes |
| derivatives | CFX | 2023-02-20 | 2026-12-17 | 1h | `krakenfutures_CFXUSD_funding_1h.csv` (krakenfutures) | yes |
| derivatives | COMP | 2020-06-30 | 2026-12-17 | 1h | `krakenfutures_COMPUSD_funding_1h.csv` (krakenfutures) | yes |
| derivatives | CRV | 2020-09-01 | 2026-12-17 | 1h | `krakenfutures_CRVUSD_funding_1h.csv` (krakenfutures) | yes |
| derivatives | DASH | 2020-02-04 | 2026-12-17 | 1h | `krakenfutures_DASHUSD_funding_1h.csv` (krakenfutures) | yes |
| derivatives | DOGE | 2020-07-10 | 2026-12-17 | 1h | `krakenfutures_DOGEUSD_funding_1h.csv` (krakenfutures) | yes |
| derivatives | DOT | 2020-08-20 | 2026-12-17 | 1h | `krakenfutures_DOTUSD_funding_1h.csv` (krakenfutures) | yes |
| derivatives | ETC | 2020-01-16 | 2026-12-17 | 1h | `krakenfutures_ETCUSD_funding_1h.csv` (krakenfutures) | yes |
| derivatives | ETH | 2020-01-01 | 2026-12-17 | 1h | `krakenfutures_ETHUSD_funding_1h.csv` (krakenfutures) | yes |
| derivatives | FET | 2023-01-16 | 2026-12-17 | 1h | `krakenfutures_FETUSD_funding_1h.csv` (krakenfutures) | yes |
| derivatives | FIL | 2020-10-16 | 2026-12-17 | 1h | `krakenfutures_FILUSD_funding_1h.csv` (krakenfutures) | yes |
| derivatives | GRT | 2020-12-19 | 2026-12-17 | 1h | `krakenfutures_GRTUSD_funding_1h.csv` (krakenfutures) | yes |
| derivatives | ICP | 2022-09-01 | 2026-12-17 | 1h | `krakenfutures_ICPUSD_funding_1h.csv` (krakenfutures) | yes |
| derivatives | INJ | 2022-08-16 | 2026-12-17 | 1h | `krakenfutures_INJUSD_funding_1h.csv` (krakenfutures) | yes |
| derivatives | LDO | 2022-09-22 | 2026-12-17 | 1h | `krakenfutures_LDOUSD_funding_1h.csv` (krakenfutures) | yes |
| derivatives | LINK | 2020-01-17 | 2026-12-17 | 1h | `krakenfutures_LINKUSD_funding_1h.csv` (krakenfutures) | yes |
| derivatives | LTC | 2020-01-09 | 2026-12-17 | 1h | `krakenfutures_LTCUSD_funding_1h.csv` (krakenfutures) | yes |
| derivatives | NEAR | 2020-10-14 | 2026-12-17 | 1h | `krakenfutures_NEARUSD_funding_1h.csv` (krakenfutures) | yes |
| derivatives | OCEAN | 2020-11-02 | 2025-06-19 | 1h | `krakenfutures_OCEANUSD_funding_1h.csv` (krakenfutures) | yes |
| derivatives | ONDO | 2024-01-20 | 2026-12-17 | 1h | `krakenfutures_ONDOUSD_funding_1h.csv` (krakenfutures) | yes |
| derivatives | PAXG | 2025-03-27 | 2026-12-17 | 1h | `krakenfutures_PAXGUSD_funding_1h.csv` (krakenfutures) | yes |
| derivatives | PEPE | 2023-05-05 | 2026-12-17 | 1h | `krakenfutures_PEPEUSD_funding_1h.csv` (krakenfutures) | yes |
| derivatives | QNT | 2022-10-20 | 2026-12-17 | 1h | `krakenfutures_QNTUSD_funding_1h.csv` (krakenfutures) | yes |
| derivatives | SHIB | 2021-05-10 | 2026-12-17 | 1h | `krakenfutures_SHIBUSD_funding_1h.csv` (krakenfutures) | yes |
| derivatives | SNX | 2020-08-14 | 2026-12-17 | 1h | `krakenfutures_SNXUSD_funding_1h.csv` (krakenfutures) | yes |
| derivatives | SOL | 2020-09-13 | 2026-12-17 | 1h, 8h | `SOLUSDT_funding_8h.csv` (binance), `krakenfutures_SOLUSD_funding_1h.csv` (krakenfutures) | yes |
| derivatives | STORJ | 2020-09-15 | 2026-08-26 | 1h | `krakenfutures_STORJUSD_funding_1h.csv` (krakenfutures) | yes |
| derivatives | SUI | 2023-05-03 | 2026-12-17 | 1h | `krakenfutures_SUIUSD_funding_1h.csv` (krakenfutures) | yes |
| derivatives | TAO | 2024-04-11 | 2026-12-17 | 1h | `krakenfutures_TAOUSD_funding_1h.csv` (krakenfutures) | yes |
| derivatives | TRX | 2020-01-15 | 2026-12-17 | 1h | `krakenfutures_TRXUSD_funding_1h.csv` (krakenfutures) | yes |
| derivatives | UNI | 2020-09-17 | 2026-12-17 | 1h | `krakenfutures_UNIUSD_funding_1h.csv` (krakenfutures) | yes |
| derivatives | XLM | 2020-01-19 | 2026-12-17 | 1h | `krakenfutures_XLMUSD_funding_1h.csv` (krakenfutures) | yes |
| derivatives | XMR | 2020-02-01 | 2026-12-17 | 1h | `krakenfutures_XMRUSD_funding_1h.csv` (krakenfutures) | yes |
| derivatives | XRP | 2020-01-06 | 2026-12-17 | 1h | `krakenfutures_XRPUSD_funding_1h.csv` (krakenfutures) | yes |
| derivatives | XTZ | 2020-02-04 | 2026-12-17 | 1h | `krakenfutures_XTZUSD_funding_1h.csv` (krakenfutures) | yes |
| derivatives | YFI | 2020-08-31 | 2026-12-17 | 1h | `krakenfutures_YFIUSD_funding_1h.csv` (krakenfutures) | yes |
| derivatives | ZEC | 2020-02-04 | 2026-12-17 | 1h | `krakenfutures_ZECUSD_funding_1h.csv` (krakenfutures) | yes |

## Every coin: price (and volume, calendar) as read by the workflow

| Coin | Price from | Price to | Bars | Volume | Calendar | Price read by the workflow |
|---|---|---|---|---|---|---|
| AAVE | 2020-12-15 | 2026-11-26 | 1d, 1h, 4h | yes | yes | yes |
| ADA | 2018-09-28 | 2026-11-26 | 1d, 1h, 4h | yes | yes | yes |
| ALGO | 2020-01-22 | 2026-11-26 | 1d, 1h, 4h | yes | yes | yes |
| ALICE | 2022-02-25 | 2026-11-26 | 1d, 1h, 4h | yes | yes | yes |
| APT | 2022-10-19 | 2026-11-26 | 1d, 1h, 4h | yes | yes | yes |
| ARB | 2023-03-23 | 2026-11-26 | 1d, 1h, 4h | yes | yes | yes |
| ATOM | 2019-04-22 | 2026-11-26 | 1d, 1h, 4h | yes | yes | yes |
| AVAX | 2021-12-21 | 2026-11-26 | 1d, 1h, 4h | yes | yes | yes |
| AXS | 2020-11-04 | 2026-11-26 | 1d, 1h, 4h | yes | yes | yes |
| BAT | 2019-08-22 | 2026-11-26 | 1d, 1h, 4h | yes | yes | yes |
| BCH | 2017-08-01 | 2026-11-26 | 1d, 1h, 4h | yes | yes | yes |
| BTC | 2013-10-06 | 2026-11-26 | 1d, 1h, 4h | yes | yes | yes |
| CFX | 2021-03-29 | 2026-11-26 | 1d, 1h, 4h | yes | yes | yes |
| COMP | 2020-07-15 | 2026-11-25 | 1d | yes | yes | yes |
| CRV | 2020-09-17 | 2026-11-26 | 1d, 1h, 4h | yes | yes | yes |
| DASH | 2017-04-12 | 2026-11-25 | 1d, 1h, 4h | yes | yes | yes |
| DOGE | 2019-12-19 | 2026-11-26 | 1d, 1h, 4h | yes | yes | yes |
| DOT | 2020-08-18 | 2026-11-26 | 1d, 1h, 4h | yes | yes | yes |
| ETC | 2016-07-27 | 2026-11-25 | 1d | yes | yes | yes |
| ETH | 2015-08-07 | 2026-11-26 | 1d, 1h, 4h | yes | yes | yes |
| FET | 2022-05-06 | 2026-11-25 | 1d, 1h, 4h | yes | yes | yes |
| FIL | 2020-10-15 | 2026-11-26 | 1d, 1h, 4h | yes | yes | yes |
| GRT | 2020-12-18 | 2026-11-26 | 1d, 1h, 4h | yes | yes | yes |
| ICP | 2022-03-18 | 2026-11-26 | 1d, 1h, 4h | yes | yes | yes |
| INJ | 2021-08-10 | 2026-11-26 | 1d, 1h, 4h | yes | yes | yes |
| LDO | 2022-05-05 | 2026-11-26 | 1d, 1h, 4h | yes | yes | yes |
| LINK | 2019-09-25 | 2026-11-17 | 1d, 1h, 4h | yes | yes | yes |
| LTC | 2013-10-24 | 2026-11-26 | 1d, 1h, 4h | yes | yes | yes |
| NEAR | 2022-06-16 | 2026-11-26 | 1d, 1h, 4h | yes | yes | yes |
| OCEAN | 2021-03-03 | 2026-11-25 | 1d | yes | yes | yes |
| ONDO | 2024-04-11 | 2026-11-26 | 1d, 1h, 4h | yes | yes | yes |
| PAXG | 2019-10-29 | 2026-11-26 | 1d, 1h, 4h | yes | yes | yes |
| PEPE | 2023-05-16 | 2026-11-26 | 1d, 1h, 4h | yes | yes | yes |
| QNT | 2022-03-29 | 2026-11-26 | 1d, 1h, 4h | yes | yes | yes |
| SHIB | 2021-11-30 | 2026-11-25 | 1d, 1h, 4h | yes | yes | yes |
| SNX | 2020-09-17 | 2026-11-25 | 1d | yes | yes | yes |
| SOL | 2021-06-17 | 2026-11-17 | 1d, 1h, 4h | yes | yes | yes |
| STORJ | 2020-07-15 | 2026-11-25 | 1d | yes | yes | yes |
| SUI | 2023-05-03 | 2026-11-26 | 1d, 1h, 4h | yes | yes | yes |
| TAO | 2024-07-01 | 2026-11-26 | 1d, 1h, 4h | yes | yes | yes |
| TRX | 2020-03-05 | 2026-11-26 | 1d, 1h, 4h | yes | yes | yes |
| UNI | 2020-10-15 | 2026-11-17 | 1d, 1h, 4h | yes | yes | yes |
| XLM | 2017-01-17 | 2026-11-25 | 1d, 1h, 4h | yes | yes | yes |
| XMR | 2017-01-02 | 2026-11-26 | 1d, 1h, 4h | yes | yes | yes |
| XRP | 2017-05-18 | 2026-11-26 | 1d, 1h, 4h | yes | yes | yes |
| XTZ | 2018-10-16 | 2026-11-25 | 1d | yes | yes | yes |
| YFI | 2020-10-15 | 2026-11-25 | 1d | yes | yes | yes |
| ZEC | 2016-10-29 | 2026-11-26 | 1d, 1h, 4h | yes | yes | yes |

## Information requests: the history a missing kind would need

A kind not read by the workflow for a coin would need its history over the choose part (2016-01-01 to 2021-12-31, `data_use.md`) and after: from the later of 2016-01-01 and the coin's first price day, to its last price day. Only coins with price days in the choose part can serve it.

| Kind | Coins lacking it | Of them, with price days in the choose part |
|---|---|---|
| on-chain | 48 | 36 |
| sentiment and news | 48 | 36 |

The need per coin (the same for every missing kind), for the 36 coins with price days in the choose part:

| Coin | Needed from | To |
|---|---|---|
| AAVE | 2020-12-15 | 2026-11-26 |
| ADA | 2018-09-28 | 2026-11-26 |
| ALGO | 2020-01-22 | 2026-11-26 |
| ATOM | 2019-04-22 | 2026-11-26 |
| AVAX | 2021-12-21 | 2026-11-26 |
| AXS | 2020-11-04 | 2026-11-26 |
| BAT | 2019-08-22 | 2026-11-26 |
| BCH | 2017-08-01 | 2026-11-26 |
| BTC | 2016-01-01 | 2026-11-26 |
| CFX | 2021-03-29 | 2026-11-26 |
| COMP | 2020-07-15 | 2026-11-25 |
| CRV | 2020-09-17 | 2026-11-26 |
| DASH | 2017-04-12 | 2026-11-25 |
| DOGE | 2019-12-19 | 2026-11-26 |
| DOT | 2020-08-18 | 2026-11-26 |
| ETC | 2016-07-27 | 2026-11-25 |
| ETH | 2016-01-01 | 2026-11-26 |
| FIL | 2020-10-15 | 2026-11-26 |
| GRT | 2020-12-18 | 2026-11-26 |
| INJ | 2021-08-10 | 2026-11-26 |
| LINK | 2019-09-25 | 2026-11-17 |
| LTC | 2016-01-01 | 2026-11-26 |
| OCEAN | 2021-03-03 | 2026-11-25 |
| PAXG | 2019-10-29 | 2026-11-26 |
| SHIB | 2021-11-30 | 2026-11-25 |
| SNX | 2020-09-17 | 2026-11-25 |
| SOL | 2021-06-17 | 2026-11-17 |
| STORJ | 2020-07-15 | 2026-11-25 |
| TRX | 2020-03-05 | 2026-11-26 |
| UNI | 2020-10-15 | 2026-11-17 |
| XLM | 2017-01-17 | 2026-11-25 |
| XMR | 2017-01-02 | 2026-11-26 |
| XRP | 2017-05-18 | 2026-11-26 |
| XTZ | 2018-10-16 | 2026-11-25 |
| YFI | 2020-10-15 | 2026-11-25 |
| ZEC | 2016-10-29 | 2026-11-26 |

Unclassed columns with values: none. Files that are not data: README.md, coverage.yaml.
