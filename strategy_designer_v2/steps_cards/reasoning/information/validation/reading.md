# Validation: the catalogue against a plain listing of the data folder (2026-12-10)

**Purpose:** show the catalogue says what is on disk, by rule, and nothing else. **Expected outcomes:** the six points
of the card's "Done when", written and committed before the run (commit `3e1d1ddc914`).
**Run:** `VENV_PYTHON reasoning/information/helper/catalogue.py` on `trading-bot/local_data/` as cloned on 2026-12-10
(branch `reasoning-information` from `ccr-6624e33e-aakrpv` at `23f39917ef5`); 12 seconds; no backtest, no model call,
no network. Venv: `trading-bot/requirements.txt` (pandas 2.3.3).

## The six points
| # | Expected | Catalogue | Plain listing | Held |
|---|---|---|---|---|
| 1 | price, volume, calendar on Kraken daily files for all 24 v8 coins, read by the workflow | 24 of 24 for each kind, bar `1d` among their bars, read: yes | `portfolio.json` coins: 24; each has `kraken_<COIN>USD_1d.csv` (0 missing) | yes |
| 2 | funding for about 2 coins, from about 2023-11, not read by the workflow | derivatives: AVAX and SOL, 2023-11-27 to 2025-10-28, bar 8h, venue Binance; read: no ("the feed funding_rate is dropped on kraken") | `AVAXUSDT_funding_8h.csv`, `SOLUSDT_funding_8h.csv`: first row 2023-11-27, last 2025-10-28; header `timestamp,funding_rate,mark_price` | yes: 2 coins, from 2023-11-27 (the measure of 2026-12-09 confirmed) |
| 3 | nothing for trades and the order book, on-chain, sentiment and news | 0 coins, 0 files for each | taker-buy columns: no row with a value in any of the 136 csv; no fear-greed, on-chain or recorder file; no subfolder | yes |
| 4 | other assets at the same time: no, with the lines | no: `trading-bot/core/launcher.py:598` "Wire and run a single-symbol backtest"; `common/idea_definition.md:8` "is about one coin at a time" | the two lines read by hand | yes |
| 5 | counts equal the listing | 136 csv files, 2 not data, 48 coins; files per kind: price 134, volume 134, calendar 136, derivatives 2, the others 0 | `find`: 138 files, 136 csv, 0 subfolders; `kraken_*`: 130 (1d 48, 1h 41, 4h 41) + 6 others (AVAX and SOL: USDT 1h, 4h, funding 8h); `head -1`: 134 bar headers, 2 funding headers; 48 coins with a Kraken daily file | yes |
| 6 | the tests; same disk, same catalogue | `test_catalogue.py`: 3 passed (the tiny folder's rows; two writes, same bytes; the tables read) | the real disk run three times (twice before, once after the card's last edit): `cmp` identical, json and md | yes |

## What the catalogue shows (the headline)
| Kind | Coins on disk | Read by the workflow | From |
|---|---|---|---|
| price, volume, calendar | 48 | 48 | 2013-10-06 (BTC) |
| derivatives (funding) | 2 (AVAX, SOL) | **0** | 2023-11-27 |
| trades and the order book, on-chain, sentiment and news | 0 | 0 | - |
| other assets at the same time | - | **no** | - |

**A strategy can read today: price, volume and the calendar of its own coin, nothing else.** The two funding files
are Binance's and start in 2023-11, after the choose part (2016-2021); the workflow's Kraken venue drops the funding
feed (`backtest/venue_resolver.py:133`). An information request for any missing kind needs history from 2016-01-01
(or the coin's first day) for the **36 coins** whose prices start before 2022.

## Findings beyond the expected
1. **`data_available.md`'s column table names `funding`; the funding files' column is `funding_rate`** (and
   `mark_price`, empty). Read with that table alone, the funding files would be "unclassed". The card holds the three
   missing rows until the operator moves them (card, Open 1).
2. **On disk is not the same as handed to a strategy**: funding is on disk for 2 coins and read for none; the AVAX and
   SOL USDT bar files (Binance, 2023-11 to 2025-04) are on disk and not read either (the workflow reads Kraken).
   The catalogue keeps both columns (`available`, `read_by_the_workflow`); card, Open 3.
3. The daily files do not all end on the same day: 34 end 2026-11-26, 11 on 2026-11-25 (COMP, DASH, ETC, FET, OCEAN,
   SHIB, SNX, STORJ, XLM, XTZ, YFI), 3 on 2026-11-17 (LINK, SOL, UNI). Reported, not judged here.

## Untested
- A real auxiliary file other than funding (fear-greed, a recorder capture, an on-chain file): only the tiny folder's
  invented files exercise those paths; a real file's name may not follow the engine's cache-key naming (rule 2).
- The whole cards' test suite was not run (only this function's 3 tests).
- `request` gives the dates a source would need; whether any source has them is not checked (no network).
