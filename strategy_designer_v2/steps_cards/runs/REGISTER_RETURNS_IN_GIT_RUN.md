# The register's returns in git (2026-12-02)

Branch `register-returns-in-git` (from `ccr-6624e33e-aakrpv`). Decided by the operator (2026-12-02), option A: every
book's daily returns (the register's `returns/<key>.csv.gz`, the input of its comparisons) are committed in git, for
paying and confirmed books alike, so that `ideas_similarities_check --all` and `night_merge` run in a fresh container
from the clone alone (`orchestration/research_loop/card.md`, precondition 2).

## Purpose
Make the register rebuildable from the clone alone: no book whose returns exist only on the machine where its run
happened.

## The state before (measured in a fresh container, 2026-12-02, at `4107a28b7e3`)
The register: **417 books** (122 paying, 295 confirmed; 299 daily, 99 hourly, 19 four-hour).

| What a fresh container has for a book | Books | Daily | 4-hour | Hourly |
|---|---|---|---|---|
| Its returns committed (`returns/`): the 122 paying and the 19 portfolio books not paying | 141 | 110 | 12 | 19 |
| No returns, but its record's committed chart file (`chart_bars.csv.gz`): returns rebuilt by `--all` | 252 | 189 | 7 | 56 |
| Neither returns, nor bars, nor a chart file: `--all` stops on the first | **24** | 0 | 0 | 24 |

The 24: `hold_confirmed_1h_run` 17, `hold_ideas_1h_run` 2, `more_coins_1h_run` 1, `std_time_pilot_run` 4, all
confirmed and not paying. "Local only" (`returns/confirmed/`, git-ignored): 0 here; on the machines where the runs
happened, the 276 others.

Size of a returns file (the 141 committed): daily 36 KB, 4-hour 0.26 MB, hourly 0.95 MB (at most 1.07 MB); in all
**25.1 MB**. An hourly file holds its hours, 4-hour blocks and days; for comparison, a committed hourly chart file is
4.1 MB on average (115 records), a daily one 0.24 MB (451).

## The rule (written in `orchestration/ideas_similarities_check/card.md`, "Storage and naming")
Every book's returns are kept with the register, in git, from the day the book enters it. A book's returns are what
the register compares; whoever rebuilds the register must find them in the clone. Why it fits "records stay small":
it is the summary of a backtest, one row per period and its return (7 significant digits), not the backtest; smaller
than the chart file it is drawn from (an hourly book 1 MB against 4.1 MB). Added by this run: about 90 MB, against a
repository of 2.7 GB whose committed chart files weigh 532 MB. The size does not argue otherwise.

## Method
1. The 252 with a chart file: returns written by the register's own writer (`write_returns`, the same as `add`), from
   the chart file (`book_returns.coin_window_frames`: bars when on the machine, else the chart file).
2. The 24 with nothing: searched first in every branch of origin (tips and history, the records' window bars, chart
   files, the packs `replay_records/*.tar.gz` and `common_records/*.tar.gz` of the data branches `regime-replay-s*`,
   `replay-*`): **none found** (the only chart files under these runs' names are other records, `common/`, of two of
   them). So each was rerun once with step 4, its plan, its run's coins and folds (no `data_use.json` in these runs),
   into a scratch folder (the committed record untouched), then its returns written from the rerun's bars.
3. Changed: the writer (`add` writes every book's returns to `returns/<key>.csv.gz`; `returns_file`, `leave_by_rule`
   read and remove that one place); `register/.gitignore` (its one line, `returns/confirmed/`) removed; the test that
   asserted the old place.
4. Proof in a fresh clone of the branch (below).

## Expected outcomes (written before the reruns and the proof)
| # | Outcome | Shown by |
|---|---|---|
| E1 | The 252 written from their chart files | 252 files, about 65 MB |
| E2 | Each of the 24 reruns gives back its record | per coin and window, `metrics.json` equal to the committed one, the manifest's data block equal |
| E3 | 417 of 417 books have a committed returns file | `git ls-files register/returns` against `books.json` |
| E4 | In a fresh clone, `--all` runs to the end | exit 0, "417 books compared" |
| E5 | Its outputs equal the committed ones, but where a recovered file changes a comparison | `books.json` byte-identical; comparisons listed with the size of each change (expected: small, from chart files of 6 significant digits against bars) |
| E6 | `night_merge` on a small fixture runs in the fresh clone | its tests pass there |
| E7 | The cards' tests pass | the suite |

## Reading
(2026-12-03, about 05:00 Paris; the scripts and their outputs stayed in the session's scratch folder, the numbers are
here)

