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

### Round 3 (full data, all 15 strategies of v8)
| Rule | Why | Effect on v8 |
|---|---|---|
| Every "because" checked in each half of the explore half (2016-2018, 2019-2021), the groups fixed on the whole | a cause that holds in one half only must be said so (would it say the right thing elsewhere?) | 001-01 holds less before falls in 2016-2018 (0.74, t -3.1) but as much in 2019-2021 (1.01, t +0.2): its overall 0.87 is an average of two behaviours |
| The why reads each strategy on exactly the coin-days of the frame that sets the size | the size is measured there; a record made on extended data must not change the frame | v8 unchanged; 028-04 (v21, v24) loses its extra coin-windows; the terms equal the facts' series to 1e-6 (except 001-01, its record) |
| The bands' thresholds tested at (1.5, 0.5) and (3, 1) | a rule that depends on its thresholds is not standard | same costly moves, same carriers, verdicts within 0.1; kept (2, 0.5) |
| Each component's part: its share of the contributions' sum (not of the capped forecast) | the parts must add up exactly | fixed a 33-point gap (018-05's forecast capped at 20): parts now add up to 1e-16 |

### Round 4: the loss split by kind of part, every strategy together (kept)
Why: the rule "name the fewest strategies" hid a pattern across strategies (two of the three largest carriers lose
through their holding period). The split is exact (adds up to the loss) and is the portfolio-level answer to level 3.
On v8: of the 301 points lost when the market falls, **holding periods carry 159 (53 %)**, signals 136, costs 6; in
each half (2016-2018: holding -61, signals -59; 2019-2021: holding -98, signals -77) and in the falls that set the size
(signals -40, holding -34).

### Round 5: one short sentence per level, the long one and the measures after (kept; wording only)
No change of content: the rounds stop here (a round that changes nothing material, the plan's rule).

## The chain on v8 (short)
1. **Why does the portfolio lose money?** Because it is long when the market falls: the side held loses 331 points on
   those 668 days (the same in the falls that set the size).
2. **Why is it long when the market falls?** Because its strategies keep 75 % of their long exposure before those
   moves; 018-05 (plunge in uptrend rebounds) and 001-01 (high RSI trend continuation) carry more than half of the loss.
3. **Why do they keep their position?** Because holding periods carry 159 of the 301 points lost there and signals 136;
   018-05's 72-hour holding period keeps 0.90 of its bet; 001-01's RSI signal keeps 0.86 (0.74 in 2016-2018, 1.01 in
   2019-2021). Stop: elements of the config.

## Step 5: the versions against what changed (review question: does the why move as the composition moved?)
| Version | Added to v8 | Loss when the market falls | Holding periods | Signals | Added strategies there |
|---|---|---|---|---|---|
| v8 | (none) | -301 | -159 | -136 | |
| v14 | 103-02, 047-01 | -306 | -159 | -141 | both long; -8 and -6; keep 0.84 and 0.83 (do not tell the moves apart) |
| v21 | 028-04, 103-02 | -324 | -177 | -137 | 028-04: -47, of which its holding period -32 |
| v24 | 028-04, 122-02, 103-02 | -328 | -179 | -139 | 122-02: -6, half from its holding period |

Reading: the chain is the same in the four versions (long when the market falls; 75 to 77 % of the exposure kept;
the same carriers); where it moves, the composition explains it (028-04's holding period: holding 159 -> 177). Every
version added long strategies of the same design (a signal and a holding period): none changes the mechanism of the
falls. Expected outcome 3 met.

## Expected outcomes, read
1. Met: level 3 names config elements (a 72-hour holding period, a 14-day RSI signal), with counts per strategy.
2. Partly: the falls that set the size tell the same story as the falls in general; the within-day trading stays small
   (-6 of -301 in the costly moves). What changed the chain instead: the halves (round 3) and the split by kind (round 4).
3. Met (above).

## For the operator (decisions; nothing done)
- **001-01's committed record is older than its component's fix** (`WHY_RECORDS_RUN.md`): v8's facts and size read
  values today's code no longer gives (small on most days). Rerun its common record? (shared records: the operator's go)
- **028-04's committed record is older than the hourly data's extension**: values identical, fewer coin-windows.
- **The 38 data branches** `why-data/*`: delete once the records are no longer needed?
- **The why card's rules marked "tested 2026-12-14 night"**: keep, change or drop.

## Not done / untested
- The need step is not yet rebased on the why (next sub-step, with the operator).
- Costs as the main term (level 1): coded as a hypothesis stop, not tested on a real portfolio (none has it).
- The "coins chosen" path (groups by the coins' move against the market): tested only by a unit test, no real case.

## The operator's review (2026-12-15 morning)
- Rules 6 to 9 and 11 approved. Rule 10 ("name the fewest that carry more than half") replaced: an arbitrary filter
  that could lose information; now nothing is filtered, only ordered, and a "because" describes the whole portfolio
  through a split that adds up.
- The why / because structure enforced word for word: level 3 answered "what carries the loss" (159 / 136 points),
  not "why the exposure is kept". Now each question repeats the previous claim, and level 3 answers in exposure: of
  the long exposure kept before market falls, 52 % is held by signals (they keep 69 %), 49 % by holding periods (they
  keep 82 %); the loss split stays in the measures as the consequence.
- 001-01's common record rerun on today's code (`WHY_RECORDS_RUN.md`); the data branches kept for now.
