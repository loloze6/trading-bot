# Re-check: the cards corrected on 2026-12-18, against today's code (2026-12-21)

Read-only. Branch `f1221-clean-up` (head `33fdd83ad24`). Paths are from `strategy_designer_v2/steps_cards/`. "Line" = the
card's line today. Method: `git diff 1ba472b8d50..HEAD` on each helper named in the ask; each card read whole (or, for
the long orchestration cards whose helpers did not change, grepped for the facts the new code changed); tests counted
with `pytest --collect-only -q` on the scratch folder venv. Measured with read-only calls: `target_box.available_information()`,
`coins.testable_counts` / `coins.testable` (detector warm-up), `analyse.COINS`. Two test files also **run** (no write):
`reasoning/judge/helper/test_judge.py` 12 passed, `reasoning/replay/helper/test_part_sizing.py` 7 passed.

What changed in the code since 2026-12-18, in one table (the source of most rows below):

| Change | Commit | Code |
|---|---|---|
| A new final draw: final group ICP, CVX, QNT, MANA; the old 7 joined the portfolio group (35 coins); the common records stay on 25 coins (`RECORDED`, `common_record_coins()`) | `d1b2996c5e7` | `common/coins.py:26-66` |
| Every reader of the common records uses `common_record_coins()` (not `portfolio_group()`) | same | `common_record.py:247`, `forward_record.py:237`, `portfolio_book.py:110`, `check.py:40` |
| A record's per-period files packed into `<record>/periods.zip` (lossless), every reader reads loose or packed | `19649f54f09`, `1095faa1669` | `common/record_files.py`; `run_backtest.py:408-410`; `common_record.py:150` |
| The run's list of coins carried to the engine (`coin_list` in the protocol); other coins' candles as a feed family | `a32f3d6902c` | `run_backtest.py:127-145,206-216,358-359`; `common_record.py:112-114` |
| "Provided" = handed to a strategy: handed bar columns + feeds holding values (funding, fear and greed, other coins, sp500, vix ...); the steps' data text rendered by code (`{{DATA_PROVIDED}}`, `{{DATA_RULE}}`) | `762984d5b46`, `fa69fff7868` | `target_box.py:152-295`; `lib.py:206-230` |
| The catalogue's "other assets" row derived from the same rule; a feed file the engine reads on the venue is "read" | `762984d5b46`, `e58c9be75c8` | `catalogue.py:65-81,121-134` |
| Question 3 of the category: "other assets at the same time" when a component's information is macro and other markets | `fa69fff7868` | `idea_category.py:30-32,129` |
| The live file's tests read the records the file was made on (`live_file_records.pinned()`) | `87b743f9098` | `test_judge.py:100-106`, `test_part_sizing.py:39-75`, `test_portfolio_book.py` |
| Feeds: D3 feed columns at full precision in `bars.csv`; D4 `manifest.json` `feeds.data` (per feed, the hash of its rows) | `c673519fdb5` | `trading-bot/reporting/run_artifact.py`, `core/backtester.py` |
| The data: 66 Kraken coins with daily and hourly files (`coverage.yaml`) | `da444b6fb8a` and earlier | `trading-bot/local_data/` |

## Counts

| Card | Not true today | Missing from the card |
|---|---|---|
| reasoning/README.md | 0 | 0 |
| reasoning/facts/card.md | 1 | 0 |
| reasoning/why/card.md | 0 | 0 |
| reasoning/need/card.md | 0 | 0 |
| reasoning/direction/card.md | 0 | 0 |
| reasoning/check/card.md | 0 | 0 |
| reasoning/comparison/card.md | 0 | 1 |
| reasoning/judge/card.md | 3 | 0 |
| reasoning/replay/card.md | 1 | 0 |
| reasoning/information/card.md | 8 | 1 |
| orchestration/README.md | 3 | 1 |
| orchestration/unseen_test/card.md | 1 | 0 |
| orchestration/ideas_similarities_check/card.md | 0 | 0 |
| orchestration/common_record/card.md | 5 | 1 |
| orchestration/forward_record/card.md | 3 | 0 |
| orchestration/night_merge/card.md | 1 (Open) | 0 |
| orchestration/portfolio_analysis/card.md | 1 | 0 |
| orchestration/regime_or_strategy/card.md | 0 | 0 |
| orchestration/research_loop/card.md | 0 | 0 |
| run_viewer/card.md | 0 | 1 |
| 04_backtest/card.md | 3 | 2 |
| 05_verification, 06_profitability, 07a-07g card.md | 0 | 0 |
| 07_common/card.md | 1 | 1 |
| common/data_use.md | 8 | 0 |
| common/unseen_dates.md | 1 | 0 |
| common/unseen_coins.md | 1 | 0 |
| common/regime.md | 0 | 0 |
| common/target_box.md | 1 | 1 |
| common/idea_category.md | 0 | 1 |
| common/direction.md | 2 | 0 |
| common/theme.md | 0 | 0 |
| common/backtest_record.md | 0 | 3 |
| common/idea_definition.md | 0 | 0 |
| **Total** | **44** | **13** |

