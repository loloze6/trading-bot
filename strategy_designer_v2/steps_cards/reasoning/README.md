# Reasoning: the research's direction, from the portfolio's gaps to ranked research directions (topic 72)

**Scope (the operator, 2026-12-16): the reasoning workflow is a loss-remediation workflow.** Its chain (why → need →
how → box → theme, then the judge) starts from "why does the portfolio lose money?" and works on one lever of a
stronger portfolio: losing less in the portfolio's worst falls (the falls that set its size). The other lever, earning
more, is not covered.

**The question (R1, the operator, 2026-12-10): "How can we build a stronger portfolio?"**: standard, for any portfolio,
any time; never a question tied to a date or a decline. **Its one output: research directions** (`../common/direction.md`,
"A research direction"): what the research workflow should look for next, where (a box), with which information, and
the measured gap it would fill, each ready for `run_brief` (a theme, a target box), ranked by the gap's size.
**Why it exists (R2):** the main workflow runs a brief and builds the portfolio; the layer answers the third move, what's next: the next brief, and its box, that would let the runs find a stronger portfolio. **Where it sits (R3):**
on top of the research loop (steps 1 to 7) and the portfolio creation logic (`combine`). **What it does not do (R4):**
"resoning is supposed to give direction to research workflow. Not challenging the whole workflow or the portfolio
creation logic": no hypothesis on the workflow's rules, the judge, the admission, the sizing or the portfolio's
composition; the judge (`judge/`) and the replay (`replay/`) stay tools for the operator, not planned by the layer.

The layer (`../topics/72_the-research-reasons-like-a-step-back.md`) diagnoses a portfolio version, writes hypotheses
on where new strategies could make it stronger (`../common/hypothesis.md`, "What the reasoning layer writes"), tests
the cheapest one that separates them (a comparison), reads the verdict, challenges it, and chooses the next question; a
supported hypothesis ends in a research direction, a rejected one sends it to another aspect. It changes nothing that
trades. Its directions are launched by hand (`run_brief --theme ... --target-box ...`); the research loop does not read them by itself (topic 72).

## The layer in four steps (the operator's design, 2026-12-13; built 2026-12-13, branch `reasoning_layer_v2`)
| Step | Folder | What it does | AI |
|---|---|---|---|
| 1. Diagnosis | `diagnosis/` (`helper/facts.py`: the facts alone, the same functions as `diagnose.py`) | the 16 comparisons of the diagnosis set: the facts | no |
| 2. Hypotheses | `hypotheses/` | strategies the portfolio lacks, each with a position and an address (`../common/hypothesis.md`, decided part); a step back writes others for the rejected | one call |
| 3. The need | `room/` | per market type, from the portfolio's 5 loss periods in the sizing's frame: two strengths (medians); every research target (box, position) with room, its strength and its need sentence ("I need: ..."), every number kept | no |
| 4. Rank | `rank/` | expected gain = the chance × what a find adds, drawn (Thompson), seed kept (`../common/reasoning_cycle.md`) | no |
| the chain | `directions/` | 1 → 2 → 3 (→ 2 step back, bounded by turns and USD) → 4; writes the ranked research directions (theme, box, position, bar, `run_brief` command) | no |
```
python3 reasoning/directions/helper/directions.py --campaign C --python VENV [--budget USD] [--turns N] [--seed S]
```
The steps `plan_test/`, `read_test/`, `challenge/` and `cycle/` below belong to the earlier design (2026-12-10); they
stay until the operator's clean-up list.

The notions are defined once, in `../common/`: `hypothesis.md` (A), `comparison.md` (B), `change.md` (C),
`reasoning_cycle.md` (D), `information.md` (E), `replay.md` (F), `trading_principles.md`. The live portfolio's arithmetic is one module,
`../common/portfolio_book.py`.

