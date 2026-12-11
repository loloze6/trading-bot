# Night of 2026-12-10: does the reasoning layer give the research a direction that finds strategies?

(Written before any launch, the designer, 2026-12-11 ~00:40 Paris. The operator: "work in autonomy ... launching,
improving and testing the reasoning layer"; budget 200 USD of tokens, spent in full; "dispatch as much as you need".)

## The operator's frame for the night
- **R1** the layer's question: "how can we build a stronger portfolio?"; its outcome: proposals.
- **R2** it exists because the research's direction mechanism (step 7, `select_next`) is not deep enough.
- **R3** three levels: research loop, portfolio creation, direction (the layer).
- **R4** (2026-12-10, late): **the layer gives direction to the research workflow; it does not challenge the workflow's
  rules or the portfolio creation logic.** Its one output: research directions (briefs).
- Principles kept: stable traits of a strategy are some of the principles; no dead end, step back; a conclusion is
  checked twice before it is stated as a fact.
- **Standing rules** (the operator: "Yes. You can freely test"): (a) a check needing records not on disk re-runs the
  same backtest unchanged, proven by today's results reproduced; (b) a workflow rule may be computed with one setting
  changed, as a check only.
- **Success of a direction** (the operator: "yes"): at least one new strategy confirmed real (step 5) and paying
  (step 6) that the judge says makes the live portfolio stronger (`add`, return at the accepted fall higher on all
  years and from 2022, corrected frame).

## The plan
| Phase | What | Budget |
|---|---|---|
| C1 (now) | the direction the layer already wrote twice (first campaign H013, second H014: short the weakest coins while the market falls), run through `run_brief --data-use 2` | 35 USD research |
| A | the layer rebuilt to R1-R4 (one session): research directions only | ~15 USD |
| B | a third campaign on the rebuilt layer, 30 turns | ~25 USD |
| C2 | its top 3 directions, each through `run_brief --data-use 2`, side by side | 3 × 32 USD research |
| D | each real and paying strategy judged (`add`) on the live portfolio | code, no model |
Session costs come on top of the research budgets; all within 200 USD.

**Baseline** (no new spend): the night of 2026-12-08, three themed runs without the layer, 75 USD: 48 ideas tested,
3 real, 1 real and paying (`114-01.b1.e1`), 0 admitted (`runs/NIGHT_20261208_RUN.md`).

## Expected outcomes (written before)
1. **Success:** at least one direction gives a strategy real, paying, and that the judge says strengthens the portfolio.
2. **Real and paying, not strengthening:** the directions find effects the portfolio already has (as 2026-12-08).
3. **Nothing real and paying:** the directions, as written, do not lead the idea generation to such effects; read
   which aspect (the direction, the ideas, the test) for the morning.
Also read: real-and-paying per USD against the baseline (1 per 75 USD).

## Phase A (done 01:10 Paris)
The layer rebuilt to R1-R4 (session night20261210_layer_r4, merged at 13887d7554f): one output, research directions
(`common/direction.md`, "A research direction"), ranked by the size of the gap they target (`reasoning_cycle.md`);
test kinds comparison and pipeline; hypotheses only whose remedy is a direction (out-of-frame recorded, never tested);
the diagnosis set standard (all years, no date split). 3-turn check: 13 hypotheses, all in the frame, 0 rule or sizing
proposals; no direction yet (none supported in 3 turns). 194 tests pass.

## Phase B: the third campaign (expected outcomes written before launch, 01:12 Paris)
`cycle.py --campaign third_20261211 --turns 40 --budget 30`.
1. At least 3 research directions, each resting on measured evidence (a gap in points), ranked: phase C2 takes the top 3.
2. Fewer than 3: the campaign is continued (more turns) until 02:30 UTC, then C2 takes what exists, with the research
   budget shared among them.
3. None: step back on why (the layer's reading too strict, or no gap the evidence supports) before spending C2.
Also read: whether it finds on its own the portfolio's measured weak spots (falls, exposure moving with the market).

## Results
(the morning report)
