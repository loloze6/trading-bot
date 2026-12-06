# Topic 64: merging the index files record by record

Status: built 2026-12-06 (night_merge rule 9; proof in `orchestration/night_merge/card.md`)  
Where: `orchestration/night_merge/` (its merge of the step folders' INDEX.md and `common_record/INDEX.md`)  
Opened: 2026-12-05, by the designer, from the merge of `data-hourly-9-coins` (commit `ca26bc3b90d`)

## Question
**When two branches rerun records in the same folders, does the merge keep exactly one line per record, the newer
one?**

## Seen
- `data-hourly-9-coins` and the working branch (the stable-bars sample) both rewrote lines of 7 index files:
  the `common/backtests`, `verdicts` and `checks` INDEX.md of `paying_rerun_run` and `retest_weekend_run`, and
  `common_record/INDEX.md`.
- Git's line merge reported no conflict, but it kept an old and a new line for 5 records (e.g. 026-04 …extends-week:
  a 289 coin-windows line and a 291 line).
- Resolved by hand, record by record (base, then each side's changes; a record changed on both sides would be a fault):
  312 of 312 lines of `common_record/INDEX.md` equal to the line `common_record.index_line` writes from the result.
- `night_merge.py` merges `common_record/INDEX.md` with `merge_lines` (git merge-file), and the step folders'
  INDEX.md with git's default merge. Both can do the same.

## Why it matters
An index that lists a record twice gives a reader, or a helper that reads it, two different verdicts for one book.

## Options
| Option | Gain | Risk |
|---|---|---|
| A. night_merge merges every "key: line" INDEX.md key by key (the rule used by hand) | one rule for all index files; a clash is a fault, not a guess | small code in night_merge, with its test |
| B. Rebuild each index from its result files after the merge | always equal to the files | needs a rebuild function per step |

Recommended: A, the rule already applied by hand on this merge, with a test on this merge's case.

## Decisions
| Date | Decision | By | Why | Rejected, and why |
|---|---|---|---|---|

## Status and next
Built on the operator's go (2026-12-06, "Go for 2"): rule 9 of `night_merge`, replayed on this merge (identical tree), 3 tests.
