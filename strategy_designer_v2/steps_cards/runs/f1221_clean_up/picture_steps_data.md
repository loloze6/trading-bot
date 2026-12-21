# Audit: steps 1-3 and the data cards against the code and files (2026-12-21)

Read-only, branch `f1221-clean-up` at `0463b190fbd`. Paths relative to `strategy_designer_v2/steps_cards/` unless they
start with `trading-bot/`. "(earlier)" = a row of the audit of 2026-12-17 (`night20261218-clean-up:.../picture_steps_common.md`)
that is still not fixed. Measured today: `trading-bot/local_data/` holds **66** Kraken coins with daily, hourly and 4h
files (`coverage.yaml`: 66 `kraken_*USD_1d`); 48 funding files, 48 perpetual-analytics files, 48 Binance taker files,
8 Wikipedia files. `target_box.available_information()` today: price, volume, trades and the order book, derivatives,
sentiment and news, macro and other markets, calendar; unclassed none. Tests in scope: `pytest --collect-only -q
01_brief 02_ideation 03_test_plan common` = 116 collected (no card states a test count).

## 01_brief/card.md (6)
| line | sentence (short quote) | what is true today | evidence |
|---|---|---|---|
| 12 | "'not researchable' … when the request can only be met by a theory about several coins moving together" | The prompt says "not-researchable" when the theory rests on **what a strategy cannot read**. The list is made by code: on-chain, who traded, the order book, basis, each coin's own options, the news, one named coin's bars, a coin outside the run's list. Reading several coins of the run's list together is now readable. | `01_brief/helper/system_prompt.md:3`; `common/target_box.py:277-295` (`data_text`) |
| 123 | "About one coin at a time: what one coin's own prices and volumes do … A relation between coins cannot be tested: each coin is tested on its own bars only. Such a request gets 'not researchable'" | A strategy on a coin reads price, volume, the perpetual's flow, funding, open interest, liquidations, DVOL, the lending rate, Fear and Greed, Wikipedia views (8 coins), the run's other coins read together, S&P 500, VIX, yields and the calendar. Only a **named** other coin, or a coin outside the list, cannot be read. | rendered `DATA_PROVIDED` (run today); `common/data_available.md:25-34` |
| 111, 119 | "The index and the source are pasted into the call"; "Prompt: helper/system_prompt.md" | The card does not say this. The system prompt also holds `{{DATA_PROVIDED}}`, the data block that `lib.rendered_text` → `target_box.data_text` builds from `data_available.md` and from what the files provide. It changes when data is added, with no edit to the card. | `system_prompt.md:3`; `common/lib.py:206-230` |
| 64 | "full_data_run/, hourly_run/, validation_run/ the briefs of a named run" (earlier) | These are only examples. There are 104 `*_run` folders, which are copies made by `run_brief`. | `ls -d 01_brief/*_run \| wc -l` |
| 72 | Example "`briefs/004_bitcoin-leads-altcoins-lagged-response.md`" (earlier) | The file is `briefs/004_large-coins-lead-small-coins.md` | `ls 01_brief/briefs/004*` |
| 88-92 | "`run_brief` calls this step with `--run` (only for a boxed run …) … one note … (`theme_note`)" (earlier) | `--run` is passed when the run has a direction (a box and/or kinds) **or** a data use. The note holds the whole direction: box, lacking kinds and kinds. | `orchestration/run_brief/helper/run_brief.py:106`; `common/target_box.py:60-67` |