## The functions and steps (one folder each, the layout of every step: `card.md`, `helper/`, `validation/`, `<campaign>_run/`)
| Folder | Notion | What it does | AI | Status |
|---|---|---|---|---|
| `comparison/` | B | runs one comparison specification on the records | no | built and proven 2026-12-10: reproduces the market regime check and the worst falls; 50 tests |
| `judge/` | C | judges one change (add, modify, remove) on the portfolio, over its band; **the operator's tool since R4** (not planned by the layer) | no | built and proven 2026-12-10: reproduces every protection of 2026-12-09 exactly; verdicts over the band; 11 tests |
| `information/` | E | the catalogue of what a strategy can read, by kind, coin and history | no | built 2026-12-10: catalogue of 136 files, 48 coins; 3 tests |
| `diagnosis/` | D | the fixed diagnosis set of comparisons on a version (16 since 2026-12-11: the portfolio's gap, `../common/portfolio_gap.md`: where its falls come from by box, its days of loss, what moves with it; the facts carry the gap by market state, written by code), then "how can we build a stronger portfolio?": the first hypotheses, in the frame | one call | built 2026-12-10: 12 comparisons on the live portfolio (2 min 46 s); exercise 4 to 5 of 7 findings; 8 tests |
| `plan_test/` | D | a hypothesis's test: a comparison, or a pipeline plan (the research direction: theme, box, information), and its expected outcomes (R4: never a change or a replay) | one call | built 2026-12-10: exercise 28 to 29 of 30; **reframed to R4 2026-12-10**: comparison or pipeline only (`../cycle/validation/r4_frame.md`) |
| `read_test/` | D | the verdict by the expected outcomes; supported: its research direction (a pipeline child with its gap in points); rejected: hypotheses on another aspect | one call | built 2026-12-10: exercise 6 of 6 verdicts, 2 of 3 expected children; 15 tests |
| `challenge/` | D | the verdict against the checklist and the trading principles: kept or reopened | one call | built 2026-12-10: exercise 6 of 6 decisions; 16 tests |
| `cycle/` | D | the campaign: chooses the next hypothesis, calls the steps (comparison), writes the research directions (`directions/`), keeps the register and the report, which ends with the ranked directions | no | built 2026-12-10: proof on stubs (order, choice rule, budget, resume); **reframed to R4 2026-12-10**: research directions written and ranked (`cycle/validation/r4_frame.md`) |
| `replay/` | F | runs one rule of the workflow again with one setting changed (step 5, admission, sizing, regime), side by side, and judges the portfolio it gives; **the operator's tool since R4** | no | frame built 2026-12-10; the four parts in build |

## The contracts (how the steps call each other; every helper runs on the pinned venv, `../common/pinned_environment.md`)
```
VENV reasoning/comparison/helper/compare.py SPEC.json --out RESULT.json
VENV reasoning/judge/helper/judge.py CHANGE.json --out RESULT.json
VENV reasoning/replay/helper/replay.py SPEC.json --out RESULT.json
VENV reasoning/information/helper/catalogue.py                      -> information/catalogue.md, catalogue.json
VENV reasoning/diagnosis/helper/diagnose.py  --campaign C [--portfolio P] [--model M]
VENV reasoning/plan_test/helper/plan_test.py --campaign C --hypothesis H [--model M]
VENV reasoning/read_test/helper/read_test.py --campaign C --hypothesis H [--model M]
VENV reasoning/challenge/helper/challenge.py --campaign C --hypothesis H [--model M]
python3 reasoning/cycle/helper/cycle.py --campaign C --python VENV [--portfolio P] [--budget USD] [--turns N]
```
Model default: `claude-opus-5-5`, called by `../common/lib.py`'s `call` (closed book, its cost recorded). P defaults to
the live file `trading-bot/portfolios/v8_24coins/portfolio.json`.

## The files of a campaign C (each step writes in its own folder; one file per hypothesis)
```
reasoning/diagnosis/C_run/facts.json, facts.md        the diagnosis set's results (code)
reasoning/diagnosis/C_run/hypotheses/H001.json ...    the first hypotheses (common/hypothesis.md fields)
reasoning/diagnosis/C_run/call.json                   the model call: prompt sha, cost, seconds
reasoning/plan_test/C_run/H001.json                   {"hypothesis", "kind": comparison|pipeline|untestable,
                                                       "spec" | "direction" ({"theme", "target_box", "information"}) | "request",
                                                       "expected": [{"id", "rule", "verdict"}], "why", "cost"}
reasoning/comparison/C_run/H001.json                  the comparison's result (common/comparison.md)
reasoning/read_test/C_run/H001.json                   {"hypothesis", "verdict": supported|rejected|open,
                                                       "outcome_met", "reading", "new_hypotheses": [...], "cost"}
reasoning/read_test/C_run/hypotheses/H00k.json        the children it wrote (a pipeline child: + "gap_points", "gap_evidence")
reasoning/challenge/C_run/H001.json                   {"hypothesis", "decision": keep|reopen, "checklist": {...},
                                                       "principles": [...], "redo", "cost"}
reasoning/cycle/C_run/hypotheses.json                 the register, rebuilt from the files above
reasoning/cycle/C_run/journal.jsonl, report.md, INDEX.md
reasoning/cycle/C_run/directions/H00k.json, H00k.theme.txt  a research direction (common/direction.md): theme, target_box,
                                                       information, gap, gap_points, evidence, rank, command (run_brief)
```
**A test id:** a hypothesis's first test is its id (`H001`); a hypothesis tested again (reopened by its challenge) is
`H001.2`, `H001.3`: every step accepts `--hypothesis H001.2` and writes `H001.2.json`; the plan of a retest is the
challenge's redo, copied by the cycle to `reasoning/cycle/C_run/plans/H001.2.json`; when the challenge kept an open
verdict (no redo), `plan_test` writes the new test, given the earlier tests' plans and readings so that it never repeats one. An `untestable` plan carries the
information request (`common/information.md`) under `request`.

A `pipeline` plan is a research direction: the cycle writes it in `cycle/C_run/directions/` (its theme in a text file,
its `run_brief` command with the box) and ranks it in the report by its gap (`../common/reasoning_cycle.md`); the cycle
does not run it. A pipeline child waits until its parent is `supported`. A hypothesis `out of frame` (its aspect or its
test kind, `../common/hypothesis.md`) is listed, never tested.

## The JSON shapes (exact keys)
- **A comparison specification** (`common/comparison.md`):
  `{"subject": "portfolio|strategies|trades", "portfolio": path or null, "measure": "...", "split": [...],
  "filter": {"coins": "all|old", "sides": "all|long|short"}, "baseline": "none|holding|random_entry|other_part",
  "parts": {"choose": [start, end], "judge": [start, end]} or "all", "period_split": "2022-01-01" (for other_part and
  period), "test": "none|sign_across|difference", "seed": 0}`
- **A hypothesis** (`common/hypothesis.md`): `{"id", "parent", "aspect", "statement", "if_true", "if_false",
  "test_kind", "rests_on", "source", "status"}` (status `out of frame` for one outside the layer's frame; a pipeline child
  adds `gap_points`, `gap_evidence`); a child written by `read_test` rests on its parent's result
  (`rests_on`: the result file and the cells it cites)
- **A reading:** a baseline or a cut added after the plan feeds the reading and the children, never the verdict
