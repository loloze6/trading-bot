# Run: the why step, measured, improved in rounds, coded, tested on several versions (night of 2026-12-14)

Asked by the operator, 2026-12-14 (~23:45 UTC): "test the rules we defined together; identify potential improvements
(standardised, not patching, logical, business oriented); test them on the same data; another round if needed; the why
card's rules can be changed slightly and tested as long as they respect our way of thinking; then write the step's code
and test it; other portfolio versions, comparing the outcome with the difference between the versions; launch re-runs
if needed." And: "when you review the output (steps 3 and 5) always remember the objective of the steps; do not focus
so much that you forget the vision. Note the plan now and refer to it during the night."

## The vision (read before every review)
- **The layer's objective:** what's next, i.e. the next brief and its box, so research runs find a **stronger portfolio**
  (more yearly return at the accepted fall; the size is set by the worst fall, so the falls matter). It gives direction
  only; it never changes the workflow's rules or the portfolio's creation logic (operator's R1-R4).
- **The why's objective:** why the portfolio loses money, as a chain of measured "why / because", down to the first
  "because" that names an element of the strategies' design (their config: what they read, when they act, how they
  leave, side, horizon). That element is what the next step (the need, then the how) can ask a new strategy to have
  differently. The why never proposes the solution (no how, no signal search).
- **The review question, at steps 3 and 5:** does this chain say, plainly and with counts, *what in the held
  strategies' design makes the portfolio lose*, in a way a brief could act on, and would it say the right thing on
  another portfolio? Numbers serve that question; a finer number that does not change the chain is not an improvement.

## The way of thinking (the operator's guideline; every change must keep it)
Business first; one standard rule for every case, no patch for v8; simplest version first; measured, counts not
impressions; a level not measured is a hypothesis; never choose cases by their result; a permission is not a cause;
no step on the how; records stay small; visibility, not gates.

## The plan (in order)
1. **Finish the re-run** (`WHY_RECORDS_RUN.md`): fetch every part, check each proof, write the results; archive the
   sessions; the data branches stay until the operator says to delete them. Extra re-runs for v14, v21, v24's books
   (103-02, 047-01, 122-02, 028-04) dispatched 2026-12-14 23:47.
2. **Measure the agreed rules on v8** (explore half, sizing frame, final coins never read; 001-01 read from its new
   record, its mismatch reported as a finding): the position split into its parts (each component's contribution, the
   sizing, the holding period, the trade gate), every decision compared across all outcomes, per strategy and in
   total; the chain written in the why/because form with its stop.
3. **Rounds of improvement**: each candidate is a standard rule (not a v8 case), written with its reason, tested on the
   same data, kept only if it changes the chain for the better against the vision above; another round while a round
   changes something material. The why card is updated with what is kept (marked as tested, for the operator's review).
4. **The step's code** (`reasoning/why/helper/`), code only, no model call, like the facts step; its tests.
5. **Other versions** (v14, v21, v24, as the need step's rerun): the chain of each, compared with the difference
   between the versions (the strategies added): does the why move as the composition moved? Same review question.
6. **Morning report by about 09:00 Paris**: plain, short, counts; what was kept, what was dropped and why; what is
   untested; the decisions left to the operator.

Not done without the operator: a merge into master; any change to v8, its records or the facts; deleting the data
branches; the how.

## Expected outcomes (written before the work)
1. The chain on v8 reaches a config element at level 3 (the components' signal before falls, the holding period),
   with counts per strategy.
2. A round changes the chain: e.g. the losses read in the falls that set the size tell a different story than all
   losing days; or the hourly strategies' within-day trading matters more than the daily grain shows.
3. Across versions the chain is stable where the composition is stable, and moves where an added strategy changes the
   exposure before falls; if it moves without a reason in the composition, the rules are not standard enough.

## Results

### Round 0: the agreed rules as first coded (v8, 12 of 15 strategies while the last records were made)
Level 1 by the market's move, levels 2 and 3 by the coin's own move, each compared with all days.
- Level 1: the portfolio loses only when the market falls (fell hard: -131 points on 263 days; fell: -66 on 405); the
  side held carries it (-141, -76); the coins chosen add (+14, +13); costs small.
- Level 2: each strategy holds about as much before its coin's big moves as on an average day (ratios 0.84 to 1.26,
  no |t| >= 2).
- But the portfolio's net exposure is clearly lower on the market's hard-fall days (0.071) than on its hard-rise days
  (0.114): the two levels did not read the same cases, and "an average day" includes the falls themselves.

### Round 1: four rules, each standard, each kept
| Rule | Why (the vision) | What it changed on v8 |
|---|---|---|
| A level reads the same cases as the level it explains (level 1's loss comes from the side held when the market falls, so levels 2 and 3 group by the market's move) | each "because" explains the previous one, not another question | level 2: the long strategies hold less before market falls (ratios 0.42 to 0.98), but keep most of it |
| Compare before the costly moves with before the opposite moves, not with all days | "tell the outcomes apart" (card, rule 4); all days contains the falls | ratios move down (e.g. 001-01: 1.00 -> 0.87) |
| "Tells apart" = Welch's t, abs(t) >= 2 | one definition, the workflow's own (`common/verdicts.md`, `measures.md`) | 001-01 tells them apart (t -2.3) but keeps 0.87; 092-01 does not (t -0.3) |
| Level 1 read in the falls that set the size too | the size is set by the worst falls (the vision) | same mechanism: 50 of 51 points lost there are on market-fall days, 55 from the side held; exposure on those days is higher (0.134) than on average |
| Level 3 as an exact split of the loss by part (each component, holding period, trade gate, costs: they add up) | counts, not impressions | 001-01's RSI component carries 95 of its 96 points; 092-01's holding period 50 of 53 |

### Round 2: three rules, kept
| Rule | Why | Effect |
|---|---|---|
| Level 1 names the term that carries the loss (side held, coins chosen, costs) on the losing days, and that term chooses the cases of levels 2 and 3 (market moves for the side; the coins' moves against the market for the coins chosen; costs: not measured further yet, written as a hypothesis) | one rule for every portfolio, not a v8 assumption that the side always carries the loss | v8 unchanged (side: -303 of -362 points on the losing days) |
| Who and what is named: the fewest, largest first, that carry more than half of the loss; the rest stays in the measures | one rule wherever the chain names carriers; visibility | level 2 names 001-01 and 092-01; level 3 one part each |
| Plain words and readable names (the idea's name beside its code; "holds as much / holds less but keeps r") | the operator reads it | wording only |
