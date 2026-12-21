# Night of 2026-12-18, session C: the data mechanism (branch `night20261218-data-mechanism`)

## State (updated at each stage)
07:30 UTC, the night's end for new work (the usage limit stopped every session from 03:37 to 05:40). **The operator
approves one branch: `night20261218-data-on-market-raw`** (head: this commit), the merge of this session's line with
session B's, proven (below); it replaces `night20261218-data-mechanism` and B's `night20261218-market-raw` (`80ec93e0825`;
B's later tip `92a059aa2c7`, 6 commits more, merges onto it with 2 conflicts, both in D7's two older tests, which both lines fixed for the same reason: not resolved tonight). Done: (a) the review card; (b) the live design; (c) the list (42 rows);
(d) one by one through the list (#1 to #18, #35 to #42; #34 as session D sampled it); D2/D5 fixed; D6 designed; the
data sides of the lending rate, the yields and Wikipedia built and given feeds with two components; four runs'
commands sent (three launched at 03:32). The lending-rate run stopped after 2 ideas on two faults, both found
(item 16 fixed and proven; item 17, the regime engine's veto history, fixed on the designer's go and proven:
`f047643c781`). Nothing of this session is running.

## For the operator's review

### In one table
| Asked (the operator's plan, 2026-12-17) | Done | Where |
|---|---|---|
| a) is the bot's mechanism right to take a new series (frequency, aggregation, strategy update, backtest output)? | a review card: 12 elements, each tested on real files; **7 defects found**; 2 fixed here with proof, 4 passed to session B, 1 designed | `common/extra_series.md`; tests `trading-bot/tests/test_extra_series_review.py` |
| b) how would live take it? | one path for every series, funding first; each usable series' live call measured (when its value is there) | `common/extra_series.md` section 5 |
| c) list and order each series | 41 rows ordered by one rule written before ranking, session D's sources included | `common/data_map.md`, "The list" |
| d) one by one: history, quality, live | done on #1 to #18 and #35 to #42 (checks fixed before reading; #34 as session D sampled it); the data side built and given feeds for #3, #11, #38 | `common/data_map.md`, "Each series taken one by one"; scripts and outputs `runs/night_20261218/data_mechanism/` |

