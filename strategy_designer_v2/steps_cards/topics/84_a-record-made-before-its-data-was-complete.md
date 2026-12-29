# Topic 84: a record made before its data was complete

Status: decided and built on a branch (2026-12-29: A, B and D); the 218 records to make again, and E, wait for the operator  
Where: `orchestration/common_record/`, and every reader of its records: the honest replay, `combine`, `path_to_live`  
Opened: 2026-12-25, by the 1M study (finding 76 of `runs/STUDY_1M_RUN.md`), asked by the design session

## Question
How do we know, when we read a strategy's record, that a coin is absent for a good reason, and not because it was never run?

## Seen
- **Finding 76 (2026-12-25).** 10,101 of the 127,882 coin-windows asked of the 291 books that chose or judged v28 have no row and no reason valid today: hourly 33 %, 4-hour 27 %, daily 4 %. All are in records made on or before 2026-12-05; the 52 books made since have none.
- **Why:** 9 coins got their hourly and 4-hour prices on 2026-12-05 and only v8's 4 short-bar records were made again; most hourly prices stopped at 2025-12-31 then; the warm-up asked was longer before 2026-12-04 (topic 62). `common_record` does not call again a step whose output exists, whatever changed since.
- **What it did:** an absent coin counts as a gain of 0. v28's committed honest figure falls from +67.6 to +36.5 % a year at a 20 % worst fall once the missing windows are run (first result, being checked). v8's records were whole, v28's were not.
- **The same fault made by hand the same night** (finding 70): six strategies never run in 2025-26, counted as 0, because a list of jobs was trusted instead of the files.
- `path_to_live.py` (line 185) asks whether a strategy has anything at all on a coin: it cannot see a hole inside.
- **The records that decided are gone** (2026-12-25): test 3 of v28 ("BETTER" than v8) read joined records that git ignores; the machine that held them was rebuilt on 24 December. Deduced from the price files of that day: no hole of this kind (0 coin-windows refused for want of dates, 2016 to 2026).
- **v8's own final test (2-3 December, spot prices, the version that trades live) had holes too** (2026-12-25): 163 of 1,766 coin-windows are missing (9 %), in 14 of 15 strategies. Read again on whole records, it still passes its five checks (Sharpe 1.479 to 1.496; finding 78).
- **How many are incomplete today** (`runs/study_1m/fast/pull/stale.py`, 2026-12-25): 215 of the register's 291 common records (daily 180 of 246, 4-hour 12 of 18, hourly 23 of 27); none among the 52 made since 2026-12-06. By cause: late short-bar prices of 9 coins, 5,267 windows in 35 records; short-bar prices stopped at 2025-12-31, 844 in 35; the longer warm-up before 2026-12-04 or a cause not named, 3,990 in 212. **To fill the holes only: about 7 hours on one machine; to make the 215 again in full: about 62 hours, 16 on four** (in full is needed for step 5 to answer again). Not seen by this count: a window present but made on prices or rules changed since; the research records.

- **Two price files are short where the exchange traded** (`runs/study_1m/fast/whole/GAPS.md`, 2026-12-25; HOLDS for a second session with its own code, 125 rebuilt bars of 125 the same, `GAPS_CHECK.md`). XRP lacks 11 and 12 May 2022 (the crash, 0.51 to 0.38): today's rule then refuses its whole window of May to August 2022, the only coin-window of the 25 coins lost this way; 78 of 291 old records ran it, booking the three days as one. BTC's daily file lacks 31 March 2024, which refuses nothing. Kraken's public trades hold both; the bars rebuilt from them are in `gaps_bars.csv`. `local_data/README.md` (lines 28-29) says such a hole is the exchange's own: not true for these two. Three bars we do have were closed without their last hour and must be replaced: XRP 1d 2022-05-10 (0.5070, true 0.51278), XRP 4h 2022-05-10 20:00 (the same), BTC 4h 2024-03-31 20:00 (70,962.2, true 71,306.8). No other day is missing in the 1h and 1d files of the 25 coins where Kraken traded.
- **Made again in full, all 215** (2026-12-25, finding 81): 18 answers of 430 turn; of the strategies that were real and paying, 99 of 101 still are; short bars lose 0.14 of Sharpe in the middle.
- **A record can also hold windows too many** (2026-12-25, `whole/EXPECTED_E.md`): records made before the warm-up rule of today ran windows that rule refuses, and held positions there (`031-02.b1.d1`: ADA, SUI, XMR, XRP, one window each). 76 of the 215 were of that kind; of the 76 others, counted complete, 3 hold 90 such windows, 8 to 12 % of their gains (`whole/TOO_MANY.md`): without them no answer turns; none is held by v8 or v28, v8's 15 hold none. The one check of option A must refuse both: a window missing, and a window too many.