## 02_ideation/card.md (9)
| line | sentence (short quote) | what is true today | evidence |
|---|---|---|---|
| 134 | "About one coin at a time: what we would see in one coin's own bars. A consequence that needs two coins at once is not an idea here" | The idea definition's rule is rendered by code (`{{DATA_RULE}}`): "what we would see in what a strategy reads of that coin (price, volume, trades and the order book, derivatives, sentiment and news, macro and other markets, calendar)". It excludes only one named coin's bars and coins outside the list. | `common/idea_definition.md:8`; `target_box.data_text` (`DATA_RULE`) |
| 114, 125 | "The brief and the index are pasted into the call"; "Prompt: … with the definition of an idea" | The system prompt also holds `{{DATA_PROVIDED}}` and `{{REGIME}}`, and the idea definition holds `{{DATA_RULE}}`. All are rendered by code. The card does not mention them. | `02_ideation/helper/system_prompt.md:6-10`; `lib.with_common` |
| 114 | "It refuses only a major deviation: a block without its idea or its consequence, or a field over 300 words" | It also refuses a missing or unknown `side:` line, a `regime:` line that names no regime, and an answer with no block and no `already-indexed` line. | `02_ideation/helper/make_ideas.py:62-70` |
| 39 | "The brief's header lines … venue, instruments, bar, period, source, whichever the brief has. Not its `side:` line" | Every header line except `side:` is copied, including a boxed brief's `regime:` line | `make_ideas.py:108-109`; `01_brief/helper/make_brief.py:22` (`regime` key) |
| 29 | "`../topics/49_ideas-name-their-regime.md`" (earlier) | No such file. It is `topics/49_ideas-name-their-market-profile.md` | `ls topics/49*` |
| 89, 98 | "`ideas/` created by the helper (default)"; example "`ideas/001-01_rsi-high-extreme-gives-back.md`" (earlier) | No `02_ideation/ideas/` folder and no such file exist | `ls 02_ideation` |
| 100-103 | example header with `brief:` and `instruments:` only (earlier) | Every idea file has a mandatory `side:` line, and a `regime:` line when the idea names a regime | `make_ideas.py:65-67,118` |
| 96, 109 | "Index line format: `… [the brief's market lines]`" (earlier) | The bracket also holds the idea's own `bar:`, `regime:` and `side:` | `make_ideas.py:121` |
| 120-123 | "In a run with a target box … one note … Without a box the request is byte for byte as before" (earlier) | The note holds the run's whole direction (box, lacking kinds, kinds). A run given kinds but no box also changes the request. | `make_ideas.py:89`; `target_box.py:60-67` |

## 03_test_plan/card.md (7)
| line | sentence (short quote) | what is true today | evidence |
|---|---|---|---|
| 9 | "(With the strategy config guide, the component catalogue, `backtest_record.md` and `measures.md` …)" | `forecast.md` and `regime.md` are also pasted into the system prompt | `03_test_plan/helper/make_test_plan.py:262-267` |
| 11 | "Step 3 reads only these fields of the idea file: `brief`, `instruments`, `bar`, `period`, `Idea:` and `Consequence:`" (earlier) | It also reads the idea's `regime:` line, and the brief's `side:` line | `common/lib.py:259`; `make_test_plan.py:230-233,299` |
| 76 | "BTC, ETH, LTC, XMR, XRP, ZEC (the cached coins with data in all four folds)" | The default is still these six (`DEFAULT_DATA`). The reason given is no longer true with 66 coins' files: by first and last day, BCH, DASH, ETC and XLM also span all 24 fold windows (10 coins). With the one-day hole rule there are 8 coins (BCH, DASH, ETC added; XRP and XLM have a longer hole). | `make_test_plan.py:32`; `trading-bot/config/folds.yaml`; measured with `coins.dates`/`longest_hole` |
| 34 | "untestable: a part needs … another coin, data not in the coin's own bars or feeds" | Not false for a **named** coin. But the card does not say that a strategy now reads the other coins of its run's list together, and market-wide series. Steps 1 and 2 are told they can. Open (see "found" 3). | `03_test_plan/helper/system_prompt.md:49-51`; `reference/component_catalogue.md:285-286,338` |
| 166-171 | "`plans/` created by the helper when it runs (default): … `REVIEW.md` … `run_log*.txt`" | No `03_test_plan/plans/` exists. The helper writes neither `REVIEW.md` nor `run_log*.txt`. | `ls 03_test_plan`; `make_test_plan.py` (no such write) |
| 178 | "full_data_run/, hourly_run/, validation_run/ the plans of named runs" (earlier) | 127 `*_run` folders | `ls -d 03_test_plan/*_run \| wc -l` |
| 184-189 | "trimmed copies of the originals in `strategy-research/docs/` … refreshed by hand" (earlier) | `strategy-research/docs/` has `COMPONENT_CATALOG.md` but no strategy config guide (the old guide is `trading-bot/DOC/old_STRATEGY_CONFIG_GUIDE.md`). The components step edits the catalogue copy in place (`lib.CATALOGUE`). | `ls strategy-research/docs`; `common/lib.py:111`; `components/card.md:23,30` |

