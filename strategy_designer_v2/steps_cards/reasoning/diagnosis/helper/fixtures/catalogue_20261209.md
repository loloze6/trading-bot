# The information catalogue


| Kind of information | Available to a strategy | Coins | From | Bar | Note |
|---|---|---|---|---|---|
| price (open, high, low, close) | yes | 24 | each coin's first day (2016 for the oldest 2-6, 2020-21 for most, 2025 for the newest) | daily, hourly (and 2h, 4h, 12h built from hourly) | |
| volume (volume, quote volume, number of trades) | yes | 24 | as price | as price | |
| calendar (the bar's time) | yes | 24 | as price | as price | |
| trades and the order book (aggressor side) | no | | | | the columns exist in the files, empty |
| derivatives (funding, basis, open interest, liquidations) | no | 2 coins hold funding from 2023-11 only, not read by any strategy | | | a funding fetcher exists in the bot |
| on-chain | no | | | | |
| sentiment and news | no | | | | a Fear and Greed fetcher exists in the bot, no file read |
| macro and other markets | no | | | | |

**Compared with:** a strategy reads its own coin's bars only; it cannot read another coin, the market's average or
BTC's trend at the same time (an engine capability, not built).
