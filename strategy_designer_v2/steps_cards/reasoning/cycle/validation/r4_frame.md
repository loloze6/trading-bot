# Validation: the layer rebuilt to the operator's frame R1-R4 (2026-12-10)

(Written before the run, branch `night20261210_layer_r4`. The frame: `../../../topics/72_the-research-reasons-like-a-step-back.md`,
"The operator's review", R1 to R4; `../../../runs/NIGHT_20261210_REASONING_DIRECTION_RUN.md`.)

## Purpose
Show that the rebuilt layer asks "how can we build a stronger portfolio?", writes hypotheses about where new
strategies could strengthen the portfolio, plans only comparisons or pipelines, and writes a research direction
(theme + box, ready for `run_brief`) when a hypothesis is supported. A short check: the designer runs the full
campaign next.

## The run
`python3 reasoning/cycle/helper/cycle.py --campaign r4check_20261211 --python /home/user/venv/bin/python --turns 3`
on the live portfolio (about 2 USD).

## Expected outcomes (fixed now)
| # | Outcome | How it is read |
|---|---|---|
| O1 | the diagnosis writes 8 to 15 hypotheses; at least 80 % are in the frame (aspect market, regime, information, ideas or portfolio; test kind comparison or pipeline); none proposes changing a rule, the judge, the sizing or removing a held strategy | `diagnosis/r4check_20261211_run/hypotheses/`, `call.json` |
| O2 | no statement is tied to a date or a decline as its question ("since 2022", "weaker since") | the statements read one by one |
| O3 | every plan of the 3 turns is `comparison` or `pipeline` (or `untestable`); none `change` or `replay` | `plan_test/r4check_20261211_run/` |
| O4 | if a hypothesis is supported and kept, read_test writes a `pipeline` child with a gap size; if a pipeline child is planned in the 3 turns, a direction file and its theme are written and listed, ranked, at the end of the report | `read_test/.../hypotheses/`, `cycle/.../directions/`, `report.md` |
| O5 | the report ends with "The research directions, ranked" (even if empty: "None yet", with why) | `report.md` |
Failure modes to name if seen: a hypothesis about the workflow's rules written in the frame's aspects; a plan refused
three times; a direction without measured evidence.

## Tests
`VENV -m pytest -q strategy_designer_v2/steps_cards/reasoning strategy_designer_v2/steps_cards/common/test_pinned.py`:
all pass (206 before the change).

## Results
(after the run)