## common/data_available.md (5)
| line | sentence (short quote) | what is true today | evidence |
|---|---|---|---|
| 4-5 | "daily and hourly bars for the 19 coins (daily to 2026-11-17, hourly to 2025-12-31)" | 66 coins have daily, hourly and 4h files. Daily files end 2026-11-26 (52 coins), 11-25 (11) and 11-17 (3). Hourly files end 2026-11-17 (34), 11-26 (25) and 2025-12-31 (7). | `ls trading-bot/local_data/kraken_*USD_{1d,1h,4h}.csv`; last rows |
| 5-6 | "Any other bar size is built from the largest of them that divides it evenly: 4h, 2h or 12h from the hourly bars" | Every coin has its own 4h file (added 2026-12-15), so 4h is read as it is and 12h is built from 4h. The rule (largest file bar that divides) is unchanged. | `trading-bot/data/coverage.py:127-137`; `coins.bar_file` |
| 9-15 | the fold lists (19 coins: "All four folds … BTC, ETH, LTC, XMR, XRP, ZEC" …) | Only 19 of the 66 coins with files are listed. For example, BCH, DASH and ETC span all four folds, and 47 coins are absent. Step 7 builds its allowed coins from this text (see "found" 1). | measured (03 row 76); `07_common/helper/analyse.py:210` |
| 50-53 | "a feed … counts too, when the workflow's venue does not drop it and the file the engine reads for it on that venue holds a value (`target_box.py`, `feed_files`, `feed_columns`)" | `available_information` calls `feed_columns` only. That function builds every feed with `exchange="kraken"` for the first portfolio coin (BTC) over the last 90 days of its daily file. It reads neither the venue's drop list nor `feed_files` (which only `reasoning/information/helper/catalogue.py` uses). Open. | `common/target_box.py:152-176,198-234`; grep of callers |
| 38-40 | "each column that has a value on at least one bar, classed by the table below" | Code also requires the engine to hand the column to a strategy (`handed_bar_columns`), and drops columns that are all 0. Lines 41 and 67 say part of this. | `target_box.py:162-171` |

## common/data_card.md (2)
| line | sentence (short quote) | what is true today | evidence |
|---|---|---|---|
| 55 | "(`extra_series.md` on session C's branch, topic 77, D6)" | `extra_series.md` is in `common/` on the working branch. Topic 77 is "a transform without its history" and never names D6. D6 is designed and built in `extra_series.md` 4b. | `ls common/extra_series.md`; `topics/77_a-transform-without-its-history.md`; `grep -l D6 topics/*` = none |
| 41 | Example (funding) "Binance for Kraken: good on 15 coins, poor on 9" | The measures say 15 good / 10 poor of 25 (`data_map.md:216`), or 10 good / 9 poor of 19 (`data/funding.md:20`) | `data_map.md:105-129` |

## common/data/*.md (4)
| card:line | sentence (short quote) | what is true today | evidence |
|---|---|---|---|
| funding:4, price_of_leverage:5 | "the measures: … `runs/night_20261218/data_sources/` (session D, 2026-12-18)" | This folder is in no branch of the repository. `runs/night_20261218/` holds coins_rules, data_mechanism, portfolio_rule, prompts and themes. | `ls runs/night_20261218`; `git log --all -- '*data_sources/*'` empty |
| funding:20 | evidence "`funding_stand_ins.py`, `deribit_funding.py` (2026-12-18)" | Neither file exists anywhere in the repository | `find runs -name …` |
| funding:6,13; public_attention:5-6,13 | "The five final coins (XLM, SOL, UNI, LINK, SHIB)"; "Quality measured on the 19 non-final coins" | Since the draw of 2026-12-18 (before these cards were filled), the final coins are ICP, CVX, QNT and MANA. XLM, SOL, UNI, LINK and SHIB are portfolio coins. | `common/coins.py:28` (`FINAL`); `coins.md:110` |
| price_of_leverage:10 | "the mean funding of the 19 non-final coins" | Same: "non-final" names the five former final coins | `coins.py:28` |
| price_of_money | (none) | Dates and counts match the files: 2,740 rows, to 2026-12-16 | `fred_DGS2_1d.csv`, `fred_DGS10_1d.csv` |

