# The information catalogue (fixture, 2026-12-10; replaced by `reasoning/information/catalogue.md` once merged)

Taken from `common/data_available.md` and topic 68 (2026-12-09). What a strategy can read today, by kind of
information (`idea_category.md`, question 1):
| Kind | Available | Coins | From | To | Readable by a strategy |
|---|---|---|---|---|---|
| price | yes | every portfolio coin (24), each from its own first day | 2016 (the oldest coins) | 2026-11 (daily), 2025-12 (hourly) | yes |
| volume | yes | the same | the same | the same | yes |
| trades and the order book | partly: the aggressor side per bar (taker buy volume), not the trades one by one, not the book | the same | the same | the same | yes (per bar) |
| calendar | yes | every coin | always | always | yes |
| derivatives | funding rate only; no basis, no open interest, no liquidations | 2 coins | 2023-11 | 2026 | no component reads it |
| on-chain | no | | | | no |
| sentiment and news | no | | | | no |
| macro and other markets | the other coins' bars exist in the files, but a strategy reads its own coin only | | | | no |

Coins with data before 2022 (the "old" coins): BTC, ETH, LTC, XMR, XRP, ZEC, ADA, DOGE, LINK, TRX, UNI, AAVE, and some
others in part; coins from 2022 or later only include SUI, TAO, ONDO.
The records the comparison reads exist for every held strategy: its daily returns per coin (2016 to 2026), its trades
(entry, exit, side, bars held, best gain reached), the coins' daily closes.
