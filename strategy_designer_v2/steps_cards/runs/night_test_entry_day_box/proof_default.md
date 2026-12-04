# Proof: the options at their default leave every file unchanged (2026-12-04, about 01:10 Paris)

`rebuild.py OUT v8 v11` (no option) run twice on the same inputs: with the code before the change (commit 6040d78e0a4's
helpers, run before any edit) and with the changed code at its default. Compared byte for byte (`cmp`):
| Version | boxes.csv | portfolio.json | measures.json | analysis.md | contributions.csv.gz | direction.json | periods.csv | supply.csv |
|---|---|---|---|---|---|---|---|---|
| v8 | same | same | same | same | same | same | same | same |
| v11 | same | same | same | same | same | same | same | same |
16 of 16 identical.

Against the stored files (`combine/portfolios/<v>/`, `portfolio_analysis/<v>/`):
- **v11:** boxes.csv, every analysis file: identical; portfolio.json identical in every field but `made_utc` and `commit`
  (not written by the rebuild); measures.json identical.
- **v8:** boxes.csv, contributions.csv.gz, periods.csv identical; portfolio.json identical in every field but
  `made_utc`, `commit`. Allowed differences, named: `measures.json` lacks only the `final_test` block step 12 added
  to the stored file after the build; `supply.csv`, `direction.json` and `analysis.md` differ only in the counts of
  ideas tried (1,548 when v8 was analysed, 1,715 tonight: the runs since); the twelve boxes' need, supply and score,
  the kinds' takes and scores, and the box (rising agitated, long) are identical.