## common/data_map.md (13)
| line | sentence (short quote) | what is true today | evidence |
|---|---|---|---|
| 77 | "Other coins' bars … 48 coins in `local_data/` … no strategy reads another coin's bars yet \| session 3's layer (`night20261217-market-layer`)" | There are 66 coins. Since 2026-12-18 (merged), a strategy reads the other coins of its run's list raw (feed family `other_coins`; `MarketMoveComponent`, `CoinAgainstMarketComponent`). Session 3's layer was replaced. | `trading-bot/data/other_coins.py`; `feed_registry.py:124-132`; `data_available.md:44-47` |
| 80 | Gold: "with session 3's layer" | Not built. The other coins read only the run's own list, and PAXG is not on it (the card's own line 232). | `data_map.md:232` |
| 63 | perp buying/selling: "(no component yet: …)" | `PerpBuyShareComponent` exists, and line 91 of the same card names it | `trading-bot/strategies/strategy_components.py:15382` |
| 64, 89 | Binance taker volume: "47 coins" | 48 files | `ls local_data/binance_*_taker_1d.csv \| wc -l` |
| 75 | Wikipedia views: "none \| usable after a build" | Built: feed `wiki_views`, 8 files, `trading-bot/tools/fetch_wikipedia_views.py`. There is no component. | `feed_registry.py:250-253` |
| 78 | "the dollar and the rates after the same small build" | The 10-year and 2-year yields are built (`us_10y_yield`, `us_2y_yield`, `YieldChangeComponent`). The dollar is not. | `feed_registry.py` (MACRO_FEEDS); `strategy_components.py:15757` |
| 161 | "`runs/NIGHT_20261218_DATA_SOURCES_RUN.md`" | Missing from every branch | `ls runs/`; `git log --all` |
| 218, 224, 229 | "readable by a strategy **on the merged branch** (`night20261218-data-on-market-raw` …)" | Merged into the working branch (`da444b6fb8a`, 2026-12-20), so readable here | `git log` |
| 246-249 | "on the merged branch (launched 03:32)" | Same: the data is on this branch | same |
| 259 | "SOL is a final coin" | SOL is a portfolio coin since 2026-12-18 | `coins.py:28` |
| 282 | "built in the night's run, on its branch, for the operator's approval" | Merged into the working branch | `git log -- trading-bot/data/feed_registry.py` |
| 52, 62, 74, 83, 88-94 | "live: not yet (the live bot reads no feed)" | True for these series, but the live bot now reads one feed family, `other_coins`, and refuses every other feed | `trading-bot/live/portfolio.py:117,156-158` |
| 32, 39-40, 212 | "History on the 24 live coins"; "the five final coins (XLM, SOL, UNI, LINK, SHIB)" | These are dated sections. Today's final coins are ICP, CVX, QNT and MANA, and ICP and QNT have funding, analytics and taker files in `local_data`. Low priority. | `coins.py:28`; `ls local_data \| grep ICP` |

