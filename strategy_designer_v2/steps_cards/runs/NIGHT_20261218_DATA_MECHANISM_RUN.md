# Night of 2026-12-18, session C: the data mechanism (branch `night20261218-data-mechanism`)

## State (updated at each stage)
00:27 UTC. Done: (a) review card `common/extra_series.md` (2059b552f82); (b) live design, card section 5
(54a64e3f2ba); (c) the list in `common/data_map.md` (08720eedc86), with session D's findings; the designer's
assignment: D2/D5 fixed with proof (bot suite 1,915 passed, 0 failed), D6 designed (card 4b); (d) funding and trade
count: history, quality, live source done (this commit). Running: `wiki_history.py` (Wikimedia rate-limits this host:
slow) and the Wikipedia publication probe (every 15 min to 08:00). Next: (d) #3 Wikipedia views written up; then #4
Coinbase premium.

## The need (re-read at each stage)
**"Make the live trading (the portfolio and its coins) stronger: a higher yearly return at the accepted worst fall, on
years not used to choose."**

**This session's own need:** be sure the bot takes a new kind of data correctly, in backtest and live, before more data
is added; then take the sources one by one (history, quality, live source).

Brief: `runs/night_20261218/prompts/C_data_mechanism.md` on the working branch `ccr-6624e33e-aakrpv`; the night's
plan `runs/NIGHT_20261218_RUN.md` there. Scripts and outputs: `runs/night_20261218/data_mechanism/`. Times in UTC.

**Expected outcomes (written before the work, from the plan):** (1) the review card written with each claim tested,
the defects listed; (2) the live design for funding written so every series follows it; (3) the list of the 33 series,
ordered; (4) at least funding and the trade count taken through history, quality and live source. A defect that needs
the feed mechanism's code changed goes to B through "@parent", not built here.

## Stage (a): the review card (23:35 to 23:58)
**Written:** `common/extra_series.md` (business definition first: what "a strategy reads an extra series" means, five
conditions; then one table of 12 elements, each with what the bot does, whether it is right and standard, its test,
its defect and fix). **Checks** on the real files through the engine's own registration and join:
`VENV -I runs/night_20261218/data_mechanism/mechanism_checks.py` (`mechanism_checks.json`), `speed_memory.py`, two
engine runs per case by step 4's call (scratch). **Tests written** where none existed:
`trading-bot/tests/test_extra_series_review.py` (a new file, no existing code changed): the point-in-time cut test for
every feed read from outside (11 feeds; 10 pass, funding fails on one bar: D5), the four declarations of every feed,
and each defect as a strict xfail: **11 passed, 5 xfailed**.

**What holds (counts):** a faster series is summed or taken per its declared rule (funding: 4,341 of 4,344 hourly,
1,083 of 1,086 4-hour, 178 of 181 daily bars equal the file's rows inside the bar; the rest are Kraken's 3 missing
hours, held by the rule); a daily level on hourly bars is read 1 hour after its stamp (61 of 61); weekends carry the
last S&P close (364 of 364 right, 112 carried); the 1-day delay holds (59 of 59 daily, 1,410 of 1,410 hourly); each bar
reads its own bucket, never a row stamped at its close (167 of 168, 0); warm-up rows are read (114 of 114 component
values reproduced); an empty value makes the forecast empty and the bot holds (counted in `metrics.json`).

