# Night of 2026-12-18, session E: the coins and the workflow's rules

Branch `night20261218-coins-rules`, from the working branch `ccr-6624e33e-aakrpv` at `1ba472b8d50`. Brief:
`night_20261218/prompts/00_common.md` and `E_coins_rules.md`.

## State (read first when resumed)
**2026-12-18 06:00 UTC. All seven tasks done and pushed** (the five of the brief, and the designer's 6 and 7); nothing
running. Branch `night20261218-coins-rules`, last commits: the draw `d1b2996c5e7`; the price files `54eee516af4`,
`d8ba6439d8f`; the rules (i) `62e717c3ed5`, (ii) `668bcaf5432`, (iii) `b0ca2d5d26f`; task 4 `f8cf3d36ae8`; task 5
`7944889dfbd`; option A as a proposal `a59d3b97f48`; B's git-mark fix taken `bc44d60c213`; the 10 common records
`be57efd8f86`, `6f6d8b2400f`, `c212313c424`. What is left is the operator's (the list below). The night's events: the
usage limit stopped the session about 00:32 and 03:37 (resumed 00:47 and 05:48); the container was reclaimed twice
while the session sat idle with untracked `nohup` jobs (01:59, 02:48: not memory; jobs since run as tracked tasks).
The cards' suite on the branch (01:22): 660 passed, 1 skipped, 6 failed (the 5 v8 reference tests of task 4 and
`test_night_merge.py::test_rule8_replays...`, which replays real commits, in no file this branch changed; the night
before counted 6 standing failures; not rerun on the base for lack of CPU). The bot's suite: 1,841 passed, 0 failed.

## For the operator (each item decided apart; nothing here reaches the working branch or master without your go)
| # | Item | What it changes | Recommended |
|---|---|---|---|
| 1 | **The second final draw** (task 1): final group ICP, CVX, QNT, MANA; XLM, SOL, DASH, UNI, LINK, FET, SHIB, APT, JASMY, BAT join the portfolio group; the universe 39 coins by the rule of 2026-11-28 | `coins.py`, `coins.md`, `data_use.md`; the common records stay on their 25 coins; live preparation reads every final test's records | yes |
| 1a | ICP's category | platforms (as drawn); infrastructure gives APT, CVX, QNT, MANA; AI gives 5 coins | platforms |
| 1b | TAO, ONDO, SUI, PEPE no longer pass the universe's rule | kept (the card's "a coin already in stays") | keep |
| 1c | The common records extended to the 10 coins that joined | every candidate rerun on them: engine time (about 4 minutes a record with the git fix) | yes, after item 6 |
| 2 | **The 25 coins' price files** (task 2): 18 refetched, the 7's hourly files; +170 MB in git | `trading-bot/local_data/`, `coverage.yaml`, README | yes (or keep them out and keep the command) |
| 3 | **A run's subject first** (task 3 i) | `select_next`, `theme.md`; 47 of 96 runs' orders interleave differently | yes |
| 4 | **A limit of the data asked again** (task 3 ii) | the components step's prompt (one line), index line, `wishes.open_wishes` | yes |
| 5 | **Corrected data retested** (task 3 iii) | `common/corrections.py`, loop, `select_next`, `run_idea`; today nothing to retest (0 of 385,829 windows) | yes |
| 6 | **The engine's git mark read once per process** (B's `51805165580`, here `bc44d60c213`) | shared code; manifests the same; step 4 about 2 to 4 times faster | yes (with B's proof and this one) |
| 7 | **v8's reference numbers** (task 4): the live file `v8_24coins` follows 001-01's record from before the RSI fix | A: measure the live file again (size 0.9357 to 0.9222; proposal `option_a/`, 19 of 21 tests pass, 2 test numbers to update); B: keep it and rewrite the 5 tests | A; and confirm which file the host runs (`v8_20coins_sized`, paper, per `06_live.md`) |
| 8 | **The size of the repository's index** (the git finding): 1.67 M of 1.75 M tracked files are step 4's window folders | stop tracking them, keep each record's summaries (this night's 10 records already follow that), or a sparse checkout | decide where the window files live |
| 9 | Line 7.d's rule (task 5): working as written | none | none |

## The need (re-read at each stage)
**Make the live trading (the portfolio and its coins) stronger: a higher yearly return at the accepted worst fall, on
years not used to choose.**

