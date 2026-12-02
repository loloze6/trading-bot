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
(to be written)

## Untested
(to be written)