Test counts the cards give, checked (all true): need 5, direction 4, check 4 + in_run 4, judge 12, replay 7 + 36,
comparison 51, unseen_test 6, night_merge 21. What changed is whether they **pass** (judge, replay: below).

## reasoning/facts/card.md
| Line | Sentence | What is true today | Evidence |
|---|---|---|---|
| 12-13 | "the sizing's frame: its books on the portfolio group's coins" | on the 25 coins of the common records (`common_record_coins()`); the portfolio group is 35 coins since 2026-12-18 | `portfolio_book.py:110`; `coins.py:50-66` |

## reasoning/comparison/card.md
| Line | Sentence | What is true today | Evidence |
|---|---|---|---|
| 21-22 (missing) | trades read from "the engine's `trade_diagnostics.json.gz`" | read loose or from the record's `periods.zip` (`record_files`) | `compare.py:326-332` |

## reasoning/judge/card.md
| Line | Sentence | What is true today | Evidence |
|---|---|---|---|
| 4-6 | "On 2026-12-18, 11 of its 12 tests pass (`test_the_frame_sizes_today_as_the_live_file` fails ...; cause not investigated)" | 12 of 12 pass: since 2026-12-20 the test reads the records the live file was made on (`live_file_records.pinned()`, the operator's option B); the cause was 001-01.a1.c1's common record rerun on 2026-12-15 | run today: 12 passed; `test_judge.py:100-106`; `common/live_file_records.py:1-12` |
| 42-43 | "A test checks that today's weights give the live file's figures (it fails on 2026-12-18: Status)" | it passes, on the pinned records | same |
| 147-148 | "**`add` on the 5 final coins:** a candidate has records on the 19 common coins only" | the 5 coins (XLM, SOL, UNI, LINK, SHIB) are no longer final coins: they joined the portfolio group on 2026-12-18 but have no common record (19 of v8's 24 coins have one: measured) | `coins.py:24-28,56-66`; v8's `portfolio.json` `coins` |

## reasoning/replay/card.md
| Line | Sentence | What is true today | Evidence |
|---|---|---|---|
| 4-7 | "41 of the 43 tests pass (2 of `test_part_sizing.py` fail ...; cause not investigated)" | 43 of 43 pass: the sizing part's fixtures read the pinned records since 2026-12-20 | run today: `test_part_sizing.py` 7 passed; `test_part_sizing.py:39-75` |

## reasoning/information/card.md
| Line | Sentence | What is true today | Evidence |
|---|---|---|---|
| 15 | "`trading-bot/data/data_manager.py:1249`, the engine's loader" | the `local_data` line is now 1502 | `grep -n local_data data_manager.py` |
| 36 | "One more row says whether a strategy can read other assets at the same time (question 3), with the line that says so" | derived, no line: "yes" when "macro and other markets" is among the information provided (`target_box.available_information`); `lines: []` | `catalogue.py:70-80` |
| 47, 61-62 | `read_by_the_workflow`: "yes when one of its files is on the workflow's venue and its feed is not dropped there" | also yes for a file the engine's own fetcher names for a feed on that venue (`target_box.feed_files`: `krakenfutures_<SYMBOL>_funding_1h.csv` on Kraken) | `catalogue.py:121-134` |
| 64-66 | rule 6: "no while the engine runs one symbol per backtest (`launcher.py` ...) and an idea is about one coin (`idea_definition.md`, line 8). The row quotes both lines" | the rule is the steps' own: yes when "macro and other markets" is provided; today it is (the other coins of the run's list, sp500, vix); the two quoted lines are no longer read (`OTHER_ASSETS_LINES` removed); `idea_definition.md` line 8 is `{{DATA_RULE}}` | `catalogue.py:70-80`; measured `available_information()` = price, volume, trades and the order book, derivatives, sentiment and news, macro and other markets, calendar |
| 68 | "'macro and other markets' is the 'other assets' row (another coin is the only such data on disk)" | `fred_SP500_1d.csv`, `fred_VIXCLS_1d.csv` (and the US yields) are on disk, classed "macro and other markets" | `local_data/`; `data_available.md` table rows `sp500`, `vix` |
| 70-75 | "The columns `data_available.md` does not class yet: funding_rate, mark_price, fear_greed" | `funding_rate` and `fear_greed` are classed in `data_available.md` (2026-12-17); only `mark_price` is not | `data_available.md` table |
| 111-112 | Open 1: "Add the three rows above to `data_available.md`'s column table ... Until then they live here" | two of three done (funding_rate, fear_greed) | same |
| 113-115 | Open 2: "The funding on disk is Binance's (AVAXUSDT, SOLUSDT) ... and the Kraken venue drops the feed anyway" | Kraken Futures funding for 48 coins is on disk (`krakenfutures_<SYM>_funding_1h.csv`), read by the backtest on Kraken; the venue drops no feed since 2026-12-17 | `local_data/`; `catalogue.json` `workflow_venue.drop_feeds: []`; `venue_resolver.py:45-52`; `b696186f6af` |
| 20-21 (missing) | Input: the venue from `run_backtest.py` and `venue_resolver` | it also reads `common/target_box.py` (`available_information`, `feed_files`, `workflow_venue`: one definition with the steps) | `catalogue.py:65-81,121-122` |

## orchestration/README.md
| Line | Sentence | What is true today | Evidence |
|---|---|---|---|
| 18 | `common_record`: "its plan, config unchanged, on every portfolio coin over the research windows" | on the 25 coins of the common records (`common_record_coins()`); the portfolio group is 35 since 2026-12-18 (the 10 new ones wait for coins.md Open 3) | `common_record.py:247`; `coins.py:56-66` |
| 19 | `combine` status: "versions v1 to v24 ...; one final test made" | v1 to v27 plus `a1218_today`, `a1218_distinct_bets`; two final tests (`final_XLM-...-SHIB`, `final_ICP-CVX-QNT-MANA`, 2026-12-18, done) | `combine/portfolios/`, `combine/final_tests/` |
| 25 | `portfolio_rule_judge`: "walk-forward on the 25 portfolio coins" | the 25 coins of the common records (not the portfolio group, 35) | as line 18 |
| 14 (missing) | `select_next` row | omits "the run's subject first" (a discovery's ideas after the run's own briefs, 2026-12-18) and corrected data (an idea whose record read corrected rows is a candidate again) | `select_next.py:20-23,194`; `corrections.py` |

## orchestration/unseen_test/card.md
| Line | Sentence | What is true today | Evidence |
|---|---|---|---|
| 124 | "with `--coins`, the plan's folds on up to 13 other coins" | up to 60 for a 6-coin plan: `coverage.yaml` lists 66 Kraken coins | `unseen_test.py:37-61`; `coverage.yaml` |

## orchestration/common_record/card.md
| Line | Sentence | What is true today | Evidence |
|---|---|---|---|
| 6, 27 | "on every portfolio coin" | on the 25 coins of the common records; the portfolio group is 35 | `common_record.py:2-3,247` |
| 16 | "The coins: `common/coins.py`, `portfolio_group()` (25 coins; the final group left out)" | `common_record_coins()` (25: `RECORDED`); `portfolio_group()` is 35 | same; `coins.py:50-66` |
| 66-67, 71 | the record's layout "`<SYMBOL>/wK/, <SYMBOL>/windows/`"; "the windows' large files (`wK/*.gz`) stay local" | since 2026-12-20 a new record's per-period files (manifest, metrics, forecast distribution, engine log, protocol summary, trade diagnostics) are packed in `<record>/periods.zip` (committed); `wK/bars.csv.gz`, `trades.json.gz` stay loose and local. 0 records packed yet | `common_record.py:150`; `record_files.py:1-20`; `find -name periods.zip` = 0 |
| 107-108 | "the coins come from `portfolio_group()`, which leaves them out" | from `common_record_coins()` | `common_record.py:24-26,247` |
| 144-147 | "a record of a book that is not `paying` is in no portfolio version (`update.py` reads the paying books only)" | the rules in force since 2026-12-20 (`distinct_bets`) admit Calmar-only books that have a common record | `update.py:68,94-98` |
| 98-99 (missing) | "Step 4 is step 4's own code (`protocol` and `run_part`, unchanged)" | each call now carries the record's whole coin list (left-out coins included) for a strategy that reads the other coins | `common_record.py:112-114` |

## orchestration/forward_record/card.md
| Line | Sentence | What is true today | Evidence |
|---|---|---|---|
| 23 | "Portfolio coins: `common/coins.py`, `portfolio_group()`: 25 coins" | `common_record_coins()`, 25 coins; the portfolio group is 35 | `forward_record.py:16,23,237` |
| 83-84 | "the coins come from `portfolio_group()`" | from `common_record_coins()` | same |
| 123, 125-126 | the engine's files "`<SYMBOL>/w1/`, ... the windows' large files stay local, as in every record" | the runner (`common_record.backtest`) now packs the per-period files into `periods.zip` | `common_record.py:150` |

## orchestration/night_merge/card.md
| Line | Sentence | What is true today | Evidence |
|---|---|---|---|
| 99-100 | rule 8's values "on the daily bars of every non-final coin (`common/coins.md`; the final coins never)" | **Open:** the code keeps its own copy of the old final group (`FINAL = ("XLM", "SOL", "DASH", "UNI", "LINK", "FET", "SHIB")`): it reads ICP, CVX, QNT, MANA (today's final coins) and skips 7 portfolio coins | `night_merge.py:56,356-361`; `coins.py:28` |

