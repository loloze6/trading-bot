# Step card: the need (the reasoning layer's step 3, folder `room/`)

**Replaced by today's chain (facts → why → need → direction → check; the operator, 2026-12-15, topic 72: "the layer's order: fact, why, need, how"); nothing in today's chain calls it but `facts/` imports its `observations`; its need is replaced by `../need/`; kept until the clean-up list (`../../runs/NIGHT_20261218_CLEAN_UP_RUN.md`, b1).**

(Sections of `../../HOW_WE_DESIGN_A_CARD.md`, adapted: no model call, so no prompt, model or variants. Rewritten
2026-12-14 after the operator's review of the step; the definitions it applies are `../../common/hypothesis.md`. The
folder keeps its first name, `room/`, until the clean-up list; the step is "the need".)

## 1. Business objective, one question
**What does this portfolio need, by market type: a strategy that earns while it is falling, or a strategy that earns
while staying out of its loss periods?** The answer is a research direction focused by a need: "I need a strategy
that ...". The layer enriches the portfolio with a new strategy; it never removes or re-weights the strategies it
holds (R4).

## 2. Input
- A portfolio file (default the live `trading-bot/portfolios/v8_24coins/portfolio.json`): its research version's
  books and weights, its coins.
- The books' records, read with the sizing's own code (`orchestration/combine/helper/sizing.py`,
  `common/portfolio_book.py`, `Book.common_records`) and each coin's market type at the previous close
  (`reasoning/comparison/helper/compare.py`, `coin_regime_prev`). No second copy of a rule.

## 3. Output
```
reasoning/room/C_run/place.json    the loss periods (dates, depths) and, per market type and per box: the portfolio's
                                   points in each loss period and the rest of the time, its presence in each, the two
                                   strengths and their values period by period, each held strategy's points there
reasoning/room/C_run/pairs.json    every research target (12 boxes x 4 positions): room, strength, the need sentence,
                                   the bar, every number read; targets without room kept
reasoning/room/C_run/H<nnn>.json   the same verdict for a hypothesis the chain asks about
```

## 4. What a need is (the logic, in the operator's words)
1. **The loss periods:** the portfolio's 5 worst falls, each one case, read on the series that sets the account's
   size (the sizing's frame: the books on the common records' coins, at the coin factors and the correlation factor;
   its worst fall is the sizing's own).
2. **Two strengths per market type**, medians across the 5 periods (the median of 5 is the continuous form of a 3-of-5
   vote: its sign is the majority, its size how strong the need is; one long period cannot decide alone):
   - **loss strength**: the median share of a loss period's loss that the market type carries;
   - **away strength**: the market type's median absence during a loss period against its usual presence
     (1 = absent, 0 = as usual, below 0 = more present than usual).
3. **The research targets:** a market type and a side (a box) and a way to help (a position). There is room when:
   | Position | Room when | Strength |
   |---|---|---|
   | hedge ("I need a strategy that earns while the portfolio is falling") | loss strength above 0 | the loss strength |
   | both ways (it earns also the rest of the time) | loss strength above 0 | the loss strength |
   | rise without cost ("... while staying out of the portfolio's loss periods") | away strength above 0 | the away strength |
   | rise with cost ("... more than it adds to the loss periods") | always: it carries the bar | none: the bar |
   A borderline market type gets a strength near 0: it weighs little in the ranking instead of being in or out.
4. **The need sentence**, one per target with room: "I need: a <side> strategy that earns in <market type> markets
   <while the portfolio is falling | while staying out of the portfolio's loss periods (dates) | ...>. Because: <its
   strength and the numbers behind it>."
Example (live v8, 2026-12-14): "I need: a short strategy that earns in rising calm markets while the portfolio is
falling. Because: in rising calm markets the portfolio carried a median ... % of a loss period's loss ..."

## 5. The fields of a target (`pairs.json`)
- **`room`**: the target is worth researching for this portfolio. For: the chain (only targets with room get a
  hypothesis). Used by: step 2, step 4. Without it: research on a need the portfolio does not have.
- **`strength`**: how strong the need is (0 to 1; none for "rise with cost"). For: the ranking (a borderline need
  weighs little). Used by: step 4. Without it: a need at the border counts as much as a clear one.
- **`need`**: the sentence. For: the research's brief (the direction's theme) and step 2's prompt. Used by: step 2,
  the chain. Without it: the research does not know what the portfolio needs from the strategy.
- **`bar`**: what the strategies already held in the box earn the rest of the time and lose in the loss periods. For:
  the "rise with cost" target (what a new strategy must beat). Used by: the need sentence. Without it: no bar.
- **numbers** (points and presence period by period, strengths, loss periods): every number read, rejected targets
  included. For: the rules challenged and replayed later (the operator, 2026-12-13). Used by: the operator,
  `replay.md`. Without it: a rejection nobody can check.

## 6. Storage and naming
`C_run/` per campaign; the place computed once per campaign and portfolio, rebuilt when its frame or strengths
change (`frame: sizing`, `strengths: medians`).

## 7. The AI
None: code only.

## 8. Quality criteria
The loss periods' worst fall equals the sizing's worst fall at the factors; the books' terms sum to the sizing's
daily series (checked in code at every run); every verdict reproducible from its numbers.

## 9. Fixed inputs
v8, v14, v21, v24 (`../../runs/reasoning_layer_v2_test/portfolios/`); the runs of `../../runs/NEED_STEP_RERUN_RUN.md`.

## 11. Who judges the output
The operator, on the kept numbers; the rules are the operator's to change, proven by a rerun.

## 12. Done when
Tests pass (`helper/test_room.py`); the rerun on the fixed inputs gives each strategy added between versions a reading
coherent with its need, read on the worst fall (`../../runs/NEED_STEP_RERUN_RUN.md`).

## 13. Known
- Whether a strategy found makes the portfolio stronger is the judge's measure, not this step's: the size also follows
  the coins' normal-day swing (principle P4), which this step does not read (103-02.g1.d1.b1, 2026-12-14).
- The "unknown" market type (coin-days without a regime) can carry losses, but no box names it: no target.

## 14. What this step does not do
It does not say whether the market behaviour exists or pays (the research's steps 5 and 6), nor rank the targets
(step 4).