## common/extra_series.md (10)
| line | sentence (short quote) | what is true today | evidence |
|---|---|---|---|
| 39 | element "A series slower than the bar": "a count over a day … is **refused** on bars shorter than a day" | Built 2026-12-20 (D6, option 1). The row is read from the first bar closing at or after stamp + window + delay (`_coarser_on_grid`). Lines 58 and 94-100 of the same card say so. | `trading-bot/data/data_manager.py:1336`; `tests/test_coarser_series.py` |
| 41 | `FEED_AGG`: "`last` … the market's columns …" | The market's columns are gone. The family `other_coins` is `last`, and so are the lending rate, the yields and `wiki_views`. | `feed_registry.py:329-338` |
| 43 | D2 and D7 in the present tense ("carries the last bar's sum"; "repeats its last row") | Both are fixed: D2 by `accrue_on_grid`, D7 by session B (empty in both modes) | `data_manager.py:283,1273`; `tests/test_feed_review_fixes.py:7`; `tests/test_aux_feed_fill.py:153` |
| 45 | "One coin's series": "**wrong** … (`test_a_coin_without_rows_never_gets_another_coins_rows`, xfail) … today every backtest runs one coin" | Fixed: each feed declares its scope (`FEED_SCOPE`), and the test passes unmarked. A backtest now holds the run's other coins. | `feed_registry.py:393-418`; `tests/test_extra_series_review.py:15-18,98` |
| 48 | D3, D4: "rounded … both xfail" | Fixed: `write_bars_csv(full_precision=…)`, and `feed_data_sha256` in the manifest's `feeds` | `trading-bot/reporting/run_artifact.py:144,292-301` |
| 54-56, 59 | defect table: D1, D3, D4, D7 with their fix still to make | Fixed by session B and merged 2026-12-18. Only the components counting a daily series in its own rows (4b) is not built. | `test_extra_series_review.py:15-18` |
| 60-62 | "Each defect is pinned by a strict xfail … D1, D3, D4, D7: session B's line" | No xfail mark remains in `test_extra_series_review.py`. Its docstring says D1, D3 and D4 are fixed and pass unmarked. D7 is tested in `test_feed_review_fixes.py`. | `grep xfail tests/test_extra_series_review.py` (docstring only) |
| 102 | "Live … (the design, stage b; **nothing of it built**)" | Part is built: each feed's scope is declared (item (1) "scope" of line 175; D1), and the push path carries `other_coins` live | `feed_registry.py:405-418`; `live/portfolio.py:156-158`; `tests/test_live_other_coins.py` |
| 161-162 | Wikipedia views "(not built)"; Bitfinex lending rate "(not built)" | Both feeds are built (`wiki_views`, `bitfinex_usd_lending`, with `LendingRateLevelComponent`). Only their live call is not. | `feed_registry.py:244-253`; `strategy_components.py:15703` |
| 169 | "(as `tests/test_live_market.py` does for the market)" | No such file. The push test is `tests/test_live_other_coins.py`. | `ls trading-bot/tests` |

## common/run_coins.md (4)
| line | sentence (short quote) | what is true today | evidence |
|---|---|---|---|
| 18 | common record: "the 25 portfolio coins (`coins.py`, `portfolio_group()`)" | `portfolio_group()` gives 35 coins since 2026-12-18. The common record uses `common_record_coins()` (`RECORDED`, 25). | `coins.py:50-66`; `orchestration/common_record/helper/common_record.py:247` |
| 19 | "the final coins (`coins.py`, `FINAL`: 7 today)" | 4: ICP, CVX, QNT, MANA | `coins.py:28` |
| 20 | "the portfolio's coins (`portfolio.json`, `coins`: 12 for v8)" | The file the host trades is `v8_24coins` (24 coins, `live_file_records.py:3-4`). `install.sh` defaults to `v8_20coins` (20 coins). `v8_12coins` is a test file. | `trading-bot/portfolios/*/portfolio.json`; `deploy/trading_bot/install.sh:85` |
| 30 | "(12, 25, 7, 24, or 2 unseen coins)" | A final list has 4 coins | `coins.py:28` |