**The defects found:**
| # | Defect | Measured | Risk today |
|---|---|---|---|
| D1 | a per-coin feed with no rows for a coin takes the first coin's rows (`_premerge_aux_feeds`) | 5 of 5 bars of coin B got coin A's values | none (one coin per backtest); silent wrong values once a DataManager holds several coins (B's rework) |
| D3 | `bars.csv` rounds every column to 6 decimals | 1h funding: 136 of 2,880 values rounded to 0, 472 off by >10 %, median 4 % | a funding result on hourly bars cannot be audited |
| D4 | the manifest hashes the prices only | two feed files give the same `data_sha256` | a run on the stand-in and one on Kraken's export look alike |
| D2 | a rate past its file's last row carries the last bar's sum | 10 of 10 days after a cut carry the last day's funding | none in a backtest (coverage ends at the last row on 48 of 48 files); live, a late fetch |
| D5 | a rate row in force "until the next row": the stand-in's last 8-hour row counts 1 hour when the next is not there | 1 bar changes when the file is cut | history at a file's edge only |
| D6 | a daily count (the perpetual's flow, liquidations, open interest) refused on hourly bars | refused | those series cannot reach the 4 of 15 v8 strategies on 1h/4h |
| D7 | a count feed after its last row: repeated in a backtest, empty live | by reading | masked by the coverage |
Speed: one feed adds 23 % to a 1h run (12.1 to 14.9 s), three add 71 %; memory unchanged (996 MB).

## Stage (b): live (23:48 to 00:00)
**Read:** `live_preparation/02_market_data.md`, `02_clock.md`, `02_warm_up.md`, `02_records.md`, `02_mock_mode.md`,
`02_backtest_mode.md`, `05_mock_paper_trading.md`; the code `live/instance.py`, `live/portfolio_run.py`,
`live/portfolio.py`, `DataManager.push_feed_rows` and `_attach_aux_columns`.
**What exists:** an instance registers its strategy's feeds with the backtest's four rules, and pushed rows go through
the backtest's own transform and guard; only the market's columns are pushed (computed from candles the run holds);
`live/portfolio.py` refuses any other feed. **What is missing** for a series fetched from outside: where its rows come
from in each mode (warm-up, each cycle, late, mock), and their record for the replay.
**The design** (written in `common/extra_series.md` section 5, funding first, every series by the same path): the rows
come from the series' own fetcher (the function that wrote the backtest's file), each series declares its cadence and
scope; warm-up from `local_data` then the API; each cycle after the candles, one call per coin, one retry; rows stamped
before the bar's close pushed; late or missing: the backtest's own rule for a missing value, the instance holds;
every row recorded in `session_NN/feeds/` under the data tool's file name (with `received_utc`) so the replay reads it
as its feed file. Proofs: a push-path test, backtest mode Test 2, mock P1, paper. **A condition found:** v8's longest
warm-up (962 days) is longer than Kraken's rolling year of funding: the live warm-up needs `local_data`'s file kept up
to date on the host (the data map's improvement 4).

## Stage (c): the list (23:50 to 23:55)
Written in `common/data_map.md`, "The list, series by series" (it replaces the ranking of 2026-12-17: one place). **The
rule, written before ranking:** point in time; live from a reachable host; per coin (20+ of 24) before market-wide;
full choose years on the median live coin; effort. **The order:** 1 funding, 2 trade count (both built, 1 full choose
year each), 3 Wikipedia views (S), 4 Coinbase premium (M), 5 Kraken spot trades with side (L), 6 the perpetual's day
(built, check years only), ...; market-wide after (S&P/VIX 14, Fear and Greed 16, DVOL 18); blocked (Binance's API,
social, unlocks) and not point in time (Coin Metrics, TVL) last. Measured for it (`series_history.py`,
`series_history.json`): first dates per live coin of funding (median 2020-07; Kraken's own from 2025-12-10 on 24 of
24, 10 missing hours each) and of the trade count (median 2020-03 to 2020-08; 0 rows without a count on 24 of 24, 1d
and 1h). Session D's findings are folded in when the designer passes them.

## The designer's decisions (message of 00:00)
D1, D3, D4, D7 to session B (its line holds that code); **D2/D5 fixed here** (the funding feed's code exists only on
this line), with proof; **D6 designed here** (card section 4b), not built; session D's findings folded into (c) and
(d): cryptohftdata.com holds Kraken Futures' own funding, open interest, liquidations, trades with side and book for
the 24 coins, free, from 2025-06-28; Kraken's perpetual market opened 2022-03-22 (13 coins; the others 2022-06 to
2023-05).

## D2/D5 fixed: a funding row is in force for its source's own period (00:05 to 00:20)
**The rule** (`data/data_manager.py` `accrue_on_grid`; `data/feed_registry.py` `FEED_FILL['funding_rate']` 'none'): a
row is in force from its stamp for its source's period, read from the rows themselves (the spacing that brought it:
Kraken 1 h, the stand-in 8 h, 4 h where a contract settled every 4 h; the file's first row: the spacing to the
second), until the next row if that comes earlier; a bucket with no rate in force is empty, and one empty row follows
the last row's period, so a later bar reads empty, never the last bar's sum. **Why it can't leak:** a row's span is
read from its stamp and the previous row's, both known at its stamp, and cut at the next row's stamp.
**Proof by a rerun on fixed inputs** (`proof_funding_rule.py`: every bar of the 19 portfolio coins' price files, 1h and
1d, 2020 to 2026-11-17, the value the engine attaches, before (`feed8a8a123`) and after):
| Bars | Kraken's own rows (from 2025-12-10) | Stand-in rows (before) |
|---|---|---|
| 1h | 156,250 equal; **59 became empty** (the hours missing in Kraken's file: before, the previous hour's rate) | **850,272 equal** |
| 1d | 6,458 equal; **59 changed** (the days holding those missing hours: median 6.5 % lower, the missing hour no longer counted) | **35,681 equal** |
So hourly bars with regular rows are unchanged, every changed bar holds a missing hour, and the stand-in years are
identical. Tests: the two xfails of D2 and D5 now pass unmarked; four tests that pinned the old rule updated with the
reason (`test_aux_feed_fill.py`: funding's fill, a stand-in row stamped at the close counts its 8 hours; the empty row
after the last; `test_funding_fear_greed_graded.py`: the rows in force end 8 h after the last); 100 passed, 3 skipped,
3 xfailed on the funding and feed tests.
**On the engine's own files** (`proof_same_files_d2.py`, step 4's call in the base tree `feed8a8a123` and in this one;
`proof.json`, `proof_d2.json`):
| Case | Result |
|---|---|
| 4 v8 strategies that read no feed (077-01 1d BTC, 031-01 1d ETH, 018-05 1h ADA, 092-01 4h XRP) x 2 windows | **same files** (12 or 13 a case; only the run's ids and times apart); exit 0 in both trees |
| a funding strategy (`reads_funding_1d.json`), BTC 1h, 2021-01 (stand-in) | **bars.csv identical**, 553 trades both |
| the same, BTC 1h, 2026-01 (Kraken's own) | 2 of 2,880 bars' funding differ (2026-02-04 12:00, 2026-02-13 18:00: Kraken's missing hours, now empty); the forecast differs on 105 bars (the empty value runs through the component's 7-bar mean and its standardisation); trades 1,163 -> 1,152 |
| the same, BTC 1d, 2021-01 (stand-in) | 1 of 120 bars differs: **2021-04-30, the window's last day**: the funding file is read to the window's end, so its last 8-hour row was its last row and counted 1 hour (D5 at every window's end, not only at a file's edge); now 8; 39 trades both |
| the same, BTC 1d, 2026-01 | 2 of 120 bars differ (the days of the missing hours); forecast differs on 71 bars (the standardisation); 43 trades both |
So D5 bit every daily window ending on the stand-in (its last day undercounted by up to 7 of its 24 hours); the
missing-hour rule makes a 1-hour funding strategy hold where Kraken published nothing.
**The bot's whole suite** (`cd trading-bot && VENV -m pytest -q -n 4`): **1,915 passed, 0 failed**, 16 skipped, 3
xfailed (D1, D3, D4, left for session B). The night before's final state: 1,901 passed; the 14 more are this session's
new tests.

## (d) Series 1: the funding rate
**History** (`series_history.py`, `series_history.json`; dates only for the five final coins): the file
`local_data/krakenfutures_<COIN>_funding_1h.csv`, 24 of 24 live coins. Kraken's own hourly rows from 2025-12-10 to
2026-12-17 on all 24 (10 missing hours on each coin: hours missing at Kraken for every coin, e.g. 2026-02-04 12:00);
before, Binance's USD-M rates (the declared stand-in), first row from 2020-01-01 (BTC, BCH, ETH) to 2022-09-22 (LDO),
median coin 2020-07. Kraken's API itself now starts 2025-12-17 09:00 (rolling): the file already keeps 7 days the API
has dropped. Session D: Kraken's perpetuals opened 2022-03-22, so no venue history can exist before; cryptohftdata.com
has Kraken's own from 2025-06-28 (5.5 months more, free).
**Quality** (checks fixed before reading): (1) **not revised**: the file's Kraken rows against a new call of
`historicalfundingrates` (00:00 UTC): **0 of 166,229 hours changed** on 19 coins (`funding_quality.py`,
`funding_quality.json`); (2) the stand-in: 15 good, 10 poor of 25 coins (the night before's rule; unchanged); the five
final coins not read. **What the operator's bulk Kraken export would replace:** the stand-in from each coin's Kraken
listing (2022-03-23 on 10 of 19 coins, 2022-06 to 2023-04 on the others) to 2025-12-10: **2,940 to 4,074 stand-in rows
a coin** (8-hour rows, so the whole check part before 2025-12-10), including the 10 poor coins' check years; it cannot
replace 2020-2021 (no Kraken perpetual then): the choose years stay Binance's.
**Live source, really called** (`live_probe/funding_probe.py`, every 10 s, 23:57 to 00:04 UTC, BTC, ETH, ADA): the
history's row stamped 00:00 appeared **at 00:00:00** (the first poll after the hour) and equals the ticker's
`relativeFundingRatePrediction` at that instant; the ticker's `relativeFundingRate` switched to it by 00:00:12. So the
row stamped H is fixed and published at H; the backtest gives it to the bar [H, H + 1 h), decided at H + 1 h: an hour of
margin. Frequency: hourly; one call a coin (`historicalfundingrates`) or one for all (`tickers`).

## (d) Series 2: the trade count
**History:** Kraken spot's own count per bar, `number_of_trades` of `local_data/kraken_<COIN>_<bar>.csv`: 24 of 24 live
coins, **0 rows without a count** on 1d and 1h; first day from 2013-10 (BTC, LTC) to 2022-06 (NEAR), median 2020-03 to
2020-08; hourly files to 2026-11-17 (portfolio coins) and 2025-12-31 (final coins); hours without any trade have no row
(BTC 10,878 such hours, mostly before 2016; LTC 22,272).
**Quality** (check fixed before reading: the backtest's count, from Kraken's archive, against the count the live bot
would read, Kraken spot's OHLC API, same pair and day; `trade_count_quality.py`, `trade_count_quality.json`): 19
portfolio coins x 370 days (2024-12-27 to 2025-12-31): **within 1 % on 370 of 370 days for all 19 coins**; equal on
every day for 8 coins; on 11 coins the archive counts about 0.1 % more trades from 2024-12-27 to 2025-09-30 and equal
after (BTC: 45,189 against 45,144 on 2024-12-27). A level shift of 0.1 % on part of a year: negligible for the average
trade size, which compares a window with its own base.
**Live source, really called** (`live_probe/trade_count_probe.py`, Kraken spot OHLC hourly, every 10 s, 23:58 to 00:06
UTC): the 23:00 bar's count was **final at 00:00:07** (BTC 11,495; ETH 3,835; ADA 709) and unchanged in the 26 later
polls. **The live path differs from the price path:** the live bot's candles are Kraken **Futures**' (no count;
`live/kraken.py`), while the backtest's count is Kraken **spot**'s: live needs one more call a coin a cycle, to Kraken
spot's OHLC (public, no key), recorded beside the candles; a futures count would be another market's (the flow
finding of 2026-12-17: one market's flow does not stand for another's).
