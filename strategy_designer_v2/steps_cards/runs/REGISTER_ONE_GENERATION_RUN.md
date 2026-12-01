# REGISTER_ONE_GENERATION (2026-12-01): the register reads one generation of strategies, by rule (written before the rebuild)

**The operator (2026-12-01, through the designer; next steps A19):** "the old-state entries leave the register, and the
new-regime versions that qualify enter it, so that the portfolio reads ONE generation of strategies"; portfolios v1 to
v6 are kept as history, with one line saying they hold old-state strategies. No version is published here.

## Purpose
One question: **once the rule "a result of the regime in force" (`common/regime.md`) is where the register reads its
books, does the register hold exactly today's generation: the 120 old-state books out, the replay's qualifying books
in, every other book as it was?**

## The real mechanism (read before designing the rule)
- The register's list of books is `books.json`. It is **not** rebuilt from the runs' files: it is **accumulated**, one
  row per `add` (called by `run_idea` for every confirmed idea), merged by key by `night_merge`. `--all` reads it and
  rewrites the derived files (comparisons, `COMPARISONS.md`, `MATRIX.md`, `matrix.csv`, `REGIME_MAP.md`); it never
  dropped a row. So a rule in `--all` alone would not stop `add` from bringing an old result back, and a rule in `add`
  alone would not remove the rows already there.
- So the rule is in the one definition of "a book of the register", `kind_of` (read by `add`), and `--all` applies it
  to every row first (`leave_by_rule`: a row that is no longer a book of the register leaves, with its comparison and
  its returns, the register's own files). `night_merge` calls `--all`: a night's merge applies it too.
- What tells the two generations apart (measured, see `common/regime.md`): not the plan (no plan declares
  `regime-method:`, and the replay's plans are the old bytes), but the config the backtest ran on: `profile_*`
  components (the market profile) against `regime_*` (the method in force).
- The replay's 25 records were in the standard store without their bars (gitignored); their bars were restored, locally
  and uncommitted, from the packs of the data branches `regime-replay-s1..s16` (only missing files written; 4,794 bar
  files, 25 records), so that `add` can compute their returns as for any book.

## Method (fixed input: the register at `3f0ceb7f5d3`, 512 books, saved before any change)
1. The rule applied (`leave_by_rule`), then the replay's books added by the standard call (`add RECORD --run RUN
   --no-compare`, each confirmed record of `05_verification/replay_*`), then `--all` (every book compared again), all
   under the pinned venv (pandas 2.3.3).
2. Compared with the saved register: `books.json` entry by entry; the returns files; the comparisons' nearest relative
   and nearest held book; the candidates' count (`update.candidates`, no version written).
3. `update.py` is **not** run: it would write v7 (the list of candidates changes). Nothing under `portfolios/` but the
   INDEX's history line changes.

## Expected outcomes (written before the rebuild; dry run of the rule in memory: 120 leave, 0 change kind)
| # | Outcome | Shown by |
|---|---|---|
| E1 | The 120 leave, and only them | the keys that left = the books of `topics/57_review/regime_retest/order.json` in the register (120: 36 paying, 84 confirmed) |
| E2 | The replay's 25 enter | 25 new keys, `replay_*`, all kind `paying`, each with a common record (the replay stored only its paying ideas; none is confirmed and not paying) |
| E3 | Every other book is as it was | the 392 other rows of `books.json` byte-identical; their returns files byte-identical |
| E4 | The comparisons change only through the held set | the comparisons are relative to the held books (36 paying out, 25 in): their nearest relative may move; every pair with the same two books gives the same numbers |
| E5 | The candidates | 133 before; 133 − 36 + 25 = **122** after |
Totals expected: 512 − 120 + 25 = **417** books (122 paying, 295 confirmed).

## Reading
(to be written after the rebuild)

## Step back
(to be written after the reading)
