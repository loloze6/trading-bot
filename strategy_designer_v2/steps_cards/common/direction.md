# A run's direction: where, and with what kind of idea, the next run searches

(Shared definition. **Status: in force since 2026-11-30 (topic 59, B24; the operator's decisions of 2026-11-30;
built, `runs/B24_BUILD_RUN.md`; awaiting the designer's proof).** It extends `target_box.md` (in force) and does not
sit beside it: one rule, one flag (`run_brief --target-box`), one file kept by the run (`target_box.json`), one theme
note. The operator, 2026-11-30: "With these three (box / category / period) we could cross check and give a direction
for further research workflow runs"; "Writer can be told and would know what it means. But we keep the way that it
also can be told one of them only or none". Code: `common/target_box.py`; the analysis that recommends it:
`orchestration/portfolio_analysis/`.)
**Changed 2026-12-02 (the operator's decision; `runs/DIRECTION_BY_MONEY_BUILD_RUN.md`): the box and the kinds are
chosen by the money, no longer by the market's days and the strategies named** (below, "The rule").

## Business objective, one question
**Where should the next run search, and with what kind of idea, so that what it finds fills what the portfolio lacks
where it does not pay?**

## What a direction is
**A run's direction is up to two parts, each optional: a box (a regime and a side, `regime.md`), and kinds of idea (a
source of return, a horizon: `idea_category.md`'s questions 2 and 4).** A run's target box (`target_box.md`) is its
first part. A run can be given both, the box only, the kinds only, or neither (a run as before).

## The rule that recommends it: the money left (since 2026-12-02)
**Business definition first.** A box is worth searching when **there was money to take there and the portfolio did not
take it**. This is the standard reading of **performance attribution against a benchmark**: the benchmark is a full
position on the box's side, held on every coin-day the portfolio trades that falls in the box; what the portfolio
earned there is set against it; the difference is **the money left**.
| Word | What it is, in plain words |
|---|---|
| **A box's need** | the money a full position on the box's side would have made on the portfolio's coin-days in the box: on each such coin-day, the coin's return (holding's, close to close) signed by the side (long: as is; short: its opposite), divided by the day's number of coins, as a contribution is counted (`contribution.md`); summed, in points |
| **A coin-day's box** | the coin's regime at the previous close (`regime.md`), as the contributions read it: need and supply are read on the same coin-days, in the same box |
| **A box's supply** | what the portfolio already takes there: the version's contributions in the box (`contribution.md`: the coin's regime at the previous close, the side of the position held then), **every strategy, whatever regime its idea names** |
| **A box's score** | **need minus supply: the money left**, in points |
| **The days read** | the weak windows (`period.md`) of the last portfolio version; every window when no window is weak |
- **The highest score wins.** **Ties** (scores equal to the hundredth of a point, as recorded): the larger need (more
  money there), then the map's order. **No box is recommended when the highest score is 0 or less** (the portfolio
  already takes all the money there was, in every box); the analysis says so ("No box recommended", `direction.json`
  with no regime and its reason) and `auto` then gives the run no box. One rule for every case.
- **The kinds inside the chosen box, by the same logic.** For each value of question 2 (source of return) and of
  question 4 (horizon): **score = the box's need minus what the portfolio's strategies of that kind took in the box**
  (a strategy counts in each value its recorded category holds, as in the supply's counts). The values tied at the top
  score are **all named** (a value no strategy of the portfolio holds took nothing: they tie at the box's need). "No
  source named by the config" is a count, never a recommended kind. **Why the box's need and not its money left:** the
  money left already subtracts every kind's take; subtracting one kind's take from it again would count that take
  twice. The ranking of the kinds is the same either way (the box's term is common to every value).
- **No box: no kinds** (there is no box to read them in).
- **Why this rule (the finding of 2026-12-02,** `runs/REGIME_OR_STRATEGY_PICTURE_RUN.md`, "Q1"): the rule before it
  (score = the market's share of the regime's days / (1 + the strategies naming the regime exactly)) said "falling calm,
  long" on v6, on the one-generation portfolio and on v8. A full long there lost **-149 points** in the falling-market
  windows; the short side made **+149**. Two words were at fault: (1) **need** counted days, the same for both sides,
  so the side was chosen by supply alone; (2) **supply** counted strategies by the regime their idea **names**, while
  the need and the losses are counted by the regime **of the coin-day**: v6's falling calm short was served (+23.0
  points in the falling-market windows) by a strategy naming no market (074-01.b1.d2), which the count did not see.
  Read in money, both are fixed: the need has a sign (a side), and the supply is what the portfolio really earns in the
  box. On the picture's numbers it points at **rising agitated, short** for v6 (need +14.8, taken +0.7) and **falling
  calm, short** for the one generation (+39.6, +2.5); the build's proof (`runs/DIRECTION_BY_MONEY_BUILD_RUN.md`)
  reruns both and v8.
- **Shown beside the score, never in it: the need by the label's later verdict** (since 2026-12-02,
  `runs/REGIME_OR_STRATEGY_TOOL_BUILD_RUN.md`). A box's money is of two kinds: made on coin-days whose label held (a
  specialist of the regime can take it) or was late (only a better reading of the regime, or an idea for the turn, can;
  `regime.md`, "A label's later verdict"). Each box's need is split so, for the box's label (both elements) and for each
  element (`direction.json`, `need_by_label`; `analysis.md`, below the ranked boxes). The score, the ranking and the
  recommended box are unchanged by it.
- **Shown beside the score, never in it** (visibility, unchanged): for each cell, the ideas tried (a step 5 verdict),
  confirmed, paying, in the portfolio, named exactly; so an **empty cell** (nothing tried) is told apart from a **cell
  tried and failed** (tried, none paying). The tried ideas whose plan names no regime, or whose side is not known, are
  counted apart (not placed).
- **The rule it replaces** (2026-11-30 to 2026-12-02): score = need / (1 + supply), need the market's share of the
  regime on the weak windows, supply the proven and profitable strategies naming the regime exactly, on the side; the
  kinds by the same count. `target_box.md`'s rule (the shares on every window) stays only for `auto` when the last
  version has no analysis.

## How a run is given it (`run_brief --target-box`, parts separated by ";")
| Value | The run's direction |
|---|---|
| `auto` | the box and the kinds the last analysis recommends (`orchestration/portfolio_analysis/<v>/direction.json`); when it recommends no box, no box (said in `target_box.json`, `box_from`); with no analysis of the last version: the box by `target_box.md`'s rule, no kinds |
| `auto box` / `auto kinds` | the box only / the kinds only, from the analysis |
| `falling calm, long` | that box (the operator's choice), as before |
| `source: trend, carry` / `horizon: weeks` | those kinds (the operator's choice); with a box or alone |
| nothing | no direction: no file, no note; the prompts as before |
Written once in `orchestration/loop/<run>/target_box.json` (`regime`, `side`, `chosen_by`, `need_from`, `table`: the
twelve boxes' need, supply and score; `box_from` when no box is recommended; `kinds`, `kinds_from`), kept when resumed; a call naming another box is refused (as before).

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