## orchestration/portfolio_analysis/card.md
| Line | Sentence | What is true today | Evidence |
|---|---|---|---|
| 25-26 | "the 25 portfolio coins" | the 25 coins of the common records; the portfolio group is 35 | `coins.py:56-66` |

## run_viewer/card.md
| Line | Sentence | What is true today | Evidence |
|---|---|---|---|
| 65, 81-83 (missing) | the book by window from `metrics.json`, dates from `manifest.json` | read loose or from the record's `periods.zip` (`period_json`, `record_files`) | `build_page.py:18,36-42,175-180` |

## 04_backtest/card.md
| Line | Sentence | What is true today | Evidence |
|---|---|---|---|
| 157 | "the repository holds Kraken caches for 48 coins daily and 41 hourly" | 66 daily, 66 hourly | `coverage.yaml`; `ls kraken_*_1d.csv` = 66, `_1h` = 66 |
| 32-35, 88-93 | per coin and window `wK/` holds `metrics.json`, `manifest.json`, `forecast_distribution.csv` (committed), the call's files in `fold_<X>/` or `windows/` | since 2026-12-20 those six per-period files of a new record are packed in `<plan id>/periods.zip` once its windows ran; bars and trades stay in `wK/` (local) | `run_backtest.py:408-410`; `record_files.py:1-27` |
| 112 | why the parallel coins cannot leak: "each runs in its own processes, which read only that coin's bars and the aux feeds" | a config that reads the other coins of its run's list also reads their candles (the `other_coins` feed family, raw, built from the coins' files) | `data/other_coins.py`; `strategy_components.py:14960-14990` |
| 106-108 (missing) | how it runs | every call's protocol carries the run's list (`coin_list`: the record's coins), passed to the engine | `run_backtest.py:127-145,358-359` |
| 33 (missing) | `bars.csv.gz`: prices, forecast, components, position, value | also the registered feeds' columns at full precision (D3) and `other_<field>_<k>` when the config reads them; `manifest.json` also holds `feeds.data` (D4) | `c673519fdb5`; `backtest_record.md:32-35` |

## 07_common/card.md
| Line | Sentence | What is true today | Evidence |
|---|---|---|---|
| 129-131 | `COINS` "names 19 coins; the 29 other coins with daily data cannot be proposed" | 22 coin names (and non-coins: VIX, FRED, API, US, SHA, PAIR, OHLCV, DVOL); 44 of the 66 coins with daily data cannot be proposed | `analyse.py:210`; measured `analyse.COINS` |
| 137 (missing) | "shared files are pasted where a prompt names them (`{{NAME}}`)" | also texts rendered by code: `{{DATA_PROVIDED}}`, `{{DATA_RULE}}` (inside `idea_definition.md`), from the information provided | `lib.py:206-230` |

## common/data_use.md
| Line | Sentence | What is true today | Evidence |
|---|---|---|---|
| 26 | "Category: payments, platforms, privacy, finance, infrastructure, AI, meme" | eight: also "applications" (BAT, MANA) since 2026-12-18 | `coins.py:17-24` |
| 42 | Portfolio group: "every candidate's common record ... every coin not in the final group" | common records on 25 coins (`RECORDED`), the group is 35; the 10 that joined wait for every record's extension (coins.md Open 3) | `coins.py:56-66` |
| 50 | "step 9 then measures every candidate on all the portfolio coins" | on 25 of the 35 | same |
| 61-64 | "**AI has no drawable coin** (TAO is its only portfolio coin): no research run tests an AI coin until one has the history" | FET (AI) is a portfolio coin since 2026-12-18 and drawable; today 31 of 35 portfolio coins are drawable (not: SUI, ONDO, TAO, PEPE) | measured `coins.testable_counts`/`drawable` (need 7) |
| 69-73 | "**Only 9 coins have a usable window before 2022** ... never shows a finance, infrastructure, AI or meme coin" | 16 portfolio coins have one (also XLM, DASH, LINK, BAT, DOGE, ALGO, TRX); infrastructure (LINK), meme (DOGE) and applications (BAT) appear | measured `coins.testable` with the detector's warm-up |
| 136-137 | Not covered: "a feed's values (the digest is of the bars only; a feed's change ... is not yet in the records)" | each window's `manifest.json` records the hash of each feed's rows since 2026-12-18 (D4, `feeds.data`); the corrections check still compares the bars only | `c673519fdb5`; `corrections.py:55-70` |
| 154 | step 9: "**all portfolio coins**, the 32 windows" | the 25 common-record coins | `common_record.py:247` |
| 157 | step 11: "the version on the portfolio coins" | on the common records' 25 coins | `portfolio_book.py:110`; `update.py` |

## common/unseen_dates.md
| Line | Sentence | What is true today | Evidence |
|---|---|---|---|
| 51 | `unseen_2026`: "the 48 Kraken coins with daily files" | 66 | `coverage.yaml` |

## common/unseen_coins.md
| Line | Sentence | What is true today | Evidence |
|---|---|---|---|
| 8 | "the Kraken coins of the data (48 coins with daily files today)" | 66 | same |

## common/target_box.md
| Line | Sentence | What is true today | Evidence |
|---|---|---|---|
| 34-35 | the share "on the 25 portfolio coins, 2016-2026: the coins and days of the common records" | the common records' 25 coins; the portfolio group is 35 | `target_box.py:433-447`; `coins.py:56-66` |
| 4 (missing) | "Code: `common/target_box.py`" (the box) | the file also holds the data's derived picture: `available_information`, `handed_bar_columns`, `feed_columns`, `workflow_venue`, `feed_files`, `data_text` (documented in `data_available.md`) | `target_box.py:152-295` |

## common/idea_category.md
| Line | Sentence | What is true today | Evidence |
|---|---|---|---|
| 92-94 (missing) | Information from the columns: "funding → derivatives; Fear and Greed → sentiment and news; a trades feed → ..." | no rule for the other coins' columns, sp500, vix, US yields (macro and other markets), which today's components read; question 3 (line 118) is applied by code | `idea_category.py:30-32,129`; `data_available.md` table |

## common/direction.md
| Line | Sentence | What is true today | Evidence |
|---|---|---|---|
| 169-171 | "**Since 2026-12-06 none of these two: no strategy reads another asset's bars (`data_available.md`)**" | since 2026-12-18 a strategy reads the other coins of its run's list; "macro and other markets" (and derivatives, sentiment and news) are provided, so they can be kept | `data_available.md` "The information the data provides"; measured `available_information()` |
| 183-184 | "**no component of the bot reads another coin today**: a kept 'other coins' idea needs the components step to build one" | five components read the other coins (`consumes_feeds = ("other_coins",)`) | `strategy_components.py:15039,15084,15136,15185,15236` |

## common/backtest_record.md (nothing false; three omissions)
| Line | What is missing | Evidence |
|---|---|---|
| 9-37 | the registered feeds' columns in `bars.csv` (funding_rate, fear_greed, the lending rate, ...), at full precision (D3), when the config reads them | `c673519fdb5` |
| 39-40 | `manifest.json` `feeds.data`: per feed, its source and the hash of the rows attached (D4); `feeds.other_coins` is named at 34 | same |
| 1-7 | a record's per-period files (manifest, metrics, ...) may be inside `periods.zip`; read through `common/record_files.py` | `record_files.py` |

## Cards checked with nothing to report
reasoning/README, why, need, direction, check (functions and tests as listed; `portfolio_file` matches section 9);
ideas_similarities_check (only the manifest read changed); regime_or_strategy; research_loop (its dated counts stay
dated); 05, 06, 07a-07g (their helpers unchanged since the base); regime.md, theme.md, idea_definition.md.

## Found, not documentation (faults in code or rules; not fixed)
| # | What | Evidence |
|---|---|---|
| h1 | **night_merge keeps its own copy of the old final group**: rule 8's value check reads today's final coins (ICP, CVX, QNT, MANA) and skips 7 portfolio coins. Same stale copy in `live_preparation/sizing_factors_proof/drive_components.py:13` | `night_merge.py:56,356-361` |
| h2 | **A Calmar-only book of a new run never gets a common record**: `run_idea` calls step 9 for paying books only, while the rules in force (distinct_bets, 2026-12-20) admit Calmar-only books with a common record; the night's 3 were made by hand (`ed27b447f89`) | `run_idea.py:346-354`; `update.py:68,94-98` |
| h3 | **The committed information catalogue is stale**: built 2026-12-17 01:27 (`8664755ed6b`), before the rule change of 02:53 (`762984d5b46`); it says "macro and other markets: no" quoting the launcher line, and sentiment "no"; today's code gives yes for both | `catalogue.json` `other_assets`; measured `available_information()` |
| h4 | **The replay's admission part replays brief_order**, not the rules in force: it calls `update.select` with no `parts`, so `combine.choose` uses `PARTS_TODAY` (paying, brief order, rule 5). Same family as g1 and g2 | `replay/helper/parts/admission.py:163-171`; `combine.py:190,213` |
| h5 | **`unseen_test --coins` reads the final coins**: its coins are every Kraken coin of `coverage.yaml` (66, ICP, CVX, QNT, MANA included); called by hand only | `unseen_test.py:37-61` |
| h6 | **No record is packed yet** (0 `periods.zip` on disk or in git): the pack runs only on records step 4 or step 9 make after 2026-12-20; every card's loose layout is still what is on disk | `find . -name periods.zip` |
| h7 | **The corrections check ignores the feeds** although each manifest now holds their rows' hash (D4): a corrected funding or fear-greed file is not detected | `corrections.py:55-70`; `run_artifact.py` `feed_data_sha256` |
| h8 | g5's numbers today: `analyse.COINS` holds 22 coin names plus 8 words that are not coins; 44 of 66 coins cannot be proposed | `analyse.py:210` |
| h9 | the why's records tool builds on `portfolio_group()` (35 coins today), wider than the frame it is read on (25 coins); harmless for the chain (the why reads only the frame's coin-days), but 10 coins' engine time for nothing on a rebuild | `runs/why_records/why_records.py:40` |