| # | Expected | Measured | |
|---|---|---|---|
| E1 | the 252 written from their chart files | **252 written, 64.6 MB** (189 daily, 7 four-hour, 56 hourly) | met |
| E2 | each of the 24 reruns gives back its record | **24 of 24**: every window's `metrics.json` equal to the committed one and the manifest's data block equal, **3,618 windows** (23 records × 144, one with more coins, `more_coins_1h_run`, 306) | met, see below |
| E3 | 417 of 417 books with committed returns | **417 of 417**; no returns file of no book; all returns **114.7 MB** (25.1 before) | met |
| E4 | `--all` runs to the end in a fresh clone | fresh shallow clone of the branch from GitHub (`0f4d0518bd7`): **exit 0, "417 books compared", 1,791 s** | met |
| E5 | outputs equal but where a recovered file changes a comparison | `books.json`, `INDEX.md`, `MATRIX.md`, `matrix.csv`, `REGIME_MAP.md` **byte-identical**; of 423 committed comparisons, **399 identical** (their time of making apart), **24 changed**: exactly the 24 rerun books, see below; `COMPARISONS.md`: 3 lines | met, with a finding |
| E6 | `night_merge` on a small fixture in a fresh clone | its tests pass there (8); the helper itself on a new fresh clone (`109e97a3504`): **merged, register rebuilt (exit 0, 417 books), portfolio update exit 0 (no new version), 1,809 s**; the register after it equal to the committed one | met |
| E7 | the cards' tests pass | **333 passed** on the branch; **334 passed** in the fresh clone (with the new test) | met |

**E2: step 4 "unchanged" means at the record's own commit.** Rerun first with today's code, the first book gave other
trades (BTC, first window: 120 trades in place of 175): the venue's cost per coin changed after these records were
made (2026-11-20; BTC 2.5 → 0.1, ETH 4 → 0.5, the others added), the data block identical. So each book was rerun with
the step 4 and engine of the commit its record names (`manifest.json`, `git_sha`; 13 commits, 8 of them marked
"-dirty"), in a slim worktree of that commit (the bot, the cards' common code and step 4's helper; the price files of
today where the commit lacked one, their hash checked by the manifests), the plan and its config as committed today.
The record came back exactly, every time. Time: **16,605 s (4.6 h) of reruns**, 7 to 47 min each, 4 cores; one rerun
cut by a container restart was deleted and run again. The returns were then written from the rerun's bars by the
register's writer. A finding for the workflow: **a record of before 2026-11-20 cannot be remade by today's step 4**;
its result is that of its own commit (the register already holds books made on different engines: `INDEX.md`'s
"Engine" column).

**E5: the 24 comparisons were stale, not changed by the recovered files.** Their committed comparisons dated from
2026-11-27, before the one-generation rebuild (2026-12-02), which could not compute them (no returns, no record): they
still listed 36 held books that have since left the register and lacked 27 that entered. Rebuilt, every pair present on
both sides has the **same numbers (largest change of a share explained: 0.0, of what is left's t: 0.0; against
holding: 0.0)**; the nearest relative moves for 3 (`017-03…g3`, `017-03…g4`, `017-04…g3`) and the nearest held book for 2
of them, because the old one left the register (e.g. `017-03…g3`: `night8_choppycalm_run__058-02…e1` 0.041, gone, →
`paying_rerun_run__019-03…b1` 0.032). They are committed rebuilt, with `COMPARISONS.md`. The 393 other books' returns
(141 committed before, 252 written from chart files) give comparisons identical to the committed ones: the chart files'
6 significant digits change no number written.

**A defect found and fixed: 6 comparisons of no book.** The register held 423 comparisons for 417 books: 6 left by books
that left before `leave_by_rule` existed (3 of `hold_confirmed_1h_run`, 2 of `night4_weekend_run`, 1 of `night_run`).
`--all` now removes any comparison or returns file of a key that is no book (`no_book_files`, one rule; its test); the
12 files are removed.

**E6, `night_merge`.** The fixture, on a new fresh shallow clone of the branch: a base commit with one of the 24 hourly
books removed (its line, returns and comparison), the working branch moved on by one commit, and a night branch that
brings the book back with its committed returns. `night_merge.py night-fixture --python VENV --no-tests`: merged (0
conflicts), `--all` exit 0 ("417 books compared"), `update.py` exit 0 ("the list of candidates (122) and the rules are
those of v8: no new version"), its two commits written, nothing pushed. The register after it against the committed
one: `books.json` and the 5 pages byte-identical, 417 of 417 comparisons identical (their time of making apart). It
also printed brief numbers used by several briefs (031 to 094), as on any merge: not of this run.

## Untested
- `night_merge` on real night branches (only the fixture above); a conflict on a returns file (two branches writing the
  same key differently) stops the merge like any unresolved file: not exercised (keys carry the run, so two sessions
  write different keys).
- The bot's tests were not rerun: `trading-bot/` is not touched.
- The size over time: each new hourly book adds about 1 MB to git, a daily one 36 KB; not a gate, recorded.
- Every `--all` rewrites each comparison's time of making (`made_utc`): a rebuild commit touches every comparison file
  (417), as before this run; not changed.
