# Box change E1: a strategy earns per day held at least its box peers (rule 2, per box)

(Part `admission` of `reasoning/replay/`; the change E1 of `../../../runs/BOX_PEERS_CALMAR_RUN.md`. Module
`../helper/parts/admission.py` (`added_bar: box_peers_gain`), tests `../helper/test_admission.py`. Written
2026-12-10, **before any run**; the findings are added below.)

## The change, as built
**In each box a strategy is placed in, its gain per day held there is at least the average gain per day held of the
box's other strategies chosen by today's rules; below it in any box, it is out** (before rules 2 to 5 run, which
then run unchanged: `update.select`, `combine.choose`).
- **Gain per day held in a box:** combine's own "return in a box" (`boxes.table`: the mean next-day return of its
  positions on its coin-days in a position in that box), **read on the days before 2022-01-01 only** (`chosen_on`
  2016-01-01 to 2021-12-31): the box reader's own code, fed each record's coin-days before that date. The last day
  kept has no next day, so no return of 2022 is read.
- **Its boxes:** rule 1's, as today (the whole record). Only the measure is cut to `chosen_on`.

## How the peers are formed (decided before the run)
- **The pool: the strategies today's rules choose from the same 122 candidates** (rules 1 to 5 at today's setting:
  16 expected, the 15 of v8 plus 028-04.b1), **computed once, before the bar**. Why: (1) a candidate that today's
  rules refuse (no step 5 on its common record, a box shown losing, related to an earlier one) is not a box member;
  letting it in would let a weak pool lower the bar; (2) fixed once, the order of reading decides nothing (no
  iteration: who leaves does not change anyone else's bar).
- **The candidate itself is left out** of its own peers (the bar is "the others"); each peer counts once (a mean of
  strategies, not of days: a strategy that trades more days does not weigh more).
- **A box with no peer** (the candidate alone among today's chosen there, or no peer with a day there before 2022):
  **no bar in that box**. Why: nothing to compare with; rule 2's own test ("not shown to lose") still applies there.
  Counted (`kept_without_a_bar` when no box at all is read).
- **A box where the candidate has no day before 2022:** not read (counted).
- **Applied to every candidate**, held or not: a non-chosen candidate that passes may enter if the strategy it was
  related to (rule 4) leaves.

## The run
- `box_change_e1/e1.json`, through the frame (`replay.py`), `"inputs": "built from"` (the 122 candidates of v8),
  the base **today's rules on the same 122** (the part's `today`), never the live file (built under an older rule 2).
  Verdict on the judge's frame from 2022-01-01.
- **Described on all years:** the same bar with the measure on every day (`before` past the last day), the part
  called directly (the frame refuses a setting chosen on the judge part), judged by the same rows. Not a verdict.
- **The portfolio created, backtested:** the judge's rows (return at the accepted fall, Calmar, worst fall, Sharpe,
  all years and from 2022) and combine's own measures for a version (`update.measure`, step 11, what `update.py`
  writes to `measures.json`), for today's portfolio and the changed one, on the same inputs.

## Expected outcomes (written before the run)
| # | Expected | Why |
|---|---|---|
| A | E1 helps on the years after the choice (return at the accepted fall higher, all years and from 2022) | the run card's mechanism holds out of the years it was found on |
| B | E1 helps on all years only (the description), not from 2022: a fit | the finding was read on all years |
| E1-1 | **many of the 16 leave: at least 6** | built in: in a box of n chosen strategies, those under the others' mean fail, and that is about half of every box with 2 or more; a strategy placed in 3 or 4 boxes fails if it is under in any one. A relative bar "in each box" removes a large share whatever the strategies are |
| E1-2 | 018-05.b1 leaves | the run card: 2.8 bp a day held below its peers' median (all years, portfolio multipliers) |
| E1-3 | at most 3 enter | a candidate outside today's 16 must beat the mean of today's chosen in every box and have been out only by rule 4 against one that now leaves |
| E1-4 | the box measures' noise is of the size of the gaps the bar reads | a box mean over a few hundred coin-days with a daily swing of 3 % has a standard error of about 10 to 20 bp; the gaps read here are a few bp. **I lean to B or neither**: the bar reads mostly noise between strategies of one box, and the cliff takes away diversification |

## Found
(to be written after the run)
