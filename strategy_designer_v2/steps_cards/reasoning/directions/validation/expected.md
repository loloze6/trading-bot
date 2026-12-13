# The four steps together (one campaign): expected outcomes (written before the run, 2026-12-13 UTC)

**Purpose.** One campaign, `v2first_20261213`, through `helper/directions.py` on the live portfolio (v8): step 1's
facts, step 2, step 3, the step back while hypotheses are rejected (at most 3 calls of step 2), step 4. Budget 3 USD
of model calls.

**Expected outcomes.**
1. The campaign stops by one of its named reasons (no rejected left, the turn count, the budget), recorded in
   `journal.jsonl` and `report.md`; model calls at most 3 USD.
2. **Ranked research directions**, each a file with theme, target box, position, information, bar, rank, the draw's
   numbers, seed and the `run_brief` command; `report.md` lists them first.
3. The register (`hypotheses.json`) gives every hypothesis's state: research direction, rejected (no room), needs
   information.
4. A step back, if any, writes hypotheses from another position or address, each naming its rejected parent.
5. Not expected: any direction outside the frame (R4) or two directions with the same (box, position).

The reading (`reading.md`) gives the top directions and the counts.