## common/coins.md (6)
| line | sentence (short quote) | what is true today | evidence |
|---|---|---|---|
| 22-24 | "applied … the next time the common records are rerun … **Until then the code and the lists below are those of 2026-11-26.**" | The code and lists are at the draw of 2026-12-18: the rule of 2026-11-28 applied, 39 coins, final ICP/CVX/QNT/MANA. Only the common records stay on 25 coins (`RECORDED`). | `coins.py:14-28,55-61`; `coins.md:50-66` |
| 3-5 | "the second final draw, 2026-12-18 (session E …, on its branch, for the operator's approval)" | It is in `coins.py` on the working branch (`d1b2996c5e7`, merged) | `git log -- common/coins.py` |
| 40-41 | "… NEAR, LDO (portfolio) and FET (final) … stay" | FET is a portfolio coin since 2026-12-18 | `coins.py:28,50-52` |
| 47-48 | "every run draws BAT or MANA; the final group has no Applications coin until the next final draw" | MANA is a final coin, so every run draws BAT, the only drawable applications coin | `coins.py:28`; drawable count below |
| 154-155 | "So a run draws 6 coins by category and 6 among the 13 left …; DOGE is in every run … and no run has an AI coin" | Today 8 categories have a drawable coin, so a run takes 8 by category and 4 from the other 23. FET (AI) and BAT are in every run, and the meme coin is DOGE or SHIB. | `coins.testable_counts(475 d)`: 31 drawable; per category: payments 5, platforms 10, privacy 3, finance 5, infra 4, ai FET, meme DOGE+SHIB, applications BAT |
| 114 | "`runs/NIGHT_20261217_COIN_SELECTION_RUN.md` on its branch" | No branch of this repository holds it (6 refs checked) | `git for-each-ref`; `git log --all` |

