# REGIME_CONTRACT (2026-11-30): the regime declared once, computed once in the record, read everywhere (written before the proofs)

**The operator (2026-11-30):** "step 5 is mechanical based on step 3's ideas and verdict"; the verdict's calculation
must not depend on how a regime is defined; "think standard and reusable. For now the regime calculation method
(formulas, rules) is fixed. Tomorrow it could be a part of the workflow step as per the strategy. So standard, not
complex, structured, clean." The go: 2026-11-30, through the designer. One model call (step 5's proof); no loop, no
night run; the final coins are not used.

## Purpose
One question: **does every step now read a bar's regime from the record, where step 4 wrote it once by the method step 3
declared, and does nothing else change?**

Why: `REGIME_RETEST_RUN.md`, "Found during the run": step 5's programs each recomputed the regime from prices (the old
60-day rule sits in 424 of 466 stored programs; under the new rule a program cannot recompute it: it needs 220 days of
history and sees one 4-month window); step 6 (A18) recomputed it from the coin's price file.

## Method
The contract is `common/regime.md`, "The regime's contract". Scripts in `runs/regime_contract/`; the records and
results compared stay outside git, in the session's work folder.
1. **No regime named:** idea `night_013_run/013-05_longer-stall-bigger-breakout_1d` (6 coins, 1d, folds A to D; A18's
   no-regime idea). Step 3 keeps no model answer: its stored plan and config are the fixed input; the plan's
   declaration is the one line step 3 now adds. Step 4 run before the change (this branch's base, `3e6c3a87`) and after,
   on the same plan; step 6 before and after on each record; every file compared (bars decompressed, column by
   column). Allowed differences, named before: the two columns at the end of each `bars.csv.gz`; `run.md`'s
   `- Regime method:` line; the engine's own run ids and times inside `manifest.json` and `engine_log.txt` (as in every
   rerun, `04_backtest/card.md`); the `.gz` files' compression headers.
2. **The columns are the rule's:** idea `night7_chopreversal_run/035-01_falling-agitated-scaled-fall-rebound_1d`
   (falling agitated; A18's H1 book), its stored plan and config with the new regime built in (`retest.py`'s
   `new_config`, as A18's proof), step 4 rerun on this branch (`rerun_book.py`). Then, by `check_columns.py`: each
   bar's columns against `regime.coin_regime` called directly on the coin's daily price file (count compared,
   differences); the bars where the strategy holds a position (`postRebalance_current_allocation` not 0) and the bars
   where its forecast is not 0, inside falling agitated (count).
3. **Step 6 reads the columns:** step 6 before (A18's recomputation from the price file) and after (the columns) on
   that record; `result.json` compared value by value.
4. **Step 5:** one real step 5 call on that record (one model call, its cost reported). The program it writes is
   checked by code (`check_program.py`) for a regime calculation: the regime's lengths as numbers (60, 90, 200, 220,
   365, 475), a rolling or moving mean over a long window, the words "profile", "200-day", "moving average"; and for
   reading the columns. The same check run on the 466 stored programs of the retest gives its baseline (it should find
   the old rule in about 424). The situation check's regime part read from `result.json` (`regime_check`).
5. **An existing record** (the designer, 2026-11-30, 23:17 UTC: the 466 replayed records are kept without columns):
   a copy of the 035-01 record with the two columns and the method line removed, given them by
   `04_backtest/helper/write_regime.py` (the writer step 4 calls); its bars against step 4's own (count compared,
   differences), and its `run.md` against step 4's.
Why this cannot leak: step 4 writes each bar's states from closes up to that bar's close; the readers only select
finished bars by them.

## Expected outcomes
| # | Outcome | Shown by | What it would mean |
|---|---|---|---|
| N | No regime: nothing moves but the named differences | 0 other difference in every file of the record and of step 6 | the contract changes nothing for an idea that names no regime |
| C | The columns are the rule's | 0 bar differing between the columns and `coin_regime`; 100 % of the bars in a position inside falling agitated | step 4 writes the rule's regime, and the strategy acts only there |
| S6 | Step 6 unchanged in value | its five measures and informative ones identical before and after on the 035-01 record | A18's recomputation and the columns agree to the day |
| S5 | Step 5 reads, does not compute | the program holds none of the regime's markers; the regime check from the columns; a verdict produced | the verdict no longer depends on how a regime is defined |
| W | The command writes what step 4 writes | 0 bar differing; `run.md` identical | a kept record is made readable without the engine |
| F | Any of these fails | the count of differences, the marker found | stop, fix the general rule, rerun |