## The five tasks
| # | Task | Status |
|---|---|---|
| 1 | the new final draw, prepared for session A | done, for the operator's approval |
| 2 | the 25 coins' price files stored | done (18 refetched; the 7's hourly files added) |
| 3 | three gaps in the workflow's rules | done (i), (ii), (iii), for approval |
| 4 | why v8's five reference tests fail | done: cause proven; a decision for the operator |
| 5 | why line 7.d did not run on 135-02.b1 | done |
| 6 | (the designer, 00:53) the 10 Calmar-only common records session A lacks | done: 10 of 10 (`c212313c424`) |
| 7 | (the designer, 00:53) task 4's option A as a proposal | prepared as new files; the change of the live file blocked, for the operator |

## Task 1: the new final draw
**The seed, written before the draw (2026-12-17 23:45 UTC): `20261218`** (the draw's date, as the draw of 2026-11-26
used `20261126`). The rule is `common/coins.md`'s: `random.Random(seed)`, the categories in the table's order, each
category's eligible coins sorted by name, one `choice` each.

### The result, for the operator's approval as one item: "the second final draw"
**Why a draw now:** the group of 2026-11-26 (XLM, SOL, DASH, UNI, LINK, FET, SHIB) was used by v8's final test
(2026-12-02; the operator's go 2026-12-03); `data_use.md` step 13: after a used final test the group is redrawn and
the used coins join the portfolio group. Session A will test two portfolio versions on the new group (the operator:
"Still ok to test it also on new draw as well").

**Step back on the rule (a dead end found and how it is resolved).** `coins.md`'s draw takes "the category's coins with
at least 4 years": at the first draw every coin was unused. Now every one of the 32 coins of 2026-11-26 has been used
(25 by research, 7 by the final test), so a draw by the words alone would return used coins: the final test would
answer on seen data. The business definition (`data_use.md`: "confirmed once on data nobody used") gives the one
general rule written in `coins.md`: **drawn among the universe's coins that are in no group yet**. With the universe
of 2026-11-26 that is no coin at all; the universe's own rule (applied once per final draw) is the rule of 2026-11-28,
decided by the operator, so it is applied at this draw, with today's warm-up (475 days): 7 coins enter (APT, ICP, CVX,
JASMY, QNT, BAT, MANA), all checked again on the day (liquidity on Kraken's candles to 2026-12-16, perpetuals on Kraken
Futures). None leaves (the card: "a coin already in stays").

| | Coins |
|---|---|
| **Seed** | 20261218, committed before the draw (`5a0fdecdedf`) |
| **Eligible** (in no group, 4 years at the draw) | platforms APT, ICP; finance CVX; infrastructure JASMY, QNT; applications BAT, MANA; payments, privacy, AI, meme: none |
| **New final group** | **ICP, CVX, QNT, MANA** (4 coins, 4 of 8 categories) |
| **Joins the portfolio group** | XLM, SOL, DASH, UNI, LINK, FET, SHIB (used final) and APT, JASMY, BAT: 35 coins |
| **Universe** | 39 coins (32 + 7) |

Proof of the rule's code (`coins.final_draw`, `test_coins.py`): it gives the draw of 2026-11-26 from its seed
(XLM, SOL, DASH, UNI, LINK, FET, SHIB) and this one from 20261218.

**Each new final coin's data** (`runs/night_20261218/coins_rules/final_coins_data.py` and `.json`; windows usable with
the regime detector's warm-up, 475 days; no hole of more than one day in any usable window, in any file):
| Coin | Source of the files | 1d: rows, first, last | 1h: rows, last | 4h | Windows usable (1d / 1h), from |
|---|---|---|---|---|---|
| ICP | Kraken spot (archive, then the public API) | 1,715, 2022-03-18, 2026-11-26 | 40,687, 2026-11-17 | from 1h | 9 / 9, 2023-09 |
| CVX | Binance spot CVXUSDT (the source rule of `coin_choice`: the longest history) | 1,800, 2021-12-23, 2026-11-26 | 43,185, 2026-11-26 | from 1h | 10 / 10, 2023-05 |
| QNT | Kraken spot (archive, then the public API) | 1,704, 2022-03-29, 2026-11-26 | 40,159, 2026-11-17 | from 1h | 9 / 9, 2023-09 |
| MANA | Binance spot MANAUSDT (the same rule) | 2,304, 2020-08-06, 2026-11-26 | 55,267, 2026-11-26 | from 1h | 14 / 14, 2022-01 |
So the final test reads **2022 to 2026-08 only** (42 coin-windows a daily book, 42 an hourly one), against 106 and 90
for the group of 2026-11-26 (which ran from 2018). ICP and QNT were stored on 2026-12-07 (coin-choice replay); CVX and
MANA are task 2's files (committed with it).

