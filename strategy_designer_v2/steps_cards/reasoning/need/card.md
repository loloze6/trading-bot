# Step card: the need (folder `need/`)

Status: designed with the operator, approved 2026-12-15 ("Ok approved"; topic 72's decisions); built 2026-12-16
(`../../runs/REASONING_E2E_NIGHT_RUN.md`). It replaces the need of `../room/` (kept until the clean-up list). The step
before is the why (`../why/card.md`); the step after is the how (`../how/card.md`).

## 1. Objective
**What does the portfolio lack so that the cause the why found weighs less?** Its target is one number, the opposite
of the why's last finding about the whole portfolio; that number is split by the parts the why stopped on, on the same
days. It says nothing of how to get there.

## 2. Input
`why/<campaign>_run/chain.json` (the chain and its measures). Nothing else: the need is read from the why, in its own
quantity, so that a find is later checked by the same chain.

## 3. Output
`need/<campaign>_run/need.json` and `need.md`: the sentence, the target (the gap today, its t), the split by kind of
part, the checks (each half, the falls that set the size).

## 4. Definitions
- **The gap:** the portfolio's exposure per day before the opposite moves minus before the costly moves (the why's
  bands: on v8 the market fell hard or fell, against rose or rose hard). Wider is what the need asks for. Its t is the
  why's "tells apart" test (Welch over days, `common/verdicts.md`).
- **Why the gap, not the share kept:** a strategy short by the same amount every day lowers the share kept (v8: 75 %
  to 64 %) while seeing nothing coming; the gap stays the same. **Why a difference between days, not a lower level:**
  the size is set by the worst fall; a cut on every day is undone by sizing up.

## 5. Rules
1. The target is stated at the deepest level of the why that is still about the whole portfolio (level 2 on every
   chain so far); the level the why stopped on (level 3: signals, holding periods, trade gate) gives the split, whose
   parts add up to the target. Nothing filtered.
2. Same days, same frame as the why (explore half, the sizing's coin-days, no final coin).
3. Checked as the why: on each half and in the falls that set the size; the checks are shown, not used to choose.
4. A chain that stopped before the exposure split (e.g. costs, a hypothesis stop) gives no need, with its reason.

## 6. Logic (`helper/need.py`)
`gap(e)`, `split(ek)` (the whole and each part: gap, share of the gap, share of the exposure, t), `build(chain)`,
`markdown`, `run`. Tests: `../how/helper/test_need_how_box_theme.py`.

## 7. First run (2026-12-16)
v8: gap 0.040 (t -4.2); signals make 68 % of it, holding periods 33 % though they hold 49 % of the exposure before
falls. Each half: +0.051, +0.030. **In the falls that set the size the gap is negative: -0.086 (t +2.4)**: inside its
worst falls the portfolio held more exposure before the market's falls than before its rises.