### The review's defects, and who fixes them
| # | Defect (measured) | Who | State |
|---|---|---|---|
| D1 | a per-coin series with no rows for a coin silently takes another coin's rows | session B (its line holds the code) | **fixed by B**; the review's test passes on the merged branch |
| D2 | funding past its file's last row carried the last bar's sum | here | **fixed**, proof below (item 3) |
| D5 | a funding row was in force "until the next row": the stand-in's last 8-hour row counted 1 hour, so **the last day of every daily window on the stand-in was undercounted** | here | **fixed**, same proof |
| D3 | `bars.csv` rounds to 6 decimals: hourly funding 136 of 2,880 values become 0 (not auditable) | session B | **fixed by B**; test passes on the merged branch |
| D4 | the manifest identifies the price data only, not the series files read | session B | **fixed by B**; test passes on the merged branch |
| D6 | a daily series (the perpetual's flow, liquidations, open interest) is refused on hourly bars | design here (option 1: read at its known time; daily bars unchanged) | designed, card 4b |
| D7 | a count series past its file's end: repeated in a backtest, empty live | session B | **fixed by B**; 4 older tests updated on the merged branch |

### Live, in five lines
1. A series' live rows come from its own fetcher, the function that wrote the backtest's file: same stamps and units.
2. Each hourly cycle, after the candles: one call a coin (or one for a market-wide series), one retry; the rows stamped
   before the bar's close are pushed through the backtest's own transform and guard (already built for the market).
3. Late or missing: the backtest's rule for a missing value; the instance holds.
4. Every row received is recorded under the data tool's file name, so the replay reads it as its file.
5. Measured: funding's row is there at H:00:00; the spot trade count 7 s after the hour; Coinbase's candle about 5
   minutes late; blockchain.com 10 days late (not live). **Condition:** v8's longest warm-up (962 days) exceeds Kraken's
   rolling year of funding: the funding file must be kept current on the host.

### The list, in order (the first rows; the rule: point in time, live, per coin before market-wide, choose years, effort)
| # | Series | Choose years | State after tonight |
|---|---|---|---|
| 1 | Funding rate | 1 (Binance's stand-in: Kraken's perpetuals opened 2022-03) | usable; not revised (0 of 166,229 hours) |
| 2 | Trade count | 1 | usable **as Kraken spot's crowd**: its trade size does not carry to the perpetual's (poor 19 of 19) |
| 3 | Wikipedia views | 1 to 3 | clean on 8 coins; **readable** (merged branch: feed) |
| 4 | Coinbase against Kraken | 1 | usable on 14 of 18; the gap is below a round trip's cost |
| 5 | Kraken spot trades with side | 1 | spot's flow does not stand for the perpetual's (poor 3 of 4): not fetched |
| 6 | The perpetual's day | 0 | usable (daily), check years only |
| 11 | US yields | 6 | **readable** (merged branch: feed, component) |
| 12 | FOMC dates | 6 | usable (2 unscheduled meetings) |
| 14 | S&P 500, VIX | 5 | usable, not revised |
| 16 | Fear and Greed | 3 | usable, not revised (0 of 3,237) |
| 36 | Korean premium | 4 (4 coins) | one market-wide premium |
| 38 | Bitfinex lending rate | 5 | **readable** (merged branch: feed, component) |
| 39 | CFTC on CME bitcoin | 3 | usable weekly, stamped at publication |
**For v8** (it loses when the market falls hard, mostly on coins moving on their own): the lending rate (crowded
leverage before cascades) and the yields (tightening, when everything falls together) are market-wide filters for
the hard falls; Wikipedia's attention is per coin, for a coin moving on its own.

### For the operator's approval (separate items, each approvable apart: its commit, proof and risk)
| # | Item | What it is | Commits | Proof | Risk |
|---|---|---|---|---|---|
| 1 | The review card | `common/extra_series.md`: how the bot takes a series that is not its coin's bars (12 elements, each tested), the defects D1 to D7, the live design (section 5), D6's design (4b) | `2059b552f82`, `54a64e3f2ba`, `acda9876572` | each claim tested on real files (`mechanism_checks.json`) | none: a card |
| 2 | The review's tests | `trading-bot/tests/test_extra_series_review.py`: the point-in-time cut test for every feed read from outside (11 of 11 pass), the four declarations, D1, D3, D4 as strict xfails here, rewritten to B's mechanisms on the merged branch, where they pass; known-at tests for the lending rate and Wikipedia | `2059b552f82`, `acda9876572`, merged branch | here 11 passed, 3 xfailed; merged branch all pass | none: tests only |
| 3 | **Funding: a row is in force for its source's own period, then empty** (D2, D5) | `data_manager.accrue_on_grid`; `FEED_FILL['funding_rate']` 'none'; 3 tests updated with the reason | `acda9876572` | strategies not reading funding: same files (4 x 2 windows); 1,006,522 of 1,006,581 hourly values equal (59: Kraken's missing hours, now empty); stand-in years identical; bot suite 1,915 passed, 0 failed | a funding strategy changes where Kraken skipped an hour (it holds there) and on the last day of each daily window on the stand-in (before: undercounted by up to 7 of 24 hours) |
| 4 | D6's design (option 1) | a daily series readable on hourly bars, from its known-at time; daily bars unchanged | (design only) | | to build on session B's line |
| 5 | The list and each series one by one | `common/data_map.md`: one rule, 42 rows; history, quality, live for #1 to #18 and #35 to #42 | `08720eedc86` to this commit | scripts and their outputs in `runs/night_20261218/data_mechanism/` | none: a card |
| 6 | Keep Kraken's funding file current on the host | the capture tool daily (the night before's improvement 4): **now a condition of live funding**: v8's longest warm-up (962 days) is longer than Kraken's rolling year | (proposal) | Kraken's API now starts 2025-12-17 09:00; the file keeps 7 more days | none until built |
| 7 | The trade count is Kraken spot's crowd | a strategy on the average trade size reads spot's count; live needs one Kraken spot call a coin a cycle (the live candles are the futures', without count) | (finding) | spot's trade size against the perpetual's: 0.00 to 0.26 (poor 19 of 19); spot's archive against spot's live API: within 1 % on 370 of 370 days | a decision: keep the spot count (tradable, another market's crowd) or wait for the perpetual's own (2022-03 on) |
| 8 | The operator's bulk Kraken funding export | would replace 2,940 to 4,074 stand-in rows a coin (each coin's Kraken listing to 2025-12-10); never 2020-2021 | (proposal) | | none |
| 9 | A month from now | re-check the stablecoins' history against tonight's saved vintage (revision) | (proposal) | | none |
| 10 | Bitfinex's lending rate, the data side | fetcher, data tool, `local_data/bitfinex_fUSD_p30_1d.csv` (2016-07-31 to 2026-12-16), coverage; no feed name | `1b6761eb45c` | 2 tests; nothing registered, so no run changes | none until a feed name is given (at the merge with B) |
| 11 | The US yields, the data side | `MacroFetcher.DATA_SERIES` (10-year, 2-year), `fetch_macro.py --feeds`, two files from 2016, coverage; no feed name | `40c8199034d` | 2 tests; the registry unchanged (15 feeds before and after); S&P and VIX files untouched | the same |
| 12 | Wikipedia views, the data side | fetcher, data tool, 8 files `local_data/wikipedia_<SYMBOL>_views_1d.csv` (BTC, ETH, LTC, DOGE, XRP from 2015-07; BCH, FIL 2017; ALGO 2021), redirects summed, stamped a day after the day's end; no feed name | `91ba53ae10a`, `64b73524327` | 9 tests; nothing registered | the same |
| 13 | The merge with session B's line | both lines, 14 conflicts resolved file by file, 4 of B's tests read D7's rule, `OtherCoinsFetcher.outside_source = False` | `e58c9be75c8`, `4513736e593` | bot 1,959 passed, 0 failed; same files against both parents | the resolution of each file ("The merge") |
| 14 | Feeds for the lending rate, the yields and Wikipedia; `LendingRateLevelComponent`, `YieldChangeComponent` | five declarations each; the steps' sentence names them | `b46ee474b3c`, `0ff741706bc` | the cut test on 15 outside feeds; known-at tests on real rows; standard checks; strategies reading them run | steps 1 and 2 render more information |
| 15 | Four run themes and commands | funding corrected, lending rate, yields, Wikipedia (5 coins) | `97f576621bc`, `87f80cc09ab` | | three launched by the designer at 03:32 |
| 16 | YieldChangeComponent's maturities inside the class | the lending-rate run's 3 build attempts all failed on this class's standard check: the components step takes a class's source up to the next class, so rewriting LendingRateLevelComponent deleted the module-level constant below it | `978e01af341` | on the run's branch with the third attempt applied: component checks 1 failed before, 177 passed after; here 202 passed; output unchanged | none |
| 17 | The regime engine counts each veto's transforms in its history length (the designer's go, 06:52) | a veto with `standardise` over 90 bars got a history of 4 values and read 0 on every bar (lending run: 133-01 in chop 122 of 122 bars, 0 trades; 133-02's 'rate below its mean' never applied) | `f047643c781` (alone in its commit: `regime_engine.py` and `tests/test_regime_veto_history.py`) | test: 2 fail on the code before, 2 pass after; history length before and after over **every config on disk: 1,795 with a detector, 1,791 unchanged** (the 90 portfolio strategies included), 2 not buildable in either, 2 changed (`proof_veto_lookback.json`); same files on rerun for v8's 4 strategies of the night before (46 files, 0 differ); the 4 that change rerun before and after (`proof_veto_runs.json`); bot suite at the head **1,969 passed, 0 failed** | the 2 old configs and the 2 lending plans change; any later plan with a history transform in a veto now reads its value |
**How to approve (the merge order).** The lines of the night, and what each holds:
| Branch | Holds | Proof | For the operator |
|---|---|---|---|
| `night20261218-data-mechanism` (`64709989813`) | this session alone: items 1 to 12 above, on top of the night before's data map (`night20261217-data-map`, its own approval list) | its own: bot suite 1,928 passed, 0 failed | readable item by item; **not to be merged alone**: it conflicts with B's line in 14 files |
| `night20261218-market-raw` (B, `80ec93e0825`) | the run's other coins (raw), D1, D3, D4, D7, the commit mark once per process | B's record; **4 of its own tests fail** (D7 against 4 older tests; fixed on the merged branch) | readable item by item, not to be merged alone |
| **`night20261218-data-on-market-raw`** (this record's head) | both lines, the 14 conflicts resolved file by file ("The merge"), the 4 tests fixed, `OtherCoinsFetcher.outside_source`, then items 13 to 15 below | bot suite **1,959 passed, 0 failed**; cards: the 6 pre-existing failures only; same files against both parents (4 no-feed strategies; B's other-coins strategy; a funding strategy identical but for D3's precision and D4's hashes) | **the one to merge**, in place of the two above; a later tip of B's (its live steps) merges onto it with a small merge |
**Not usable, measured tonight:** Kraken spot's flow for our market (poor 3 of 4); blockchain.com live (10 days late).
**For session B (via the designer):** D1, D3, D4, D7, D6's build, the live path's four additions (card section 5).

# The night's record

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

**Stopped by the usage limit about 00:30 to 00:45 UTC**: the background jobs died (the Wikipedia history after 8
coins, the publication probe after 00:29, the Coinbase probe before its start); restarted at 00:48, the Wikipedia fetch
made resumable (a coin done is kept).

## (d) Series 2, the designer's addition (00:47): the futures' own trade count
**The question:** the backtest's count is Kraken **spot**'s; the bot trades Kraken **Futures**' perpetual. Does the
perpetual's own count exist, and does spot's agree with it? **Found:** Kraken Futures analytics `trade-count` and
`trade-volume` (public, daily and hourly buckets, from each perpetual's opening, 2022-03-23 on 10 of 19 coins).
**The check, fixed before reading** (the stand-in rule: poor below 0.3 correlation or 60 % same sign;
`trade_count_venue.py`, `trade_count_venue.json`; 19 portfolio coins, 2022-04 to 2026-11, 1,323 to 1,692 days a coin):
| Measure | Correlation (19 coins) | Same sign | Poor |
|---|---|---|---|
| A. the day's change in log trade count | 0.457 (TRX) to 0.867 (BTC) | 66 to 84 % | **0 of 19** |
| B. the average trade size against its 30-day base (what `AverageTradeSizeComponent` reads) | 0.002 (NEAR) to 0.255 (BTC) | 51 to 59 % | **19 of 19** |
The perpetual counts 0.15 (TRX) to 2.17 (CRV) times spot's trades a day. **Reading:** activity moves together on the
two markets, but who trades (the size of a trade) is each market's own crowd, like the buying against selling of the
night before. A strategy found on the average trade size is a strategy on **Kraken spot's** crowd; it can trade live
(spot's count is fetched from Kraken spot's OHLC, measured equal to the archive), but it says nothing about the
perpetual's crowd, whose own count exists from 2022-03 only (check years).

## (d) Series 4: Coinbase against Kraken (the list's #4; #3 Wikipedia still fetching)
**History** (`coinbase_history.py`, `coinbase_history.json`): Coinbase Exchange's daily candles, 23 of 24 live coins (no
TRX), BTC from 2015-07, median coin 2020-12, 0 missing days on every coin.
**Quality** (rule fixed before: usable when the median gap to Kraken's close is below 0.5 % and fewer than 1 % of days
are beyond 2 %): **usable on 14 of 18** portfolio coins; BTC (1.2 % of days beyond 2 %), ETH (1.8 %), LTC (2.3 %) fail
on 2015-2017's large gaps between venues, INJ (1.3 %); median gap 0.075 % (XRP 0.027 % to CRV 0.13 %), shrinking each
year (BTC 0.39 % in 2017, 0.02 % in 2024). Point in time: a past month fetched twice a minute apart: 31 of 31 days equal.
**Reading:** against Kraken (another US venue) the "premium" is mostly below a round trip's cost; its large moves are
the only part a strategy could use. Live: the 01:00 probe (below).

**Session D's new candidates placed in the list** (#34 to #41 in `data_map.md`): the venue's market history (every
execution, 2022-03), Binance's listing announcements (2017-10), Upbit's won premium, Bitfinex's margin positions (another
market's positioning: poor against Kraken's, D), Bitfinex's dollar lending rate (2016-07), CFTC's CME positions (2018,
weekly), GDELT news (2015), raw blocks for 5 coins.
**Coinbase's live source, really called** (`live_probe/coinbase_probe.py`, every 10 s, 00:59 to 01:06 UTC, hourly
candles): at 00:59:52 the 00:00 candle read volume 864.23 BTC; the 01:00 candle first appeared **at 01:04:53**, when the
00:00 candle became final (close 45,196.76, volume 864.86): the candles endpoint is refreshed about every 5 minutes. A
bar deciding a few seconds after the hour cannot have that hour's Coinbase close: the feed must declare a 5-minute delay
(in practice: read one bar later) or take the price from the trades endpoint at the hour.