**What the final test needs** (`orchestration/combine/helper/final_test.py`, unchanged): `coins.FINAL` (this commit),
the four coins' files (above), each strategy's plan found by `common_record.find_plan`; it writes
`combine/final_tests/final_ICP-CVX-QNT-MANA.json` and the records in
`04_backtest/<run>/final_ICP-CVX-QNT-MANA/backtests/<plan id>/`. **Engine time:** v8's test on the 7 old coins took
2 h 29 min (15 books); the new group has about 40 % of the daily and 47 % of the hourly coin-windows: **about 1 to
1.2 hours per version of v8's size**, so 2 to 2.5 hours for session A's two versions.
**One thing A must know:** `final_test.py` refuses a second test on the same group ("one test per group", the card):
A's second version would be refused. Comparing two versions on one group needs the card's rule to say so (both
versions fixed and written before the first runs); that is A's change to make, not made here.

**What the reading must weigh:** the four coins were read outside the workflow: v8's books on ICP and QNT (live
backtest, 2026-12-07: ICP Sharpe 0.38, QNT −0.46 after costs) and on CVX and MANA (2026-12-17: the venue coins earned
less than the tested ones). No version was built or weighed on them, but a version of v8's books is expected to earn
less there than on the portfolio coins: the test is fair between two versions, and low for both.

**What changes in what runs (proven by the tests and a rerun):**
- `coins.py`: `CATEGORIES` (39 coins, an eighth category "applications"), `FINAL`, `DRAWS`, `final_draw`. New runs draw
  their research coins among 31 drawable portfolio coins (was 19 of 25); a run already started keeps its coins.
- **The common records stay on the 25 coins they cover** (`coins.common_record_coins()`, `RECORDED`): step 9, the
  forward record, `portfolio_book`'s sizing frame and the reasoning layer's check read them, so a new candidate's record
  covers the same coins as the earlier ones. Extending every record to the 10 coins that joined is the operator's
  choice (`coins.md`, Open 3; engine time).
- `live_preparation/coin_choice/helper/backtest.py`: a book's records were looked up in the *current* final group's
  folder; after the draw it lost the 5 old final coins of v8's live list. It now reads every final test's records
  (`final_groups()`, from `combine/final_tests/*.json`). Proof: `portfolio_book.Book(538)` gives the same daily
  returns (sum 4.065862765621161, the same largest gap to the reference file) and the same worst fall at the factors
  (0.2169) as the base commit; without this fix they changed (sum 4.0294).
- Tests: the cards' tests of `common`, `common_record`, `forward_record`, `combine`, `reasoning`: 399 passed, 5 failed,
  the same 5 as on the base commit (task 4); `coin_choice`'s 8 pass.

**Open for the operator** (`coins.md`, Open): 1. TAO, ONDO, SUI, PEPE no longer pass the universe's rule: kept (the
card's words). 2. ICP's category: platforms (its main use); in infrastructure the draw gives APT, CVX, QNT, MANA, in AI
it gives 5 coins. 3. The common records' extension to the 10 coins.

## Task 2: the 25 coins' price files
- **Fetched again** (`live_preparation/coin_choice/helper/coin_choice.py prices`, the night before's command and dates:
  `--daily-until 2026-11-26 --hourly-until 2026-11-26`): the 18 venue coins OP, SAND, DYDX, QTUM, JASMY, FLOW, GALA, STX,
  MANA, CHZ, EGLD, LPT, SUSHI, RUNE, ENS, IMX, APE, CVX, daily, hourly and four-hour (54 files). **No host refused**
  (Kraken's archive, Kraken Futures' charts, data.binance.vision). Sources: Binance spot 14, Kraken Futures 2 (OP, APE),
  Kraken spot 2 (FLOW, LPT), as `prices_18_venue_coins.jsonl` records coin by coin.
- **The same files as the night before:** all 18 coins have the same source, rows, first and last bar as the night
  before's record (`night20261217-coin-selection`, `coin_selection/fetch/prices.jsonl`).
