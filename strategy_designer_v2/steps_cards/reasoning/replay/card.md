# Replay: one rule of the workflow run again, side by side (notion F)

(A code-only function of the reasoning layer, `../README.md`; definition `../../common/replay.md`. Its card keeps the
step card's spine and replaces what only a model step needs (prompt, model variants) with its rules. **Status (2026-12-18): the
frame (`helper/replay.py`, 7 tests) and the four parts (`helper/parts/`, 36 tests) built, each part with its proof and
findings (`validation/<part>.md`); on 2026-12-21 the 43 tests pass (2 of `test_part_sizing.py` failed on 2026-12-18;
since 2026-12-20 its fixtures read the records the live file was made on, `common/live_file_records.py`).**)

## 1. Business objective, one question
**Would the portfolio be better if one rule of the workflow decided differently, measured on the decisions it already
made, before anyone changes the rule?**

## 2. Input
A spec (`../../common/replay.md`, "The spec"); the part's own inputs (each part's section below); the live portfolio
file by default (`trading-bot/portfolios/v8_24coins/portfolio.json`).

## 3. Output
One result file (`--out RESULT.json`), the shape of `replay.md`, "The result".
```
VENV_PYTHON strategy_designer_v2/steps_cards/reasoning/replay/helper/replay.py SPEC.json --out RESULT.json
```

## 4. What a replay is
**One part of the workflow run again, its code unchanged except one setting, on the inputs the live version was built
from, side by side with today's run; the portfolio it gives judged by the change judge's rule (`../judge/`).** Checking is not adopting.

## 5. The layout (one module per part; the frame never changes for a part)
```
helper/replay.py          the frame: the band, the part, the change judge's rows, the verdict
helper/parts/step5.py     step 5's verdicts on chosen windows (the saved measure, no model call)
helper/parts/admission.py the portfolio's rules 1 to 5 with one rule's setting changed or a bar added
helper/parts/sizing.py    the coin and correlation factors measured on another window (and their evaluation)
helper/parts/regime.py    the regime label with another history, then the admission it feeds
helper/test_replay.py     the frame's tests; helper/test_part_<part>.py, each part's (named apart from common/'s and combine's tests)
validation/<part>.md      each part's proof: its expected outcomes (written first), what was found
```
A part's function: `replay(spec, settings)`, the return shape in `helper/replay.py`'s docstring.

## 6. The rules (one rule each)
1. **The part's own code runs, called as it is**, never a rewritten copy: a part imports the step's function and
   passes it the changed setting. If the step's function cannot take the setting, the part says so and stops (a change
   to the step is the operator's).
2. **Today reproduced:** each part runs first at today's setting, and its decisions must equal today's (`check`).
3. **The inputs:** what the live version was built from, when on disk; else the held strategies, said.
4. **The verdict:** `no change` when every decision is the same; else the change judge's rule on each setting's portfolio,
   judged from the day after `chosen_on` (`judge_from`); `chosen on the judge part` when `chosen_on` reaches the last day.

## 7. The AI
None.

## 8. Quality criteria
Today reproduced exactly; the same spec gives the same file; every decision traces to a record and a line.

## 9. Fixed inputs
The live portfolio of 2026-12-10 (v8, 24 coins, 15 strategies) and the records it was built from.

## 10. Variants compared
None: one rule.

## 11. Who judges the output
The operator, on `validation/<part>.md`.

## 12. Done when
Each part: today reproduced; its proof's expected outcomes met or the difference explained; its tests pass; the
campaigns' hypotheses it serves replayed (`validation/<part>.md`; none today: no step of today's chain plans a replay).

## 13. Open (for the operator)
The parts' proofs list their own open points: `validation/admission.md` ("Open"), `validation/sizing.md` (rolling
factors, H010), `validation/step5.md` ("For the designer and the operator"), `validation/step5_bars.md` ("Not done,
open").

## 14. What this function does not do
It does not change a rule, a record, a portfolio or shared code, run a backtest, or call a model.
