# B23_PROOF (2026-11-30): one idea that names a regime, through run_idea end to end (written before the run)

**The designer (B23, operator's go 2026-11-29):** "One real idea that names a regime, through `run_idea` end to end in
a run named `b23_proof_run` (purpose written first); report its cost." Budget: one idea's calls (steps 3, 5, 7), about
1 to 3 USD; no loop, no night run; the final coins are not drawn.

## Purpose
One question: **does a real idea that names a regime run through every step with the regime built (step 3), held by
the engine (step 4), measured (step 4's regime section), and read by steps 5 to 7, without a failure?**

Why: the build's proofs (`B23_BUILD_RUN.md`) test each piece; this tests the chain on one real idea.

## Method
- The idea: `02_ideation/night10_fallagishort_run/ideas/036-02.g1_falling-agitated-rally-fades.md` (`regime: falling
  agitated`, short; untested: no plan in any run).
- The run in the new data use (`common/data_use.md`): `orchestration/loop/b23_proof_run/data_use.json` written by
  `common/coins.py` `new_data_use` (as `run_brief --data-use 2` does), with the new detector's warm-up.
- `orchestration/run_idea/helper/run_idea.py IDEA --run b23_proof_run --python VENV`.
- Read: the plan's `Regime:` line and config (two components, three vetoes); the record's days in a position outside
  the regime (from `run.md`'s regime section); the step 5 to 7 answers; the cost from the run's journal.

## Expected outcomes
| # | Outcome | Shown by | What it would mean |
|---|---|---|---|
| R1 | The chain runs, the regime held | every step answers; 0 coin-day in a position outside falling agitated beyond the idea's horizon | the build works end to end |
| R2 | The chain runs, positions outside the regime | coin-days in a position outside it beyond the horizon | the mechanism leaks: fix the general rule |
| R3 | A step fails | its error | fix it where it is, rerun |
Whatever the verdict on the idea, it is not a finding of this run (one idea, a proof of the chain).

## Reading
(filled after the run)
