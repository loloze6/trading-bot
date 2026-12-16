# Step card: the theme (folder `theme/`)

**Replaced 2026-12-16 by `../direction/` (the operator: the how and the theme merged; the box absorbed by the why's "on which coins" level); kept until the clean-up list.**

Status: **designed by the designer 2026-12-16 night, provisional: for the operator's review**; built and run the same
night (`../../runs/REASONING_E2E_NIGHT_RUN.md`). The step before is the box; after it, the research workflow
(`run_brief`), then the check (`../../runs/REASONING_E2E_NIGHT_RUN.md`, "The check").

## 1. Objective
**What words does the research run get?** One theme per box: the run's question in plain words, written by code from
the how's lines and the box (no model call). The run's step 1 writes the brief from it, as for any theme.

## 2. Input
`how/`, `box/`, `need/` `<campaign>_run/*.json`.

## 3. Output
`theme/<campaign>_run/<box>.theme.txt` (one per box) and `commands.md` (each theme with its `run_brief` command).

## 4. Rules (provisional)
1. The situation: the box's regime and side, and the cause there in numbers (the side's loss in the market's falls,
   the exposure before falls and before rises).
2. What the strategy must do: the how's lines, the box's side applied to the first (a long that steps aside, a short
   that leans in).
3. What it must not read: the held signals' components (by class), the how's rule 5.
4. What stays open: the signal and its information. No indicator, rule or threshold (the how's rule 3).
5. How it is proven wrong (`common/theme.md`: a theory says what would refute it).

## 5. Logic (`helper/theme.py`)
`text(box, how, need, row)`, `run`.