- **To be copied into the final test's card when shared files are next changed on the operator's word** (the design session, 2026-12-25): on 2026-12-25 about 08:55 Paris a search too wide printed 4 committed window results of the four final coins (ICP, CVX, QNT, MANA): strategies 092-01 (4h) and 026-04 (1h), windows w16 and w18, both in 2021. Printed, used for nothing; no price read. These two strategies' final test on those coins is to be read with this line beside it. On 2026-12-25 about 22:50 Paris another filter too wide printed that day's spread and 24-hour volume of the same four coins from Kraken's public list: no past price, no result, used for nothing.

## Why it matters
A choice between two portfolios can rest on what was not run, and nothing says so.

## Options
| Option | Gain | Risk |
|---|---|---|
| A. One check, used by every reader: each coin-window asked is present, or absent with a reason the engine's own rule gives today; else the reader stops and lists what to run | the fault cannot pass unseen, whatever its cause | a reader that worked stops until the list is run; it costs a read of files at each call |
| B. Each record says what it was made with (last day of each price file, warm-up asked, version of the engine), and what is stale is listed | says WHY before a reader asks; finds prices corrected since, which A cannot see | older records lack it: they are stale by definition, or trusted once by A |
| D. A test that decides leaves a compact copy of the records it read in git (strategy, coin, day, gain, position, traded) | the decision can be checked later; 13.7 MB for 42 strategies on 25 coins, all years | the repository grows (topic 82) |
| E. Mend the two price files from Kraken's public trades (XRP and BTC; 1h, 4h, 1d), and correct the README's line | four months of a hard year come back for XRP; no rule "refuse only above x missing" is needed | shared data: each record then needs that one coin-window run, and readings that look back over those days move a little; to prove by a rerun compared file by file, only these dates different |
| C. Make all records again now and then, without a check | simple | the fault comes back with the next change, unseen |

Recommended: **A first, with D for deciding tests only, E at the same time (one window a record), then B.** A is small (the study's `later/two/complete.py` is a working draft of it), general, and would have stopped both faults of that night. B after, for prices that change under a record. A refusal is a gate, which our rules ask the operator to decide: it is proposed because a hole is not a risk taken, it is a wrong figure.

## Decisions
| Date | Decision | By | Why | Rejected, and why |
|---|---|---|---|---|
| 2026-12-29 | A, B and D: "Go for step 1, the complete backtests design" (every coin and period done, impossible or missing; an incomplete record used by no later step; each record says what it was made with; one command makes again only what needs it; a test that decides keeps its days) | the operator | a hole read as a gain of 0 is a wrong figure, and nothing stopped on it | C: the fault comes back with the next change, unseen |

## Status and next
**2026-12-29:** built (`common/completeness.py`; `04_backtest/card.md`, "A complete record") and the 291 common records stamped: 73 usable, 218 not (the 215, and the 3 with windows too many), the same 10,101 missing and 271 surplus windows as the study counted with its own code. v8's 15 are all usable. Left: make the 218 again (`common_record.py --stale`; the study kept only daily extracts of its own remake, not the records), then E.

Before, 2026-12-25: waiting for the operator, after the effect on v28's choice is known. On their go: A built in `common/`, with its card's line and a test holding a record with a hole; the holes of the 215 records filled (7 hours of one machine), and in full those of the strategies a portfolio holds or may take; v28's tests 2 and 3 read again.

## Links
`runs/STUDY_1M_RUN.md` findings 70, 74, 76; `runs/study_1m/fast/pull/RUN.md`; `runs/study_1m/fast/later/two/complete.py`; topics 62, 77, 81; `runs/V28_CHOICE_RUN.md`.
