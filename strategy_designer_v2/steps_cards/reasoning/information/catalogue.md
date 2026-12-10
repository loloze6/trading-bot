# Information catalogue: what a strategy can read

(Written by `helper/catalogue.py` from the disk; card: `card.md`. Do not edit by hand.)

Data: `trading-bot/local_data`, 136 csv files, 48 coins. The workflow's venue: kraken, feeds dropped: funding_rate.

## By kind

| Kind | Coins on disk | Read by the workflow | From | Bars on disk | Files | Components that read it | Live (source, bar, known after the close) |
|---|---|---|---|---|---|---|---|
| price | 48 | 48 | 2013-10-06 | 1d, 1h, 4h | 134 | 160 | yes: Kraken Futures hourly candles of the coin's perpetual (`PF_<COIN>USD`), built into 4h and 1d bars, 1h, about 2 seconds |
| volume | 48 | 48 | 2013-10-06 | 1d, 1h, 4h | 134 | 30 | yes: the same candles, 1h, about 2 seconds |
| trades and the order book | 0 | 0 | - | - | 0 | 1 | no |
| derivatives | 2 | 0 | 2023-11-27 | 8h | 2 | 2 | no |
| on-chain | 0 | 0 | - | - | 0 | 0 | no |
| sentiment and news | 0 | 0 | - | - | 0 | 2 | no |
| calendar | 48 | 48 | 2013-10-06 | 1d, 1h, 4h, 8h | 136 | 7 | yes: the bot's clock (UTC), any, at once |
| macro and other markets (other assets at the same time) | - | no | - | - | - | 0 | no |

**Other assets at the same time: no** (the engine runs one symbol per backtest and an idea is about one coin): `trading-bot/core/launcher.py:598` "Wire and run a single-symbol backtest"; `strategy_designer_v2/steps_cards/common/idea_definition.md:8` "is about one coin at a time".

## Kinds on disk beyond price, volume and calendar

| Kind | Coin | From | To | Bar | Source (venue) | Read by the workflow |
|---|---|---|---|---|---|---|
| derivatives | AVAX | 2023-11-27 | 2025-10-28 | 8h | `AVAXUSDT_funding_8h.csv` (binance) | no: the feed funding_rate is dropped on kraken (backtest/venue_resolver.py, drop_feeds) |
| derivatives | SOL | 2023-11-27 | 2025-10-28 | 8h | `SOLUSDT_funding_8h.csv` (binance) | no: the feed funding_rate is dropped on kraken (backtest/venue_resolver.py, drop_feeds) |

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
| trades and the order book | 48 | 36 |
| derivatives | 48 | 36 |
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