- **The 7 illiquid coins** (COMP, ETC, OCEAN, SNX, STORJ, XTZ, YFI) were never deleted: their daily files have been in
  the repository since 2026-11-26. Their hourly and four-hour files were added (`d8ba6439d8f`, `coins_rules/hourly_7.py`:
  Kraken's archive to 2025-12-31, then its quarterly archives to 2026-11-26; 14 files, 56 MB); every existing file
  byte-identical, `coverage.yaml` only gains lines, the coverage tests pass. **Size added in all: 170 MB.**
- **Stored the standard way** (`54eee516af4`): `trading-bot/local_data/kraken_<COIN>USD_<bar>.csv`, their ranges in
  `coverage.yaml` (310 lines added, none changed), a paragraph in the README (both the 9 coins of 2026-12-07 and these
  18, with the command). **Size added: 114 MB on disk** (54 files; `local_data/` was 312 MB; the largest new file
  under 6 MB, GitHub's limit is 100 MB); committed like the 9 coins of 2026-12-07. If that is too large for the
  operator, the alternative is to keep them out (a `.gitignore` line) and keep the command in the README: a refetch
  takes about 25 minutes.
- **Proof nothing that runs today changes:** the 137 data files that existed are byte-identical (sha256 before and
  after); `coverage.yaml` only gains lines; the bot's data tests (37) pass; **the full bot suite: 1,841 passed, 16
  skipped, 0 failed** (serial; a parallel run had 2 timeouts in `test_built_components`, which pass alone, on this
  branch and on the base).

## Task 3: three gaps in the workflow's rules
### (i) A run spends its budget on its own subject first
**Business definition first** (`common/theme.md`, "A run's subject"): the themes of the briefs the run was started
with; a discovery's brief is off it, and every idea written from it. **The one rule:** every idea off the subject ranks
after every idea on it (`select_next`); nothing is dropped. **Options** (gain, effort, risk):
| Option | Gain | Effort | Risk |
|---|---|---|---|
| **A, recommended and built:** the subject first, the discoveries after | the run tests what it was started for; the funding run would have tested 133-06.c3 (its one find) at its 4th turn, not after 5 price-only ideas | one key in the order, 7.g's call to match, a test | a discovery waits; its record (0.157, 20 of 132) is below step 2's (0.239), 7.b's, 7.d's |
| B: a budget share for discoveries | some discoveries tested in every run | a number to choose and enforce | a limit nobody asked for |
| C: discoveries handed to a run of their own | each run on one subject; discoveries tested by a run made for them | a pool and a hand-over in `loop` | larger; a later step if A leaves too many waiting |
| D: the run ends when its subject is used up | no spend off subject | a stop rule | a gate nobody asked for (A33's open option) |
**Proof (what runs today):** every named run ranked with the base code and with the change
(`coins_rules/rank_all_runs.py`): **49 of 96 runs give the same order**; in the 47 others, each with discovery ideas
waiting, the subject's ideas keep their order among themselves and the discoveries theirs: only the interleaving
changes; the first idea changes in 28. The funding run replayed on its commit `3ce5f916919`: before, 133-02, 133-07, then
the 5 discovery ideas (0.0261), then 133-06.c2, 133-06.c3 (0.0152); after, 133-02, 133-07, 133-06.c2, 133-06.c3,
133-06.c1.c1, 133-06.c1.c2, then the 5. Tests: `select_next` 14 passed (one new).
**A run whose own subject is used up** (the designer's question, 00:47): it then takes the discoveries' ideas, in their
own order (groups 2 then 3, by priority among themselves); it does not stop while one waits (one line in the card).
**Not covered:** the box's ideas a boxed run takes from earlier runs are on its subject (its box); A33's question
(what a run does once its subject is used up: end, or a new brief) stays open for the operator.

### (ii) A component refused for a limit of the data is asked again when the data changes
**Business definition first** (`common/data_available.md`, "What the data gives a component, and its version"): the
rows a component is handed at a bar, as the bot's data code builds them; its version is that code's (`lib.data_version`:
SHA-256 of `trading-bot/data/data_manager.py`, `feed_registry.py` and `fetchers/*.py`; today `687a7cf4f9e2`). It is narrower
than "the information the data provides" (topic 61): on 2026-12-17 the column `funding_rate` was there before and after
the fix; what changed is the value a daily bar carries. **The one rule** (`components/card.md`, "A limit of the data"):
a "cannot build" that is a limit of the data is asked again, once, when what the data gives a component has changed
since the answer. The model says data or method (`limit:` in its answer; a missing line reads as method); code writes
the version on the index line; `wishes.open_wishes` reopens the wish when today's version differs; the new answer is a
new line (the last wins).
| Option | Gain | Effort | Risk |
|---|---|---|---|
| **A, recommended and built:** the code's version and the model's word | the 5 funding wishes of 2026-12-17 would have been asked again by themselves after `93fdec8ce4a` | a prompt line, a field, a version, a test | a data-code change that gives nothing new asks those wishes once for nothing (one call each) |
| B: every "cannot build" asked again on a data change | no model word | smaller | calls for method limits a data change cannot help |
| C: the information set (topic 61) as the version | already computed | small | it did not change on 2026-12-17: misses the very case |
| D: by hand (today) | none | none | a session or the operator removes lines each time |
**Proof (what runs today):** the open wishes of the 96 runs with a wish list, before and after: **identical** (39; no
line of today's index carries a version, so none is reopened). Tests: `components` and `loop` 41 passed (2 new:
a limit of the data reopened once at another version, a limit of the method and a failed build never; the version
changes with any byte of the data code). The prompt gains one line (`limit:`); a model call's answer is otherwise read
as before.

### (iii) An idea tested again when the data it read was corrected
**Business definition first** (`common/data_use.md`, section 3, "Corrected data"): a window's data is corrected when
the rows its test read are no longer the rows the file holds over the same span. **Measured, not declared:** each
window's manifest already keeps its span and the bot's own digest of the rows (`data_sha256`); 400 windows drawn at
random from all records (daily, hourly, four-hour) are all reproduced from today's files, so a different digest is a
real change of those rows. Rows added after the span are not a correction. **The one rule:** an idea whose record read
corrected data is tested again, once, from step 4: the loop's check at its start (`common/corrections.py` writes
`corrections.json` only when it finds one); `select_next` counts it as a candidate again; `run_idea` sets its old
record, verdict, check and judge's answer aside (`superseded/`) and runs steps 4 to 6 on today's data.
| Option | Gain | Effort | Risk |
|---|---|---|---|
| **A, recommended and built:** measured by the records' own digests, checked at the loop's start | any correction found, whoever made it; nothing to declare | a module, three call sites, tests | a check at each loop start (time: below); feeds not covered (their values are not digested) |
| B: declared by the data tool (a "corrected" mark in `coverage.yaml`) | no rehash | shared code (`trading-bot/data/coverage.py`) | a correction made by another path is missed |
| C: rerun every idea after any data change | simple | none | the engine time of a whole run, for nothing in most cases |
| D: by hand (today) | none | none | the funding run's ideas were rerun by a person's decision |
**Every record checked today** (`coins_rules/corrections_all_runs.py`): 118 runs, 2,097 tested ideas, 385,829
windows, 558 seconds (about 5 seconds a run: the cost of the loop's check at its start): **0 windows corrected**. So
no idea is to test again today, and the rule reruns nothing until data is corrected.
**Proof (what runs today):** no `corrections.json` exists in any run, so every run's ranking is unchanged: the 96 runs
ranked after this change give the same file as after (i) (byte for byte). Tests: `test_corrections.py` (a change inside
the span is found, an extension or a change after the span is not, a bar removed is found; a listed idea is a
candidate until its record is a new one), `run_idea`'s set-aside; `select_next`, `run_idea`, `loop`: all pass.
**Not covered:** a feed's values; step 7 is not called again; step 9's common records and the final tests (the same
check applies; not wired).

## Task 4: why v8's five reference tests fail
**The five tests:** `common/test_portfolio_book.py` (the reference daily return; the worst fall at the factors 21.38 %),
`reasoning/judge/helper/test_judge.py::test_the_frame_sizes_today_as_the_live_file`,
`reasoning/replay/helper/test_part_sizing.py` (two). All compare what the code computes from today's records with
the numbers of the live file `trading-bot/portfolios/v8_24coins/portfolio.json` (made 2026-12-08, `498e2eb7722`) and
its reference daily file `runs/stage5_mock/expected_range.daily.csv.gz` (2026-12-08, `671c67d42b9`).

**Which record changed, when, why (proven, not read from the code):** one record, **001-01.a1.c1 high-rsi-trend-
continuation 1d's common record** (`paying_rerun_run`), rerun on 2026-12-15 (`6d3e53f3110`, the operator's go,
`WHY_RECORDS_RUN.md`) on today's code, which includes the fix of `RSIPullbackComponent` (2026-12-04, `4fcd4949d9d`,
`FIX_RSIPULLBACK_HISTORY_RUN.md`): before it, the RSI's value depended on how much history was loaded before the
window (Wilder's average over the whole row buffer); after it, on a stated window of 141 bars. The rerun drops each
coin's first window (465 to 442 coin-windows) and moves the values a little. The live file and the reference were made
on the record of 2026-12-05 (`3b36226f814`), before the fix reached it.
**Proof:** in a scratch checkout of the base commit with that one record (its record, verdict, check and index lines)
put back as it was before `6d3e53f3110`: the worst fall at the factors is **0.2138** (the live file's 21.38 %), the size
0.40 / (2 x fall) = **0.9355** (the live file's), the correlation factor 1.5633 (the live file's), the daily return
equals the reference file within 5e-10 on all 3,864 days, and **the three test files pass, 21 of 21**. With today's
record: 0.2169, 0.9221, 1.5764, and the five fail. No other record is involved.

**Which side is right:** **today's record**: the old one carried a defect (a value that changed with the history
loaded), fixed and proven on 2026-12-04/05. **The live file's numbers follow the old record** (its size, fall at the
factors and correlation factor are reproduced exactly only with it).

**The consequence, v8 on the live file's coins and weights, at the live size:**
| | Old record (the live file) | Today's record |
|---|---|---|
| Worst fall at the factors (sets the size) | 21.38 % | 21.69 % |
| Size for the accepted 40 % fall | 0.9355 | 0.9221 (−1.4 %) |
| Correlation factor | 1.5633 | 1.5764 |
| All years: yearly return, worst fall, Sharpe | 46.7 %, 17.2 %, 2.20 | 44.5 %, 17.4 %, 2.15 |
| From 2022: yearly return, worst fall, Sharpe | 26.2 %, 17.2 %, 1.47 | 26.4 %, 17.4 %, 1.48 |
The difference is in the years before 2022 (the dropped first windows); from 2022 v8 is the same.

**Fixed:** nothing (nothing is certain to fix without a choice: the tests are right to say the live file no longer
follows the records). **For the operator, one decision:** (A, recommended) measure the live file's sizing again on
today's records (size 0.9221, fall 21.69 %, correlation factor 1.5764) and regenerate the stage 5 reference daily file;
the five tests then compare against it again; consequence: the live size 1.4 % smaller, any stage 5 comparison made
against the old reference made again; shared and live files, so the operator's go. (B) keep the live file as it is
(portfolio creation's decision of 2026-12-15) and change the five tests to say so (they would then test nothing
against the records). Until decided the five tests stay failing, by design.

## Task 5: why line 7.d did not run on 135-02.b1 (`v8coins_direction_run`, its branch)
1. Line 7.d's entry condition (`07d_not_profitable/card.md`, B12, the operator 2026-11-27) is three-fold: step 5
   confirmed, step 6 not profitable enough, **and the book is close: at most 2 of step 6's measures failed**.
2. 135-02.b1's check failed **4 of 5**: Sharpe −0.82, Sharpe minus holding's −1.43, lowest Sharpe with one window left
   out −0.97, Calmar −0.71 (only the trades per day passed).
3. The run's journal says so (2026-12-17 07:17:40): "step7_7.d: not run: entry condition not met (step 5: confirmed;
   step 6: not profitable enough; 4 of step 6's measures failed, at most 2)"; 7.a, 7.b, 7.c and 7.e did not run either.
4. Why the rule: of 135 repairs measured (nights 7 to 9), parents failing 3 or more measures became profitable 0 times
   in 51; a repair is tuning, which reaches the bar only from near it. The card says the effect stays recorded and
   "line 7.g still runs on it", which is what happened (7.g at 07:18:51, called by its own rule, B10).
5. So it is the rule working as written, not a fault; whether a confirmed effect that loses this much (t −2.50, a book
   at Sharpe −0.82) deserves another line is a question about the rule, not about this run.

## Task 7 (the designer, 00:53): task 4's option A, prepared as a proposal
**What happened:** writing the measured-again file over `trading-bot/portfolios/v8_24coins/portfolio.json` and the
stage-5 references was **blocked by the session's permission guard** (a change to a live portfolio file). It was not
done another way. Instead the proposal is **new files only**, in `runs/night_20261218/coins_rules/option_a/`, made by
the repository's own tools, and the tests were run pointed at them (no repository file changed).
**The tools:** `trading-bot/live/tools/portfolio_from_research.py v8 --coins "AAVE, ADA, ALGO, ATOM, AVAX, BCH, BTC,
CRV, DOGE, DOT, ETH, FIL, GRT, INJ, LDO, LTC, NEAR, TRX, XRP, XLM, SOL, UNI, LINK, SHIB" --out <new folder>` (the
command of the file's own commit `498e2eb7722`), then `runs/stage5_mock/expected_range.py <portfolio.json> --account
538 --days 98` and `--days 28`. The same file comes out of the base commit's code (field by field, the code's commit
aside): the change is the record's alone.
**Before and after (every number of the live file that changes):**
| Field | Today (old record) | Option A (today's records) |
|---|---|---|
| `size` | 0.9357 | 0.9222 |
| `sizing_source.worst_fall_at_the_factors` | 0.2138 | 0.2169 |
| `coin_scaling.correlation_factor` | 1.5633 | 1.5764 |
| `coin_scaling.default_scalar` (XLM, SOL, UNI, LINK, SHIB) | 1.2816 | 1.2997 |
| `coin_scaling.coin_scalar` (19 coins) | e.g. AAVE 1.3644, DOGE 0.7729, XRP 0.9512, TRX 1.2039 | 1.3796, 0.7829, 0.9693, 1.2236 (all 19: `option_a/portfolio.json`) |
| `sizing_source.commit` | `f429e3566da` | the commit that writes it |
| coins, strategies, weights, `stop_fall`, `max_leverage` | unchanged | unchanged |
The judge's figures at the accepted 40 % fall (`test_judge`): yearly all years 46.72 % to 44.49 %, from 2022 26.24 %
to 26.47 %.
**The files option A changes:** `trading-bot/portfolios/v8_24coins/portfolio.json`; `runs/stage5_mock/expected_range.json`,
`expected_range_28d.json`, `expected_range.daily.csv.gz` (the proposal's three files, their `portfolio` field to be
the live path when written in place); two tests' numbers: `common/test_portfolio_book.py` (0.2138: better read from the
file's `sizing_source`) and `reasoning/judge/helper/test_judge.py` (0.4672 and 0.2624 to 0.4449 and 0.2647).
**Proof:** the three test files run against the proposed files (portfolio_book's live file and reference pointed at
them, nothing in the repository changed): **19 of 21 pass; the 2 others fail only on those numbers written in the tests**
(0.2169 against 0.2138; 0.4449 against 0.4672).
**What the host runs, as far as the repository tells** (`live_preparation/06_live.md`, 2026-12-08): the host (netcup)
runs **`paper` on `v8_20coins_sized`**, not `v8_24coins`; **"no real order ever sent"**; the service never passes
`--orders on`. `v8_24coins` is the file of stage 5's mock (its expected range). So option A changes no file the host
runs. `v8_20coins_sized` has its own older sizing (size 1.4664, fall at the factors 13.64 %, 2026-12-07, another code
and coin list): not reproduced here. **The operator must confirm what the host runs today.**
**If the operator approves A:** (1) take this branch's proposal into the working branch: the four files written in
place and the two tests' numbers (a commit the operator's session makes; the guard asks the operator); (2) nothing on
the host, as long as it runs `v8_20coins_sized`; if it runs `v8_24coins`, a clean stop, the new `portfolio.json`
copied, a 1-day `paper` with its replay proof, then the run again (`03_operations.md`, cases 6 and 7). **If not
(option B):** the live file stays; `test_portfolio_book`'s two tests, `test_judge`'s frame test and `test_part_sizing`'s
two tests are rewritten to compare with the record the live file was made on (the old record, no longer in the
repository's files: they would test nothing against today's records), or marked as known differences.

## Finding for the operator (the designer's question, 02:02): the engine's `git status` per window (a proposed topic)
Measured 2026-12-18 02:05 UTC, this container, the three record jobs of task 6 running (load 50 to 78 on 4 cores, as
in a night of runs); harness `coins_rules/git_cost_harness.py` (runs `run_protocol.py` in one process, the git call timed
or replaced by its value read once; no code changed).
1. **Where:** `trading-bot/reporting/run_artifact.py`, `_get_git_sha()`: `git rev-parse HEAD` (the commit) and `git
   status --porcelain --untracked-files=no` (the "-dirty" mark when a tracked file differs), for each window's
   `manifest.json` (`git_sha`), called by `core/backtester.py` once per `run_backtest` call: **one `git status` per
   window**, in every engine process (a record runs its coins in parallel, one process each).
2. **Its time:** `rev-parse` 0.009 s; `status` **4.2 to 5.8 s** (4.25 s alone; it reads the 425 MB index of 1.75
   million tracked files). One coin, the same windows, with git and with it read once:
   | Plan | Windows | With git | Git read once | Git's share |
   |---|---|---|---|---|
   | daily (001-01.a1.c1, BTC, w27 to w30) | 4 | 23.7 s | 4.9 s | **78 %** (4.6 s a window against 1.2 s of backtest) |
   | hourly (018-05.b1, BTC, w27, w28) | 2 | 23.6 s | 15.3 s | **36 %** (4.2 s a window against 7.6 s) |
   A research run backtests mostly daily plans (12 coins, up to 32 windows each): most of step 4's time is this call,
   and step 4 was about two thirds of the night before's runs' time.
3. **The simplest standard fix:** read the commit and the dirty mark **once per process** (cache `_get_git_sha`'s
   value) or once per run (the wrapper reads it and passes it on). **What it changes in the manifest: nothing**, when
   the tree does not change during the run; the proof here: the files of both modes are the same, run ids, times and
   the Excel file (a zip that stamps its own time) aside, daily and hourly. A tree changed during a run would be
   stamped with its state at the run's start: the stamp then names the code the run started with (arguably more right).
   **Expected gain:** for daily windows about 4 s of each 5 to 6 s, so step 4 roughly 3 to 4 times faster on a daily
   research run; for hourly about a third. Shared code (`trading-bot/`): the operator's go, a rerun on fixed inputs
   compared file by file.
4. **The real cause is the index's size:** 1.67 million of the 1.75 million tracked files are step 4's window folders
   (`04_backtest/`, 96 %); git reads and checks the whole index on every `status`. Options (not tonight): (a) stop
   tracking the window folders, keep each record's summaries (`run.md`, chart files), as the repository's own rule says
   ("records stay small: only the summaries of a run are committed"): the index shrinks 25-fold, every git command
   speeds up; (b) a sparse checkout or sparse index of `04_backtest/` (the files stay in history, not in the work tree);
   (c) the fix of 3 alone (the engine stops paying; every other git command stays slow). (a) needs a decision on where
   the window files live (git history keeps them).

## Task 6 (the designer, 00:53): the 10 Calmar-only common records session A lacked
**Done: 10 of 10**, by the standard tool (`orchestration/common_record/helper/common_record.py --register --keys-file
runs/night_20261218/coins_rules/calmar_only_without_common_record.json`, A's list, copied), on the common records' 25
coins (`coins.common_record_coins()`), **all made with the git-mark fix `bc44d60c213`** (about 210 to 250 s a record,
against about 2 hours before it under three jobs). Commits `be57efd8f86` (3), `6f6d8b2400f` (5), `c212313c424` (2).
| Record | Step 5 on the common record | Step 6 |
|---|---|---|
| loop20261203b_r02 103-01.g1.b2_range-multiple-three-day-li | confirmed | not profitable enough |
| loop20261203b_r02 103-01.g2_wide-cluster-short-lift | confirmed | not profitable enough |
| loop20261203b_r02 103-02.g1_calm-chop-width-graded-rise | inconclusive | not profitable enough |
| loop20261203b_r03 103-02.d1.e1.d1_wide-day-with-strong-mom | confirmed | profitable enough |
| loop20261203b_r03 103-02.d1.e1_wide-day-three-day-rise | confirmed | not profitable enough |
| loop20261203b_r03 103-02_range-over-return-swing-rise | inconclusive | not profitable enough |
| loop20261203b_r03 104-02_three-day-range-over-swing-rise | inconclusive | profitable enough |
| loop20261203b_r10 103-01.g2.d1.e1.e1.d1_unusually-wide-low | confirmed | not profitable enough |
| loop20261203b_r10 103-01.g2.d1.e1.e1_calm-chop-wide-low-cl | confirmed | not profitable enough |
| night20261210_c2b 122-02_concentrated-fall-share-rebound | confirmed | not profitable enough |
(25 of 25 coins, 391 coin-windows each.) Three are inconclusive on the common record though confirmed in their research
runs; two pay on it (103-02.d1.e1.d1, 104-02).
**What is committed for each:** `run.md`, `config.json`, `chart_bars.csv.gz`, `chart_trades.csv.gz`, its step 5 folder
(`measure.py`, `result.json`, `size.json`, `verdict.md`), its step 6 folder (`check.md`, `result.json`), its result
`orchestration/common_record/<run>/<id>.json` and the four INDEX lines. **Not committed:** the record's per-window files
(about 1,250 a record: `wK/manifest.json`, `metrics.json`, `forecast_distribution.csv`, `windows/` logs), which the
common records made before did commit (the designer's instruction and "records stay small"; they stay in this
container, listed in its `.git/info/exclude`). **Checked from a clean checkout of `c212313c424`** (a sparse worktree,
not this container's files): `combine/update.has_common_record` is true for all 10, `lib.coin_days` (what `combine` and
A's judge read, `orchestration/portfolio_rule_judge/helper/judge_rule.py`) gives 47,605 coin-days on 25 coins from the
chart file of each, `update.record_sha256` reads each: **no per-window file is needed** (they are read only when a chart
file is missing). One consequence: task 3 (iii)'s check of corrected data reads the per-window manifests, so it cannot
check these 10 records from a clone (it can in this container).
