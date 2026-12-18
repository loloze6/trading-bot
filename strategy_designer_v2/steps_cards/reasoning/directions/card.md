# Function card: directions (the reasoning layer's chain; built 2026-12-13 on the decided design)

**Replaced by today's chain (facts → why → need → direction → check; the operator, 2026-12-15, topic 72: "the layer's order: fact, why, need, how"); nothing in today's chain calls it; kept until the clean-up list (`../../runs/NIGHT_20261218_CLEAN_UP_RUN.md`, b1).**

(Sections of `../../HOW_WE_DESIGN_A_CARD.md`, adapted: it calls the steps, it has no model call of its own. **Why this
name:** the folder is named after what it writes, the layer's one output, research directions (`common/direction.md`);
the old chain, `cycle/`, chose one hypothesis per turn and tested it by comparison and challenge, a different design
kept until the operator's clean-up list.)


**Since 2026-12-14 (A1): the chain runs 1, then 3 on every pair, then 2 for the pairs with room (again for pairs left
unwritten, bounded by turns and budget), then 3's verdicts, then 4. No step back.**

## 1. Business objective, one question
**What's next: the next briefs and their boxes, ranked, so that the research runs find a stronger portfolio?**
(`reasoning_cycle.md`, R2.)

## 2. Input
A campaign name C, the live portfolio (default v8), a budget in USD of model calls, a turn count (default 3), a seed
(optional; drawn from the clock and recorded otherwise), a model (optional).

## 3. Output
```
reasoning/directions/C_run/<H>.json, <H>.theme.txt   one research direction per supported hypothesis (direction.md):
                                                     hypothesis, parent, statement, theme, target_box, position,
                                                     information, bar, rank, the draw (expected, chance, gain), seed,
                                                     evidence (the files), command (run_brief)
reasoning/directions/C_run/hypotheses.json           the register: every hypothesis and its state
reasoning/directions/C_run/journal.jsonl             one line per step: when (UTC), what, USD, seconds
reasoning/directions/C_run/report.md                 the ranked directions first, then every hypothesis, then the draw
```
Each step writes its own files in its own folder (`diagnosis/`, `hypotheses/`, `room/`, `rank/`, `C_run/`).

## 4. What it does (the four steps, `reasoning/README.md`)
1. **Diagnosis** (code): the facts, by `diagnosis/helper/facts.py` (the same functions as `diagnose.py`); reused when
   the campaign has them.
2. **Hypotheses** (AI, one call).
3. **Room** (code). Rejected ones go back to step 2 (`--step-back`), which writes others; then step 3 again. Stops when
   no rejected hypothesis is left to answer, at the turn count (calls of step 2, the first included), or when the USD
   spent plus the dearest call so far would pass the budget (a call is not started).
4. **Rank** (code): what each past find adds is computed once per live portfolio (`rank.py gains`), then the draw.
**The theme** given to run_brief: the hypothesis's market behaviour, the information it reads, then the target's need
sentence (step 3, `../room/card.md`: "I need: ... Because: ...").
**The command:** `python3 .../run_brief.py --run C_<h>_run --python VENV_PYTHON --theme "$(cat <H>.theme.txt)"
--data-use 2 --target-box "<box>"`, as the old cycle wrote it.

## 7. The AI
None of its own (step 2's).

## 11. Who judges the output
The operator, who launches the directions; the research's verdicts feed the next ranking.

## 12. Done when
Tests pass (`helper/test_directions.py`) and one campaign meets `validation/expected.md` (`validation/reading.md`).

## 14. What this function does not do
It runs no research, changes nothing that trades, and does not launch run_brief.