## (d) Series 3: Wikipedia views (01:15)
`wiki_history.py`, `wiki_history.json` (Wikimedia rate-limits this host: about 2 hours of paced calls, one usage stop in
between, resumed). **History:** the article and every title redirecting to it, summed by day, because a renamed
article keeps its old views under its old title (Polkadot's current title: views from 2024-09; summed: from 2017-12).
20 of 24 live coins have an article under the names tried (not ATOM, CRV, LDO, NEAR). **Quality** (fixed before
reading): breaks 0 on 12 of 15 portfolio coins with an article; days without views after the first: 0 on 9 (AAVE 2,326,
DOT 1,073, TRX 541); automated traffic, split out by Wikimedia only from 2020-05, is 8 to 22 % of the people's count
(INJ 50 %): the count before 2020-05 holds an unknown part of it. **Live:** a day appears the next day (not there at
00:29 UTC for 2026-12-17); the hour not measured (429 since). **Verdict:** usable on 8 coins (BTC, ETH, LTC, DOGE, XRP,
BCH, FIL, ALGO), read one day late.

## (d) Series 5: Kraken spot trades with their side, sampled before the 135-hour fetch (01:15)
`spot_flow_sample.py`, `spot_flow_sample.json`: 120 random hours a coin (seed fixed before), 2023-01 to 2026-11, spot's
taker buy share against the perpetual's (analytics `cvd` hourly buckets), the stand-in rule:
| Coin | Correlation | Same sign | Spot trades an hour (median) | Verdict |
|---|---|---|---|---|
| BTC | 0.352 | 60.0 % | 1,224 | good (just) |
| ETH | 0.201 | 55.8 % | 644 | poor |
| XRP | 0.105 | 55.8 % | 546 | poor |
| ADA | -0.003 | 50.0 % | 176 | poor |
**Reading:** the third measure tonight with the same answer (Binance's flow 0.10, spot's trade size 0.00 to 0.26,
spot's flow 0.00 to 0.35): who trades and which side they take belong to each market. The full fetch (about 135 hours)
would give spot's own crowd in the choose years, not our market's; our market's flow exists from 2022-03 only (#6, #34).
Not fetched.

## (d) The built series' revision and live freshness (01:17 UTC; `live_and_revision.py`, `live_and_revision.json`)
| Series | Values compared (stored 2026-12-17 against a new call) | Changed | Newest value at 01:17 UTC |
|---|---|---|---|
| S&P 500 (FRED) | 2,511 | 0 | 2026-12-16 (12-17's comes during 12-18) |
| VIX (FRED) | 2,789 | 0 | 2026-12-16 |
| Fear and Greed | 3,237 | 0 | 2026-12-17; the 12-18 value 78 minutes overdue by the API's own count |
| DVOL | 2,093 | 0 | 2026-12-18 (forming; the fetcher keeps closed days) |
| The perpetual's day, 19 coins x 4 columns | 120,493 | **4**: the liquidations of 2026-03-27 on BTC, LDO, NEAR, XRP | 2026-12-18 (forming) |
The 4: the API answers that day differently depending on the query's start (BTC 3.86 from an earlier start, 7.72 asked
from that day, which is the sum of its 24 hourly buckets; the file holds 7.70): an inconsistent day of the API, not a
history rewritten later; building a day from its hourly buckets would avoid it (not done: one day of 1,729).

## (d) Series 7 to 10, and 11 (01:25 to 01:35)
**7 to 10** (the recorder; Kraken Futures' basis, long/short, top traders, book depth; Hyperliquid funding): their
history is the map's checks (first days 2021-07 to 2026-07, 0 holes); none has a choose year on any coin, so no further
check tonight (a find on them can be judged, never chosen).
**11, the dollar, rates, the Nasdaq (FRED; `fred_more.py`, `fred_more.json`).** The revision check, fixed before: today's
values against those published on 2022-01-03 (ALFRED, FRED's archive of past publications), every day of 2016-2021:
| Series | From | Days compared | Revised | Size |
|---|---|---|---|---|
| 10-year yield | 1962 | 1,501 | 0 | |
| 2-year yield | 1976 | 1,501 | 0 | |
| Fed funds | 1954 | 2,192 | 0 | |
| Broad dollar index | 2006 | 1,492 | **1,472** | median 0.002 %, at most 0.05 % |
| Nasdaq composite | 1971 | 1,512 | **617** | median 0.00004 %, one day 0.38 % |
| VIX (in use) | 1990 | 1,511 | 1 | 0.54 % |
| S&P 500 (in use) | | | not measurable: ALFRED serves no vintage (404, its licence) | |
**Reading:** index revisions exist but are rounding-sized; the yields are exact. For the rule (a revised history
leaks), the dollar and the Nasdaq should be read from their vintages; their size could not move a decision.

## (d) Series 12, 13, 15, 38 (01:30 to 01:40)
- **12, FOMC dates:** the Fed's calendar pages give every meeting from 2016 (8 scheduled a year) and 2027's schedule
  already; 2 of 50 meetings in 2016-2021 were unscheduled (2020-03-02, 2020-03-15), known only when held. CPI dates:
  BLS refuses this host (session D). Usable.
- **13, bitcoin's transactions and hash rate (blockchain.com):** daily from 2009, but at 01:30 UTC on 2026-12-18 the
  newest value is 2026-12-08's: **10 days late**: not a live source; the raw chain (#41) would be.
- **15, stablecoins (DefiLlama):** 3,307 days from 2017-11-29 to today's 00:00 row, 0 missing; no past publication kept
  by the source, so revision cannot be measured tonight: **a first vintage saved**
  (`stablecoins_usd_vintage_20261218.csv`) for a later comparison.
- **38, Bitfinex's dollar lending rate** (`bitfinex_lending.py`, `.json`): 3,780 days from 2016-07-31, 12 missing (9 after
  Bitfinex's 2016 hack); moves with our market's funding at 0.29 (weekly level) and 0.30 (weekly changes): a related
  but distinct reading of leverage demand, live at once, 5 choose years. Usable as a market-wide series.

## (d) Series 39 and 36 (01:35 to 01:45)
- **39, CFTC positions on CME bitcoin futures:** 454 weekly reports, 2018-04-10 to 2026-12-14, no week missing. A
  report's positions are a Tuesday's, published the Friday after: a backtest must stamp each at its publication (about
  3.5 days after its date). Usable as a weekly market-wide reading; revision not measured.
- **36, Upbit's won premium** (`upbit_premium.py`, `upbit_premium.json`; the won rate from FRED): 17 of 19 portfolio
  coins listed (not LDO, LTC), from 2017-09-25 (BTC, ETH, XRP, BCH) to 2026-08 (CRV); 0 to 3 missing days, 0 days
  without a trade. **The premium is the same on every coin** (median by year within 0.2 point across coins: 2017 about
  3 %, 2020 about -0.5 %, 2021 about 3.3 %, 2026 0.3 %): the won market's premium, one market-wide value. The 35 to 37
  days beyond 20 % are 2017-2018's boom (real). Usable as a market-wide series; moved to that group of the list.

## The merge with session B's line (02:50 to 03:35; the designer's request of 02:46)
**Branch `night20261218-data-on-market-raw`**, created from this branch's head (`64709989813`), session B's
`night20261218-market-raw` merged at **`80ec93e0825`** (B still adds its live steps: a later merge of its tip will be
small). This branch (`night20261218-data-mechanism`) stays as it is, approvable apart. Merge base: session 3's head
`762984d5b46`.

**What each side changed, and how they were combined** (14 files in conflict, `data_manager.py` merged without one):
| File | B (the run's other coins; the review's D1, D3, D4, D7) | C (the outside series; D2/D5; the data sides) | Combined |
|---|---|---|---|
| `data/data_manager.py` | `register_feed(scope=)`, `_premerge_aux_feeds` falls back to another symbol's rows only for a feed not declared per coin (D1); D7: a 'none' feed after its last row is empty; the per-bar join of several columns at once; the commit mark once per process | `accrue_on_grid` (a rate in force for its source's own period, then empty: D2/D5); agg `'accrue'` accepted | both, untouched (no overlapping lines) |
| `data/feed_registry.py` | the market's three feeds removed; the family `other_coins`; `FEED_SCOPE` | the outside feeds (taker, perpetual, S&P/VIX, DVOL, trade count); funding `accrue` and fill `none` | B's structure + C's feeds; **each of C's feeds given its scope** (taker, perpetual, trade count: per coin; S&P, VIX, DVOL: market-wide) |
| `core/backtester.py` | families registered column by column, with `scope` | a feed fetched from outside read from its file only (`outside_source`) | B's loop + C's file-only rule after the fetcher's creation |
| `backtest/run_protocol.py` | the protocol's `coin_list` | `model_funding` (funding as a cost, off) | both |
| `data/fetchers/__init__.py`, `market_fetcher.py` | `OtherCoinsFetcher`; `MarketFetcher` deleted | C's fetchers | both; `market_fetcher.py` deleted |
| `data/fetchers/other_coins_fetcher.py` | new | | **`outside_source = False` added** (found by the merge's tests: C's rule would have read B's computed feed from a file that does not exist) |
| `strategies/strategy_components.py` | market components rewritten on the raw columns, 2 new, `_market_period` renamed `_list_period` | 8 components of the outside series, `FundingRateComponent(period)` | B's file + C's `FundingRateComponent` + C's 8 classes appended, using `_list_period` (the same rule) |
| tests (`component_harness.py`, `test_aux_feed_localstorage_flag.py`, `test_whale_footprint_fetcher.py`, `test_funding_feed_local_read.py`) | other coins | outside feeds | both; the market's names removed; registry counts updated |
| cards (`data_available.md`, `target_box.py`, `component_catalogue.md`, `idea_category_components.csv`, `components/INDEX.md`) | other coins rows | outside feeds rows | both; the market's three columns' rows removed |
**Two pre-existing tests read D7's rule** (they fail on B's own head too: 4 failed, 1,882 passed in a worktree of
`80ec93e0825`): `test_aux_feed_agg_last_resample` now declares the level it means (`carry_forward`);
`test_aux_feed_fill::test_the_existing_on_off_components_are_unchanged` compares the two fills up to the last reading.
**The review's xfails:** D1, D3, D4 now pass, unmarked, on B's mechanism (a feed's declared scope;
`write_bars_csv(full_precision=)`; `feed_data_sha256` in the manifest's `feeds.data`): the tests were written against
the defect, B's fixes take another form; they now read B's form.

**Then, on the merged branch:**
- **Feed entries for the data sides:** `bitfinex_usd_lending` (market-wide; window 0, last, carry forward, delay 0:
  stamped at its day's end), `us_10y_yield`, `us_2y_yield` (moved into `MacroFetcher.SERIES`; market-wide; stamped
  when FRED publishes), `wiki_views` (per coin, 8 coins; stamped at the end of the next day). The cut test now covers
  15 outside feeds (all pass); a known-at test on real rows (the lending rate's day D - 1 and Wikipedia's D - 2 read by
  the daily bar of D, 80+ days each).
- **Two components** (the components step's standards: catalogue rows, 201 classes; classing rows; build records;
  specs; standard checks passed): `LendingRateLevelComponent` (mean rate over `period`, percent a year: 3.6 / 11.0 /
  31.4 at the 5th / 50th / 95th percentile), `YieldChangeComponent` (`maturity` 2y, 10y or the curve 10y-2y; change
  over `period` in points). A strategy reading each runs through step 4's call (`reads_new_feeds.json`: BTC and ETH,
  2021-01 and 2024-05, a value on every bar, 16 to 66 trades).
- **What steps 1 and 2 then say a strategy reads** (`{{DATA_PROVIDED}}`, rendered by `target_box`): "... derivatives:
  ... its funding paid over each bar ..., and bitcoin's options-implied volatility (DVOL) ...; and the price of
  leverage: the rate traders pay on Bitfinex to borrow dollars for 30 days to trade on margin, at each day's end, for
  every coin; sentiment and news: the market's mood: the Fear and Greed index ...; the attention a coin gets: the views
  of its Wikipedia article each day, read two days after (8 coins: BTC, ETH, LTC, DOGE, XRP, BCH, FIL, ALGO); macro and
  other markets: the other coins of the run's own list ...; the S&P 500, the VIX and the US 10-year and 2-year yields
  at each day's close, read the next trading day; ...". Provided: price, volume, trades and the order book,
  derivatives, sentiment and news, macro and other markets, calendar.
- **D6 is still not built** (designed, `extra_series.md` 4b).

**The proofs on the merged code:**
| Against | Case | Result |
|---|---|---|
| B's head `80ec93e0825` | 4 v8 strategies reading nothing x 2 windows; B's other-coins strategy (BTC, a list of 12, 2 windows) | **same files** (12 or 13 a case; only run ids, times, commit mark apart) (`proof_merge_against_B.json`) |
| C's head `64709989813` | the same 4 v8 strategies | **same files** (`proof_merge_against_C.json`) |
| C's head | a funding strategy, BTC, 1d and 1h, 2021-01 and 2026-01 | trades, metrics, forecasts identical; `bars.csv` differs only in the funding column, now full precision (rounded to 6 decimals it equals C's on every bar): D3; the manifest gains `feeds.data` (the file and its rows' hash): D4 |
**Suites:**
| Suite | C's head | B's head | Merged |
|---|---|---|---|
| the bot (`-n 4`) | 1,928 passed, 0 failed, 3 xfailed | 1,882 passed, **4 failed** (D7 against 4 pre-existing tests) | **1,959 passed, 0 failed**, 16 skipped |
| the cards | 657 passed, 6 failed (pre-existing) | (B's record: 651 passed with `--ignore` runs, the same 6) | 656 passed, the same 6 failed, the same 2 collection errors |
The live tests are in the bot's suite (`test_live_portfolio`, `test_live_other_coins`): passed.

**Run commands for the designer** (from `strategy_designer_v2/steps_cards`, on branch `night20261218-data-on-market-raw`;
themes in `runs/night_20261218/themes/`):
```
python3 orchestration/run_brief/helper/run_brief.py --run n1218_funding_corrected_run --python VENV_PYTHON \
    --theme "$(cat runs/night_20261218/themes/funding_corrected.theme.txt)" --budget 20 --data-use 2
python3 orchestration/run_brief/helper/run_brief.py --run n1218_lending_rate_run --python VENV_PYTHON \
    --theme "$(cat runs/night_20261218/themes/lending_rate.theme.txt)" --budget 20 --data-use 2
python3 orchestration/run_brief/helper/run_brief.py --run n1218_yields_run --python VENV_PYTHON \
    --theme "$(cat runs/night_20261218/themes/yields.theme.txt)" --budget 20 --data-use 2
```

## The lending-rate run's two faults (06:45 to 06:56, the designer's request)
The run stopped after 2 ideas ("no candidate left"). **1. 133-01: 0 trades in every window; 133-02: in position 73 %.**
Not the feed, the component or the units: the regime engine keeps a detector component's history for its own warm-up
and the score regimes' transforms, not the vetoes' (`strategies/regime_engine.py`, phase 2). Both plans put
`standardise` over 90 bars on the rate inside a veto; the engine kept 4 values (measured on both configs), standardise
needs 22 (or 30) past values and returns 0. So 133-01's veto "below 10" fired on 122 of 122 bars and 133-02's "at or
above 10" never fired. The plans were right (standardise gives 10 at the rate's mean). Fix proposed (item 17), not
committed: shared engine code. **2. The wished 'rate against its 90-day mean' was not built in 3 attempts.** Every
attempt failed on `YieldChangeComponent`'s standard check (NameError `_YIELD_MATURITIES`), not on the builder's class:
the components step takes a class's source from its line to the next class, and my constant sat between the two
classes. Fixed (item 16). The same trap holds for older helpers placed under a class (whale constants, 
`trailing_return_stds`, B's `_list_period`, `other_coins`, `coin_moves`): a rebuild of the class above them would
delete them; recommended general fix: the builder's class source stops at the first top-level statement that is not
the class's.

## The engine fix's proof (07:08 to 07:13, written 10:50; the usage limit stopped this session 07:13 to 10:40)
Commit `f047643c781`, alone: the detector's history length counts each veto's transforms (`component_effective_lookback`,
as for the score regimes). Test `tests/test_regime_veto_history.py` on real rows (Bitfinex's lending rate): 2 fail on
the code before, 2 pass after. The commit changes one thing, the history's length, so where the length is the same the
engine runs the same:
- **Every config on disk** (`proof_veto_lookback.py`, `.json`; the engine before taken from git): 2,185 read, 1,795
  with a detector, **1,791 the same length**, 2 not buildable before or after, **2 changed**: night6_indecision
  031-02.g1.b1 (2 to 50) and night6_yearlow 031-02.b1.b2.b2 (365 to 366). The 90 portfolio strategies (`portfolios/*/
  strategies/`, 84 with a detector): 0 changed. The lending run's 2 plans (on its branch): 4 to 91.
- **Same files on rerun** (`proof_veto_runs.py`, `.json`; step 4's exact call in a tree before the commit and in this
  one, windows 2021-01 and 2023-01): v8's 4 strategies of the night before's proof, **46 of 46 files the same**.
- **The 4 that change**, BTC 1d, the same two windows (trades; net return %; Sharpe):
| Config | Before | After |
|---|---|---|
| lending 133-01 (short a fall when the rate is high) | 0 and 0 trades | 16 (+2.4 %, 1.48) and 18 (-9.7 %, -2.90) |
| lending 133-02 (long, rate below its mean) | 27 trades (+10.5 %, 2.72); the other window gave no result | 27 (+6.2 %, 3.36) and 18 (+25.7 %, 2.64) |
| night6_indecision 031-02.g1.b1 | 0 and 0 trades | 2 (+6.3 %, 3.44) and 5 (-1.0 %, -0.65) |
| night6_yearlow 031-02.b1.b2.b2 | 20 and 26 trades | the same files, 13 of 13 (history 365 to 366: the extra value changes nothing here) |
- **Bot suite at the head:** 1,969 passed, 8 skipped, 0 failed.
- **The 2 old configs and the portfolios:** neither is held by a portfolio (`trading-bot/portfolios`, v8 to the live
  files in this checkout: 0 references); both were rejected at step 6 ("not profitable enough", `07c_rejected`), so
  their verdicts were made on a silent 0 (031-02.g1.b1 traded 0 times where it should have traded) but no paying book
  is built on them. Whether they sit in session A's pool of 197 books: not found in this checkout (rejected ideas are
  not paying books); A's list not read.
- **The silent 0 in general:** yes, it is the engine's behaviour, not one case: `standardise` short of its history
  returns 0.0, `zscore` and `ratio_to_mean` return 0.0 on a flat or one-value history, `percentile` and `ema` read a
  shorter history than meant; only `vol_target` refuses. Written as a fault for the operator: topic 77
  (`topics/77_a-transform-without-its-history.md`), recommended rule "a transform without its history gives no value
  (the bot holds, counted), never 0"; not built.

## After the merge (03:40 to 03:45, then 05:48 on; the usage limit stopped every session from 03:37 to 05:40)
- **#42, scheduled events on the venue (Kraken's status page)** (`kraken_events.py`, `kraken_events.json`): 46 pages,
  4,093 incidents; on the 24 live coins 132 scheduled events from 2018-11-14 (most are deposit, withdrawal or funding
  maintenance), 14 network events (BTC 5, ETH 2, FIL 2, BCH 2, ATOM 2, INJ 1). Announced before the planned start on
  132 of 132 (median 10.5 hours ahead); **rescheduled after the announcement on 69 of 132**: a backtest must read each
  event at its announcement minute with the planned time as it stood then, never today's planned time. Verdict: a
  candidate, not built: 14 network events in 8 years are too few for a per-coin idea.
- **Wikipedia's publication, measured** (the probe, every 15 minutes): 2026-12-17's views absent at 01:32 UTC on 12-18,
  present at 03:47 (between, Wikimedia refused this host): a day is known 2 to 4 hours after its end; the feed's stamp
  (the end of the next day) keeps a day of margin.
- **A Wikipedia run** (the designer's item 3; theme `runs/night_20261218/themes/wikipedia.theme.txt`): the feed exists for
  8 coins only, so a run tests only its drawn coins that have one. Three run names were tried for their draw (the draw
  depends on the name; the criterion was data only, never a result): `n1218_wiki_views_run` 3 of 12 (BCH, DOGE, LTC),
  `n1218_attention_run` 5 (ALGO, DOGE, FIL, LTC, XRP), **`n1218_wikipedia_run` 5 (BCH, DOGE, ETH, LTC, XRP)**, the
  larger coins, each with views from 2015-2017. **What it can show:** whether a coin's attention leads its own next
  move on 5 large coins, chosen on 2016-2021 and judged from 2022; **what it cannot:** smaller coins (no clean article
  history), the 7 other drawn coins (their windows are not run: "the dates were not fetched"), so a find trades live on
  8 coins at most. Researchable, narrowly:
  `python3 orchestration/run_brief/helper/run_brief.py --run n1218_wikipedia_run --python VENV_PYTHON --theme "$(cat runs/night_20261218/themes/wikipedia.theme.txt)" --budget 20 --data-use 2`
- **#17, gold (PAXG on Kraken):** daily from 2019-10-29, 0 missing days; hourly thin (4,233 hours without a trade).
  Against Coinbase's PAXG (from 2025-05 only): median gap 0.036 %, 0 days beyond 2 %; against gold itself not measured
  (no free gold history reachable: FRED's series discontinued, Yahoo refuses this host). Not built: the run's other
  coins read only the run's list, where PAXG is not; a market-wide feed of its close would be the way (2 choose years).
- **#35, Binance's listing and delisting announcements** (06:20): 2,777 titles read, **125 events on our coins from
  2017-09-28**, each with Binance's own publication minute (26 spot listings, 47 futures contracts, 2 delistings, 50
  others); a median of 4 events a coin in the choose years (LDO 0, DOT 9). An event study of its own, not a feed; not
  built (`binance_events.py`, `.json`).
- **#40, GDELT** (06:20): the 15-minute files are reachable from 2015-02-18; a quarter hour is listed within minutes
  (one sample); about 1,000 articles a file, 0 to 10 naming bitcoin (5 files). The full history is about 400,000 files
  to scan; GDELT's ready timeline (its DOC API) **failed at this host's proxy twice** (the tunnel closed): listed for
  the operator. Not built.
- **#41, raw blocks (Blockchair's daily dumps)** (06:20): BTC, BCH from 2009, LTC 2011, DOGE 2013, ETH 2015, all to
  yesterday; a block's counts, totals, fees and coin days destroyed; about 100 kB/s without a key (BTC's history under
  an hour, ETH's many hours). 5 of 24 coins: a market-wide reading or an idea of its own. Not built.
- **Not checked further, with the reason:** #34 the venue's market history (session D sampled it: every execution
  from 2022-03-23, check years only).
