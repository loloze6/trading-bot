# Reasoning: from the portfolio's weakness to tested hypotheses (topic 72)

The layer on top of the research workflow (`../topics/72_the-research-reasons-like-a-step-back.md`). It diagnoses a
portfolio version, writes hypotheses with what they predict, tests the cheapest one that separates them, reads the
verdict, challenges it, and chooses the next question. It changes nothing that trades: changes it finds helpful go to
the operator. It runs **side by side** with the research loop until the operator's switches (topic 72).

The notions are defined once, in `../common/`: `hypothesis.md` (A), `comparison.md` (B), `change.md` (C),
`reasoning_cycle.md` (D), `information.md` (E), `replay.md` (F), `trading_principles.md`. The live portfolio's arithmetic is one module,
`../common/portfolio_book.py`.

## The functions and steps (one folder each, the layout of every step: `card.md`, `helper/`, `validation/`, `<campaign>_run/`)
| Folder | Notion | What it does | AI | Status |
|---|---|---|---|---|
| `comparison/` | B | runs one comparison specification on the records | no | built and proven 2026-12-10: reproduces the market regime check and the worst falls; 50 tests |
| `judge/` | C | judges one change (add, modify, remove) on the portfolio, over its band | no | built and proven 2026-12-10: reproduces every protection of 2026-12-09 exactly; verdicts over the band; 11 tests |
| `information/` | E | the catalogue of what a strategy can read, by kind, coin and history | no | built 2026-12-10: catalogue of 136 files, 48 coins; 3 tests |
| `diagnosis/` | D | the fixed diagnosis set of comparisons on a version, then the first hypotheses | one call | built 2026-12-10: 12 comparisons on the live portfolio (2 min 46 s); exercise 4 to 5 of 7 findings; 8 tests |
| `plan_test/` | D | a hypothesis's test: a comparison, a change, a replay or a brief (the cheapest that separates), and its expected outcomes | one call | built 2026-12-10: exercise 28 to 29 of 30; the replay kind 2026-12-10 (`validation/replay_wiring.md`) |
| `read_test/` | D | the verdict by the expected outcomes, and the hypotheses the result suggests | one call | built 2026-12-10: exercise 6 of 6 verdicts, 2 of 3 expected children; 15 tests |
| `challenge/` | D | the verdict against the checklist and the trading principles: kept or reopened | one call | built 2026-12-10: exercise 6 of 6 decisions; 16 tests |
| `cycle/` | D | the campaign: chooses the next hypothesis, calls the steps (comparison, judge, replay), keeps the register and the report | no | built 2026-12-10: proof on stubs (order, choice rule, budget, resume); runs replays 2026-12-10 (a stub part with the real frame) |
| `replay/` | F | runs one rule of the workflow again with one setting changed (step 5, admission, sizing, regime), side by side, and judges the portfolio it gives | no | frame built 2026-12-10; the four parts in build |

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
reasoning/plan_test/C_run/H001.json                   {"hypothesis", "kind": comparison|change|replay|pipeline|untestable,
                                                       "spec" | "change" | "replay" (+ "rule": the rule in words) | "brief" | "request",
                                                       "expected": [{"id", "rule", "verdict"}], "why", "cost"}
reasoning/comparison/C_run/H001.json                  the comparison's result (common/comparison.md)
reasoning/judge/C_run/H001.json                       the judge's result (common/change.md): "verdict": "helps" | "does not help", "decided_by"
reasoning/replay/C_run/H001.json                      the replay's result (common/replay.md): "decisions", "check", "judge",
                                                       "verdict": "helps" | "does not help" | "no change" | "chosen on the judge part"
reasoning/read_test/C_run/H001.json                   {"hypothesis", "verdict": supported|rejected|open,
                                                       "outcome_met", "reading", "new_hypotheses": [...], "cost"}
reasoning/read_test/C_run/hypotheses/H00k.json        the children it wrote
reasoning/challenge/C_run/H001.json                   {"hypothesis", "decision": keep|reopen, "checklist": {...},
                                                       "principles": [...], "redo", "cost"}
reasoning/cycle/C_run/hypotheses.json                 the register, rebuilt from the files above
reasoning/cycle/C_run/journal.jsonl, report.md, INDEX.md
```
**A test id:** a hypothesis's first test is its id (`H001`); a hypothesis tested again (reopened by its challenge) is
`H001.2`, `H001.3`: every step accepts `--hypothesis H001.2` and writes `H001.2.json`; the plan of a retest is the
challenge's redo, copied by the cycle to `reasoning/cycle/C_run/plans/H001.2.json`; when the challenge kept an open
verdict (no redo), `plan_test` writes the new test, given the earlier tests' plans and readings so that it never repeats one. An `untestable` plan carries the
information request (`common/information.md`) under `request`.

A `pipeline` plan is a brief for `run_brief` (steps 1 to 7); the cycle does not run it before the operator's switch 3:
it lists it in the report. A `replay` plan is run by the cycle like a comparison or a change (`replay.py`, its spec in
`cycle/C_run/inputs/`); a part not built yet (the frame stops with "not built yet") is listed in the report and runs
once the part is built. A replay that helps changes nothing: adopting the rule is the operator's. A plan of kind `rule`
(written in words before 2026-12-10) is never run: the hypothesis's next test is planned again, as a replay.

## The JSON shapes (exact keys)
- **A comparison specification** (`common/comparison.md`):
  `{"subject": "portfolio|strategies|trades", "portfolio": path or null, "measure": "...", "split": [...],
  "filter": {"coins": "all|old", "sides": "all|long|short"}, "baseline": "none|holding|random_entry|other_part",
  "parts": {"choose": [start, end], "judge": [start, end]} or "all", "period_split": "2022-01-01" (for other_part and
  period), "test": "none|sign_across|difference", "seed": 0}`
- **A change** (`common/change.md`): `{"kind": "add|modify|remove", "portfolio": path or null, "strategies":
  [keys or short names] or "all", "modifier": {"name": "...", "setting": value} or null, "candidate": key or null}`
- **A replay spec** (`common/replay.md`): `{"part": "step5|admission|sizing|regime", "portfolio": path or null,
  "setting": {name: value}, "band_on": a name of setting or null, "setting_kind": "length|share|threshold|none",
  "chosen_on": [start, end]}`; `chosen_on` ends before the last day (checked by plan_test with the frame's rules)
- **A hypothesis** (`common/hypothesis.md`): `{"id", "parent", "aspect", "statement", "if_true", "if_false",
  "test_kind", "rests_on", "source", "status"}`; a child written by `read_test` rests on its parent's result
  (`rests_on`: the result file and the cells it cites)
- **A reading:** a baseline or a cut added after the plan feeds the reading and the children, never the verdict
