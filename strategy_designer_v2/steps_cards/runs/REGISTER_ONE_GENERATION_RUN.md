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
(2026-12-02, about 01:30 Paris; `register_one_generation/rebuild.py` (2,141 s), `rebuild.json`, `compare.py`,
`compare.json`; the register before is the one at `3f0ceb7f5d3`, saved before any change)

| # | Expected | Measured | |
|---|---|---|---|
| E1 | the 120 leave, only them | **120 left** (36 paying, 84 confirmed); 0 outside `order.json`'s list, 0 of its list still in the register | met |
| E2 | the replay's 25 enter | **25 entered**, all `replay_*`, all `paying`, each with a common record | met |
| E3 | every other book as it was | the **392** other rows of `books.json` **byte-identical**; their committed returns files identical (decompressed, byte for byte) | met |
| E4 | comparisons change only through the held set | see below: met in substance, not byte for byte | partly |
| E5 | candidates 133 → 122 | **133 → 122** (`update.candidates`; no version written) | met |
Totals: **512 → 417 books** (paying 133 → 122, confirmed 379 → 295), as expected.

**E4, the comparisons.**
- Pairs with the same two books, before and after: 41,918. **35,990 identical; 5,928 differ, all of them pairs whose
  own book is a confirmed book with returns rebuilt on this machine.** A confirmed book's returns are kept local, not
  committed: here they were rebuilt from its chart file, while the register before was built from the bars on another
  machine. The largest difference in a share explained is 0.000008 (median 0.0000004), the rounding of the chart
  file. Every pair built from committed returns (the paying books and the 19 held confirmed books) is identical. This
  is the cause `night_merge`'s replay named on 2026-11-25.
- Nearest relative or nearest held book moved for 51 entries of 368 compared: 45 because the old nearest left, 4
  because a book that entered is nearer, 2 (one book, `092-01.e1.e1.e1`, both fields) because its comparison before
  was older than its sibling `092-01.e1.e2.e1`. That comparison was made at 04:04 on 2026-11-29 and the sibling was
  added at 04:42, with no `--all` since. Today the sibling is nearer, at 0.85 against 0.43.
- **24 books not compared here** (confirmed, hourly: `hold_confirmed_1h_run`, `hold_ideas_1h_run`,
  `more_coins_1h_run`, `std_time_pilot_run`): neither bars nor a chart file nor committed returns on this machine.
  `--all` would stop at the first; the script lists them and keeps their comparison files as they were. **3 of them
  still name a book that left as their nearest** (`hold_confirmed_1h_run__017-03...g3`, `...017-03...g4`,
  `...017-04...g3`): stale until `--all` runs where their records are.

**The regime map** (`REGIME_MAP.md`, rewritten with the summaries): the specialists (proven and profitable books whose
idea names a regime), by cell:

| Regime | Long: before → after | Short: before → after |
|---|---|---|
| rising calm | 9 → 12 | 5 → 5 |
| rising agitated | 10 → 6 | 2 → 2 |
| choppy calm | 2 → 2 | 2 → 2 |
| choppy agitated | 5 → 3 | 0 → 0 |
| falling calm | 2 → 1 | 11 → 8 |
| falling agitated | 16 → 2 | 11 → 2 |

The strategies acting in every regime are unchanged (81 long, 2 short, 14 both). Lines 7.e and 7.g read this map
to look for discoveries: the falling cells now read thin.

**Tests** (the pinned venv, pandas 2.3.3): before, on a clean copy of `3f0ceb7f5d3`: **287 passed**. After, on this branch:
**290 passed**, 0 failed (the 3 new tests: the regime's `built_for`, the register's rule, the final test's refusal).

## Step back
- **What it shows:** the rule makes the register hold one generation, with no list and no hand edit: the 120 named
  by the replay's list, found by reading each result's config, and nothing else touched. The suggested rule (the
  plan's declaration) would have kept none of the replay's 25: their plans are the old bytes; the config is the fact.
- **What changes for the tools that read the register:**
  - `combine`'s step 10 (`update.py`): the list of candidates is now 122, not v6's 133. **The next call writes v7**:
    `run_idea` calls it after a candidate's common record, `night_merge` at the end. It was not run here.
  - `select_next`: a repair's parent among the 120 now reads "no evidence" (0.5) in place of its difference; every
    other book's difference moves only where its nearest held book left (23 of 368).
  - The regime map and the target box (`common/target_box.py`): the falling cells thin out (above); a run's target
    box chosen from the map moves toward them.
  - The portfolio's analysis (`portfolio_analysis`), `update.py --measure-again` and the final test read a version's
    books in `books.json`: on v1 to v6 they no longer find the books that left. The final test now refuses such a
    version before its record (tested); the analysis and the measure again stop with an error (not changed: they are
    history, `portfolios/INDEX.md`).
  - The census (B21, `topics/57_review/b21/census.py`) reads the tested ideas, not the register: unchanged.
- **Untested:** `update.py` on the new register (it would write v7); `select_next` and the target box run on the new
  register; the 24 hourly books' comparisons; `night_merge` end to end with the rule.
- **One change a practitioner would make next:** build v7 on these 122 candidates with A19's two rule changes (rule
  3 dropped, rule 4 on the shared box's days), as decided; and rerun `--all` where the 24 hourly records are, so that
  their comparisons read today's held books.
