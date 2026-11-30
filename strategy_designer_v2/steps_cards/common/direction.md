# A run's direction: where, and with what kind of idea, the next run searches

(Shared definition. **Status: in force since 2026-11-30 (topic 59, B24; the operator's decisions of 2026-11-30;
built, `runs/B24_BUILD_RUN.md`; awaiting the designer's proof).** It extends `target_box.md` (in force) and does not
sit beside it: one rule, one flag (`run_brief --target-box`), one file kept by the run (`target_box.json`), one theme
note. The operator, 2026-11-30: "With these three (box / category / period) we could cross check and give a direction
for further research workflow runs"; "Writer can be told and would know what it means. But we keep the way that it
also can be told one of them only or none". Code: `common/target_box.py`; the analysis that recommends it:
`orchestration/portfolio_analysis/`.)

## Business objective, one question
**Where should the next run search, and with what kind of idea, so that what it finds fills what the portfolio lacks
where it does not pay?**

## What a direction is
**A run's direction is up to two parts, each optional: a box (a regime and a side, `regime.md`), and kinds of idea (a
source of return, a horizon: `idea_category.md`'s questions 2 and 4).** A run's target box (`target_box.md`) is its
first part. A run can be given both, the box only, the kinds only, or neither (a run as before).

## The one rule that recommends it (the score of `target_box.md`, unchanged in form)
**score(cell) = need(cell) / (1 + supply(cell))**; the highest score wins.
| Part | Before (`target_box.md`) | Now |
|---|---|---|
| **A cell** | a box (12) | a box (12); then, inside the chosen box, a box x one value of question 2, and a box x one value of question 4 |
| **need** | the market's share of the box's regime on the 25 portfolio coins, every window | the same share **on the weak windows** (`period.md`) of the last portfolio version; every window when no window is weak (the operator: "today's rule"). A cell inside the box has its box's need: a market has no category |
| **supply** | the proven and profitable strategies whose idea names the box's regime exactly, on its side | the same count (the operator: "by the regime the idea names, as today"), in the cell: a strategy counts in each value its recorded category holds (`idea_category_record.md`) |
| **Ties** | the side with fewer strategies acting in the box at all; then the map's order | unchanged for the box. Inside the box, the values of equal top score are **all named**, never broken by a list order |
- **The share** is computed as the box reader computes it (each candidate's common record, its coin-days with a known
  regime, the mean over the candidates), by the regime in force (`regime.py`), restricted to the weak windows.
- **Why the weak windows:** a box is worth filling for the days the portfolio does not pay.
- **Why each question apart, not box x source x horizon** (changed from the proposal): with 11 strategies in the
  portfolio and about 130 paying, a three-way cell is nearly always empty; one question at a time keeps the counts
  readable. "No source named by the config" is a count, never a recommended kind.
- **Shown beside the score, never in it** (visibility): for each cell, the ideas tried (a step 5 verdict), confirmed,
  paying, in the portfolio, named exactly; so an **empty cell** (nothing tried) is told apart from a **cell tried and
  failed** (tried, none paying). The tried ideas whose plan names no regime, or whose side is not known, are counted
  apart (not placed).

## How a run is given it (`run_brief --target-box`, parts separated by ";")
| Value | The run's direction |
|---|---|
| `auto` | the box and the kinds the last analysis recommends (`orchestration/portfolio_analysis/<v>/direction.json`); with no analysis of the last version: the box by today's rule, no kinds |
| `auto box` / `auto kinds` | the box only / the kinds only, from the analysis |
| `falling calm, long` | that box (the operator's choice), as before |
| `source: trend, carry` / `horizon: weeks` | those kinds (the operator's choice); with a box or alone |
| nothing | no direction: no file, no note; the prompts as before |
Written once in `orchestration/loop/<run>/target_box.json` (`regime`, `side`, `chosen_by`, `need_from`, `table`;
`kinds`, `kinds_from`), kept when resumed; a call naming another box is refused (as before).

## The writer is told (the theme note)
The note pasted after the brief (step 1 for a run, step 2, every step 7 line; `target_box.py`, `theme_note`) is the
box's part, byte for byte as before, then, when the run has kinds, one block: **the kinds of idea this research looks
for, part of the brief's theme**, each value with its definition **read from `idea_category.md`'s tables** (the
definition column only; no example, no label in an idea's text). A run given neither gets an empty note.
- **No idea outside the direction is refused.** `run_idea` records, for a run given kinds, whether each tested idea is
  of them (`table.json`, field `in_kinds`: for each question named, one of its values is in the idea's recorded
  category); the loop records `in_box` as before. The run's reading counts both.

**Why this cannot leak:** it reads finished records (the last version's analysis, the map) before the run starts; the
note and the fields read the run's file, header lines and a plan's category.

## What this definition does not do
It does not write a brief, choose an idea (`select_next` is unchanged) or refuse an idea outside the direction.
