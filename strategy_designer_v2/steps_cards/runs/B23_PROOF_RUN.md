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
(2026-11-30, about 01:45 Paris; `orchestration/run_idea/b23_proof_run/table.md`, the plan, the record's `run.md`)

**Outcome: R1 (the chain ran; the regime held).** 1.47 USD, 11.1 minutes.
- Step 3: a plan; its `Regime: falling agitated` line; the config's detector holds `MovingAverageAgeComponent` and
  `VolatilityMedianAgeComponent` with two vetoes to the flat slot (trend above -20, agitation under +20).
- Data use: 12 research coins drawn with the new detector's warm-up (950 days; 790 before B23).
- Step 4: 21,552 coin-days, 390 in a position: 379 in falling agitated; the 11 others (choppy agitated 10, unknown 1)
  are all within the idea's 3-day hold after the regime ended (`min_holding_bars` 3). The regime section and
  `regime_measures.json` were written.
- Steps 5 to 7: no effect (-0.77); not profitable enough; lines 7.c (2 ideas) and 7.g (none; it read the regime map).
Not a finding on the idea (one idea).

**Step back.** Nothing to change: the chain carries the regime from the idea's line to the record.
