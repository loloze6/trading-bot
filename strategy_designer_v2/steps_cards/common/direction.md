# A run's direction: where the next run searches, from what the portfolio lacks

(Shared definition. **Status: proposed 2026-11-30, for the operator's review; not in force.** Topic 59. It extends
`target_box.md` (in force) and does not sit beside it: one rule, one file kept by the run (`target_box.json`). The
operator, 2026-11-30: "With these three (box / category / period) we could cross check and give a direction for
further research workflow runs.")

## Business objective, one question
**Where should the next run search, so that what it finds fills what the portfolio lacks where it does not earn?**

## What a direction is
**A run's direction is the target the portfolio's analysis recommends: a box (a regime and a side, `regime.md`) and,
inside it, the kinds of idea (a source of return and a horizon, `idea_category.md`) that the portfolio's candidates
leave empty, with the counts that make it the choice.** A run's target box (`target_box.md`) is the direction's first
part; the category is its second.

## The one rule (it replaces the score of `target_box.md`; same form)
**score(cell) = need(cell) / (1 + supply(cell))**; the highest score wins.
| Part | Today (`target_box.md`) | Proposed |
|---|---|---|
| **A cell** | a box (12) | a box (12), then inside the chosen box a cell box x source of return x horizon |
| **need** | the market's share of the box's regime on the 25 portfolio coins, **all windows** | the same share, **on the coin-days of the weak windows** (`period.md`) of the last portfolio version; all windows when no window is weak (Open 2). A cell's need is its box's: a market has no category |
| **supply** | the proven and profitable strategies whose idea names the box's regime exactly, on its side | the same count, in the cell (the strategies' recorded category, `idea_category_record.md`) |
| **Ties** | the side with fewer strategies acting in the box at all; then the map's order | unchanged for the box. Inside the box, cells of equal score are **all named**, never broken by a list order: the direction is the box and the set of kinds of idea tied at the top |
- **Why the weak windows:** the box is worth filling for the days the portfolio does not earn; a large box where the
  portfolio already earns is not what it lacks. On all windows, the rule is today's.
- **Why the category is a second level and not a factor of the need:** the need is a market fact (days), the category
  a fact about ideas; only the supply can be counted by category.
- **Shown beside the score, never in it** (visibility): for each cell, the ideas tried (a step 5 verdict), confirmed,
  paying, and in the portfolio; and the cell's contribution in the weak windows (`contribution.md`). So an **empty
  cell** (nothing tried) is told apart from a **cell tried and failed** (tried, none paying). Whether to prefer one
  over the other is not ruled (B21: enforcing variation, or diving into the winning kind, is not supported as a
  rule).

## Kept in the run
`orchestration/loop/<run>/target_box.json` as today, with: `need_from` (the version and its weak windows, by number),
the twelve boxes' table, and `kinds` (the tied cells inside the box, each with its counts). `run_brief --target-box
auto` reads the last analysis's `direction.json` (`orchestration/portfolio_analysis/card.md`, proposed); `--target-box
"<box>"`, the operator's choice, is unchanged.
- **Whether the prompts name the kinds of idea** (the theme note, `target_box.py`, `theme_note`): not proposed now; the
  first runs keep today's note (the box only) and the reading counts how many of their ideas fall in the named kinds
  (Open 4 of topic 59).

**Why this cannot leak:** it reads finished records (the last version's analysis, the map) before the run starts.

## What this definition does not do
It does not write a brief, choose an idea (`select_next` is unchanged) or refuse an idea outside the direction.
