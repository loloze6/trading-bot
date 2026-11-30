# B23_BUILD (2026-11-29): the regime built into the workflow, and its proofs (written before the proofs)

**The operator (2026-11-29):** the go for B23 (the designer's brief: the rule as one shared calculation, the agitation
component in the bot, step 3 building the regime, the renaming in one pass, the regime's measures after each
backtest). Budget: the model calls of one step 3 capture (fixed answer) and of `b23_proof_run` (one idea through
`run_idea`); no loop, no night run; the final coins are not used.

## Purpose
One question: **does the workflow now read, build and measure the regime of `common/regime.md` exactly, and does it
leave unchanged what it did for an idea that names no regime?**

Why: the regime picture (`runs/REGIME_PICTURE_RUN.md`, third round) chose the rule; the legacy profile's states lasted
3 to 4 days. A build is proven by rerunning fixed inputs and comparing files, not by reading the code.

## Method
Scripts in `runs/b23_build/`; each reads closes only, up to each bar (why this cannot leak: every state and age uses
closes up to its own bar's close).
1. `proof_rule.py`: `common/regime.py` against `topics/57_review/regime/round3.py`, day by day, BTC, ETH, ADA daily.
2. `proof_component.py`: the bot's `VolatilityMedianAgeComponent` and `MovingAverageAgeComponent`, handed the rows up
   to each bar as the engine does, against the shared ages; the component step's standard checks; the bot's suite.
3. `proof_engine.py`: one config per state (rising, falling, choppy, agitated, calm, falling calm) from one plan, run by
   step 4 on the real engine; per bar, the bars where the strategy may hold a position (the detector's slot is not the
   flat one) against the bars the shared calculation puts in that regime.
4. Records: `rename_records.py` (one script, counted before it rewrites), `proof_records.py` before and after (the
   regime map, the target box rule's table, the earlier ideas each box takes, the side pass's ideas, the idea fields
   step 3 reads), the word "profile" read as "regime".
5. No regime: step 3's code before and after the build on one idea with a fixed model answer
   (`step3_fixed_answer.py`), then step 4's code before and after on the plan it wrote, compared file by file.
6. `b23_proof_run`: one real idea that names a regime, through `run_idea` end to end (its own purpose below).
7. The portfolio: the combine step's update with the new boxes, without publishing a version, against v6.

## Expected outcomes
| # | Outcome | Shown by | What it would mean |
|---|---|---|---|
| P1 | The rule is exact | 0 day differs from round3 on the days the rule has its history | the shared calculation is the reference |
| P2 | The component is exact | 0 bar differs; checks and suite pass | the bot reads the agitation as the rule |
| P3 | The engine holds positions only inside the regime | 0 bar differs on each of the 6 configs | step 3's mechanism carries the new rule |
| P4 | Nothing changes for an idea with no regime | the files identical but the named differences (the catalogue version; the regime measures) | the build is additive |
| P5 | The records' rename is clean | the readers' outputs identical, word for word, after the rename | the old records read the same |
| F | Any of these fails | the count of differences | stop, fix the general rule, rerun |

## During the run
(filled with the reading)

## Reading
(filled after the proofs)
