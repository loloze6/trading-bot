# Does a candidate of another kind of idea help the portfolio more? (2026-12-04; purpose written before the measure)

Asked by the designer's session (operator's go, 2026-12-04: measure only; topic 61, "our ideas are almost all alike").
Finished records only: the 114 candidates outside v9 (`night_loop_aim/q2c_candidates.csv`), each added alone to v9 at
its rule-5 weight, at the 17 rolling cuts 12-28 of `MEASURE_BOX_THEN_FIT_RUN.md` (same construction, unchanged). Each
candidate's kind from its config (`common/idea_category.md`, `idea_category.py`). No backtest, no model call, nothing
in `trading-bot/`, no portfolio version, the final coins never read, the sealed holdout never opened. Script and
outputs: `measure_idea_kind_help/`, pinned venv `/home/user/venv`, branch `measure-idea-kind-help`.

## Purpose
The box-then-fit test ended on the idea generation: 77 of the 114 candidates are "price, trend" ideas, 104 read price
alone, and no ranking of them finds candidates that help v9. The aim of topic 61 is to bring the variation of kinds
into the workflow, **but only if variation helps**: we saw it is missing, not that it would help. Core question: **does
a candidate of a kind the portfolio does not hold help v9 more than one of a kind it holds?**

## Business definitions (plain words)
- **Help after a cut**: v9's Sharpe with the candidate added, minus v9's Sharpe, on the windows after the cut (as the
  box-then-fit test). Mean over the 17 cuts and the candidates of a group; **share helping**: share of
  (candidate, cut) pairs above 0.
- **Kind**: information + source of return (`idea_category.md`, questions 1 and 2).
- **Distance in kind from the portfolio**: the share of v9's own strategies that have the candidate's kind (0 = a kind
  v9 does not hold; "rare" = under 20 %).
- **Correlation with v9**: of the candidate's daily return with v9's, on windows 1..t (median over candidates and cuts).
- **Luck figure**: shuffle the kind label across the 114 candidates 2,000 times; the share of shuffles whose group
  difference in mean help is at least the real one. Also read **within the box** (each candidate's help minus its
  box's mean at that cut), since the falling calm boxes carry most of the harm and kinds are not spread evenly over
  boxes.
- **Big enough to conclude**: the smallest difference the sample can detect (80 % of the time, at 5 %) is 2.8 times the
  shuffle's spread; a real difference smaller than that would be missed.
- **Why this cannot leak**: the correlation at cut t reads windows 1..t only; the help reads windows after t only;
  kinds come from configs; nothing written here is read by a step, a rule or a run.

## Groups compared
| Group | Against |
|---|---|
| not "price, trend" (37) | "price, trend" (77) |
| reads more than price (10) | price alone (104) |
| kind absent from v9 | kind present in v9 |
| kind rare in v9 (under 20 % of its strategies) | kind common in v9 |

## Expected outcomes
| # | Outcome | Meaning | Next |
|---|---|---|---|
| K1 | Other kinds help more (mean help and share helping), lower correlation, luck under 5 %, also within the box | variation helps: worth bringing into the workflow | propose where it enters as one rule |
| K2 | Other kinds help less or the same, the sample big enough to see a useful difference | variation as tried so far does not help | topic 61 stays a coverage note; step back to another aspect |
| K3 | A difference in the right direction but within luck, or the sample too small to see it | the 114 cannot answer | design the smallest experiment that can |
Expectation: **K3**. 37 and above all 10 candidates, mostly variants of the same few runs, are few; the last run
already found the kind explained nothing beyond luck on one split (adjusted R² 0.01, luck 31 %).