## During the run
- The first two step 4 reruns (013-05 after, 035-01) stopped at their end: `regime.py` lost its `ELEMENTS` line in the
  build (the regime's measures); fixed in the build's commit, both rerun from the start on the fixed tree.

## Reading
(2026-12-01, about 01:10 Paris; scripts in `regime_contract/`; the records, checks and verdict compared are in the
session's work folder, outside git)

**Outcome: N, C, S6, S5 and W held; no F.**

| Proof | Counts |
|---|---|
| Cards' tests | 276 passed (270 before; 6 new: the method declared and read back, the columns appended with the engine's text unchanged, a reader and an older record, the writer on an existing record, step 3's declaration, step 5's regime check) |
| N, no regime (013-05: 6 coins, 138 coin-windows run before and after, the same windows) | step 4: 802 files; 663 identical once the engine's rerun stamps are blanked (run ids, times, temporary folders, git sha: `compare_records.py`), 138 `bars.csv.gz` equal line by line plus the two columns, 1 other: `run.md`, its one new line `- Regime method: standard {...}`. `regime_measures.json` identical. Step 6 before (`3e6c3a87`) and after: `result.json` identical; `check.md` differs only in its `Record:` path (where the helper ran from) |
| C, the columns are the rule's (035-01, falling agitated: 139 coin-windows, 16,922 bars) | the columns against `coin_regime` called directly on the daily price files: 16,922 compared, 0 differing (013-05: 16,799, 0). Bars in a position: 685, all 685 inside falling agitated; bars with a forecast: 788, all inside |
| S6, step 6 reads the columns (035-01) | `result.json` before (A18: the price file) and after (the columns): identical, every value; profitable enough both (Sharpe 1.354, Calmar 1.639 on the days of the regime) |
| S5, step 5 (035-01; one model call, 0.2112 USD, 1 attempt) | the program: no window of 60 bars or more, no profile, reads `regime_trend` and `regime_agitation` (`check_program.py`; on the 480 stored programs whose plan names a regime, the same check finds 412 computing one and 0 reading the columns). Regime check by code: 788 of 788 active bars in falling agitated, passed. Verdict produced: inconclusive (slope t 1.01; 778 bars, 471 days); the model's situation check 100 % |
| W, the writer on an existing record (a copy of 035-01, columns and method line removed, then `write_regime.py`) | 139 bars files, 16,922 bars: 0 lines differing from step 4's; `run.md` identical |

**Untested:** bars other than daily (the columns then come from the bar's own price file, else the hourly file's last
close in each bar; the engine's bar alignment is not compared); a method other than the standard (refused by code: none
is built); an idea naming a trend alone or an agitation alone (the selection is `in_regime`, unit-tested); the
in-memory rule for an older record on a real record (unit-tested; proof W shows the writer gives what step 4 gives).

**Seen, not asked:** 035-01 on this tree reads Sharpe 1.354 and Calmar 1.639 on the days of its regime; A18's reading
gave 1.29 and 1.47 for the same idea (its record was made on A18's branch). Same record before and after here, so not
this build's doing; not investigated.

**Readers, all:** step 5 (the model's program through its runner; the regime part of the situation check, by code),
step 6, step 4's regime measures, step 7's explorations (its runner), `lib.coin_days` and the chart file (they carry the
columns). Not changed: `orchestration/combine/helper/boxes.py` (the combination's boxes) still computes the regime from
the daily price file with `coin_regime`; the portfolio's analysis (branch `portfolio-analysis-card`) and the boxes
should read `regime_trend` and `regime_agitation` from `chart_bars.csv.gz` (`lib.coin_days` returns them). Old proof
scripts that call the removed `daily_regime` (`runs/a18_build/`, `runs/b23_build/`) are records and no longer run.

**Step back:** the regime is now a fact of the record; the verdict and the check no longer depend on how it is defined.
One change a practitioner would make next: run `write_regime.py` on the 466 kept replay records, then a fresh step 5 on
the ideas whose book pays (the stored programs still carry the old rule: 412 of 480).

