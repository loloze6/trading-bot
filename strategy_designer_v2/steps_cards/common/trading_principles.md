# Trading principles: what every conclusion is checked against

**2026-12-18: the step that read it (the challenge, `reasoning/challenge/`) was removed (`../runs/NIGHT_20261218_CLEAN_UP_RUN.md`, b1); no step reads it today. Kept: the operator's principles (in force 2026-12-10); whether a step of today's chain should read them is the operator's.**

(Shared definition. **Status: in force 2026-12-10 (the operator: "Go for both"; proposed 2026-12-09, topic 72).** Read by the challenge step
(`reasoning/challenge/`), pasted in its prompt. A principle is added only by the operator, or by a measured finding the
operator accepts; each names its source.)

## Business objective, one question
**Which truths of trading practice must a conclusion not contradict, so that a reasoning error is caught before it is
acted on?**

## The principles
| # | Principle | Source |
|---|---|---|
| P1 | **A market's move is never too small for the fees.** If an idea does not pay where the market moves, its capture (entry, exit, holding) is at fault before the market | the operator, 2026-12-09 |
| P2 | **A fix is a component that changes a forecast, never a hard-coded rule** in the engine | the operator, 2026-12-09 |
| P3 | **Predict when you can; protect when you cannot.** When a loss cannot be foreseen, a protection is judged by what it does to the portfolio's return at the accepted fall, not by whether it foresees the losses | the operator, 2026-12-09 and 2026-12-10 |
| P4 | **The sizing brings the portfolio back to one reference swing:** a change that only calms the portfolio is scaled back up; it helps only if it cuts the fall per unit of swing | measured, `runs/PROTECT_STRETCH_RUN.md`, 2026-12-09 |
| P5 | **A result at one setting is not a result;** a band of settings is | measured, `runs/OWN_RESULTS_WINDOW_CURVE_RUN.md`, 2026-12-09 |
| P6 | **One episode is one case,** however many days it holds | `measures.md`; the worst falls, 2026-12-09 |
| P7 | **Compare with what would have happened otherwise:** holding, a random entry, without the change | `runs/MOVE_KEPT_RUN.md`, 2026-12-09 |
| P8 | **A regime's name says where the coin has been, not necessarily where it goes** | `regime.md`, the operator 2026-12-04 and 2026-12-10 |
| P9 | **An assumption is tested before it is acted on** | the operator, 2026-12-09 |
| P10 | **A dead end means step back, never a conclusion:** list the aspects tested and not tested | CLAUDE.md, the operator 2026-11-29 |
