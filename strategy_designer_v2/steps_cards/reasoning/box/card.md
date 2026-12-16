# Step card: the box (folder `box/`)

**Replaced 2026-12-16 by `../direction/` (the operator: the how and the theme merged; the box absorbed by the why's "on which coins" level); kept until the clean-up list.**

Status: **designed by the designer 2026-12-16 night, provisional: for the operator's review** (the operator, 2026-12-15:
"propose a design for remaining steps that we will review together tomorrow"); built and run the same night
(`../../runs/REASONING_E2E_NIGHT_RUN.md`). The step before is the how; the step after is the theme (`../theme/card.md`).

## 1. Objective
**Where should the research search?** A run searches one box (a regime and a side, `common/target_box.md`). The box is
**where the cause sits: the market regime in which the portfolio's side loses most in the market's costly moves, with
each side the how leaves open.**

## 2. Input
The why's frame (`why/helper/decisions.py`), each coin-day's regime at the previous close (the regime contract's daily
calculation, `orchestration/combine/helper/boxes.daily_regimes`, the same as the portfolio's boxes),
`need/<campaign>_run/need.json` (the costly and opposite bands, the side held), `how/<campaign>_run/how.json` (what it
leaves open).

## 3. Output
`box/<campaign>_run/box.json` and `box.md`: every regime (and "unknown") with the side's points in the costly and the
opposite moves, the exposure before each, the gap; the chosen regime and its boxes; the checks.

## 4. Rules (provisional)
1. **One quantity, split that adds up:** level 1's loss from the side held in the costly moves, split by the coin-day's
   regime; the regimes add up to the why's total (v8: -334.2). Every regime listed (nothing filtered).
2. **The regime:** the one with the largest loss; "unknown" (no regime that day: not ready or not settled,
   `common/regime.md`) is listed, never chosen: no run can aim at it.
3. **The side:** both sides when the how leaves the side open (both shapes widen the gap); one when the chain names it.
   Choosing between them is the ranking's job (postponed).
4. **Checked as the why:** in the falls that set the size and on each half: the chosen regime's rank there is shown.
5. **Why the loss, not the gap or the exposure:** the loss is the cause in its own unit, and where a find most reduces
   the falls that set the size; the exposure and the gap are shown beside.

## 5. Logic (`helper/box.py`)
`with_regimes`, `split`, `choose`, `build`, `markdown`, `run` (`--frame` reuses a frame already read).

## 6. First run (2026-12-16)
v8: rising calm (-93.6 points), then rising agitated (-82.7), unknown (-82.4), choppy calm (-42.5); rising calm is first
in the falls that set the size (-34.5) and in each half. Boxes: rising calm, long and rising calm, short.