## common/README.md (index) (9)
| line | sentence (short quote) | what is true today | evidence |
|---|---|---|---|
| table | (the files listed) | **Not listed:** `corrections.py`, `data_card.md`, `data_map.md`, `data/` (`funding.md`, `price_of_leverage.md`, `price_of_money.md`, `public_attention.md`), `earlier_idea_sides.py` and `.json`, `live_file_records.py`, `portfolio_gap.md` and `.py`, `record_files.py`, `unseen_coins.md`, `universe_measure_2026-11-28.csv`. `idea_category.py` and `idea_category_components.csv` appear only inside another row. `fixtures/` and the 15 `test_*.py` are not listed. **Nothing listed is gone.** | `ls common common/data` against the table |
| 8 | `idea_category.md`: "(no step reads it yet) … the census B21; no step yet" (earlier) | Read by `target_box.category_words`, which puts it in the theme notes of steps 1, 2 and 7, and by `idea_category.py` (step 3's record, `run_idea`, `common_record`, components, portfolio analysis). `data_available.md` uses its classing. | `target_box.py:80-86`; `make_test_plan.py:311` |
| 9 | `data_available.md`: "the coins and folds the workflow has data for \| step 7.b" (earlier, grown) | It is also: what a strategy can read per information (rendered into steps 1 and 2 as `{{DATA_PROVIDED}}`, and into `idea_definition.md` as `{{DATA_RULE}}`, so steps 2 and 7), the classing table, and the data version. Read by `target_box` (`available_information`, `data_text`, via `lib.with_common`), lines 7.a and 7.b (`{{DATA_AVAILABLE}}`), `analyse.py:210`, `reasoning/information/helper/catalogue.py`, the research loop's conductor (`kept_kinds`) and the components step. | grep; `lib.py:206-230` |
| 21 | `target_box.md`, `target_box.py`: "the rule that chooses it (share of market days … / (1 + strategies naming it exactly))" (earlier) | `auto` chooses by the money left (`direction.md`; `by_money`, `ranked_boxes`); `choose` (the share rule) is the fallback. The row also leaves out that `target_box.py` holds the data picture (`available_information`, `feed_columns`, `feed_files`, `workflow_venue`, `data_text`). Readers also include step 1 (`make_brief`), `lib.py`, `reasoning/information` and the conductor. | `target_box.py:136-295,449-531` |
| 11 | `lib.py`: "the code shared by the helpers: …" | Leaves out `rendered_text` (`{{DATA_PROVIDED}}`, `{{DATA_RULE}}`), `data_version` and `catalogue_version` (the components step) | `lib.py:111-136,206-217` |
| 16 | `data_use.md`, `coins.md`, `coins.py` "Read by: `run_brief --data-use 2`, step 4, `run_idea`, `lib.py`" | Also step 1 (`make_brief`: `coins.FINAL`, `data_use`), `common_record`, `forward_record`, `combine/final_test.py`, `reasoning/facts`, `why/decisions.py`, `check`, `portfolio_book.py` and `target_box.py` | `grep import coins` |
| 37 | `extra_series.md`: "the defects D1 to D7 and their fixes \| the feed mechanism's next change (session B), whoever adds a series" | D1 to D7 are fixed and merged, and session B's change is done. It is cited by the bot's code and tests (`data_manager.py`, `feed_registry.py`, `run_artifact.py`, `test_extra_series_review.py`, `ADDING_A_FEED.md`) and by component builds. | grep |
| 33-36, 38-40 | `hypothesis.md`, `comparison.md`, `change.md`, `reasoning_cycle.md`, `information.md`, `trading_principles.md`, `replay.md`: "in force … read by the reasoning layer" (earlier) | Read only by the earlier design's steps (diagnosis, hypotheses, room, rank, directions, plan_test, read_test, challenge, cycle) and the operator's tools (judge, replay, information). The current chain (facts, why, need, direction, check) cites none of them. | `reasoning/README.md:35`; grep of `reasoning/{facts,why,need,direction,check}` = none |
| 42, 23 | `portfolio_book.py` "Read by: comparison, judge"; `unseen_dates.md` "unseen_test, the operator" | `portfolio_book` is also imported by `facts.py`, `why.py`, `why/decisions.py`, `check.py`, `combine/sizing.py`, `rank`, `room` and `replay`. `unseen_dates.md` is also read by `run_idea`. | grep |

**Counts:** 01_brief 6, 02_ideation 9, 03_test_plan 7, data_available 5, data_card 2, data/*.md 4 (price_of_money 0), data_map 13,
extra_series 10, run_coins 4, coins 6, README 9. **Total 75.** Of these, 18 are earlier rows not yet fixed (01: 3, 02: 5, 03: 3,
data_available: 2, README: 5).

## Found, not documentation (faults in rules or code; not fixed)
1. `07_common/helper/analyse.py:210` takes the coins a `same-idea-on:` block may name from **every 2-to-5-letter
   capital word** of `data_available.md`. Today the card holds DVOL, FRED, VIX, USD, SHA, API… and only 19 of the 66 coins with
   files (BCH, FIL, ALGO appear only through the Wikipedia row). Lines 7.a and 7.b can therefore pass "instruments: VIX" and
   cannot propose 47 coins that have data.
2. `target_box.available_information` / `feed_columns` judge "provided" from one coin (BTC) on exchange `kraken`
   over its last 90 days. They ignore the venue's drop list, which the card says is a condition. A per-coin feed counts as
   provided for every coin if BTC has it. The rendered text says "8 coins" for Wikipedia, but not, for example, that the
   perpetual's series start in 2022-03 to 2023-05.
3. The rules differ between steps. Steps 1 and 2 are told that a strategy reads the run's other coins together and the
   market-wide series. Step 3's prompt still says "untestable: another coin, data not in the coin's own bars or feeds".
   Step 2's prompt still gives "every consequence needs two coins at once" as its `no-ideas` example
   (`02_ideation/helper/system_prompt.md:46-47`).
4. Records the cards cite are missing from every branch: `runs/NIGHT_20261218_DATA_SOURCES_RUN.md`,
   `runs/night_20261218/data_sources/` (`funding_stand_ins.py`, `deribit_funding.py`), and
   `runs/NIGHT_20261217_COIN_SELECTION_RUN.md`. The stand-in measures of `data/funding.md` (Binance 10 of 19, Deribit, Gate) cannot be
   rerun from the repository.
5. Two sources disagree on which portfolio the host trades. `common/live_file_records.py:3-4` says `v8_24coins`
   since 2026-12-09, while `deploy/trading_bot/install.sh:85` writes `PORTFOLIO=portfolios/v8_20coins/portfolio.json`. I do not know which one runs.
6. `01_brief/helper/make_brief.py:30-31`: in a data-use run the note tells the model to "name no coin in the theory".
   Code refuses only a **final** coin, as the card says. The card does not mention the wider instruction.

Not verified: the measured values inside `data_map.md` and `data/*.md` (counts of revisions, correlations, probe times),
`01_brief/card.md:111` (the account note), and model costs.
