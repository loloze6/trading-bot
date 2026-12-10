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

## Found (2026-12-10; `box_change_e1/`: `e1.result.json` the frame, `describe.result.json` all years and step 11,
`persistence.result.json` the check below)
**Inputs:** built from, the 122 candidates of v8. Today's rules on them choose **16** (v8's 15 + 028-04.b1; the live
file is not reproduced, as `admission.md` found: the base is today's rules, not the live file). Every one of the 16
had at least one box with a peer: no candidate was kept for want of a bar.

**Who leaves, who enters (chosen on 2016-2021):** 105 of the 119 read candidates are under the bar in at least one
box; of today's 16, **14 leave, 2 stay** (074-01.b1.d2, 077-01.b1); **2 enter** (018-02, 026-04.b2.d1.d1: both pass
in every box, and were out today by rule 4 against strategies that now leave). The portfolio: **4 strategies**,
weights 018-02 0.5, 026-04.b2.d1.d1 0.5, 074-01.b1.d2 0.5, 077-01.b1 1.0 (rule 5 again on the 4).
Example: 018-05.b1 earns 35.7, 27.0, 26.7, 3.2 bp a day held in its 4 boxes, against its peers' 72.0, 46.8, 30.0,
33.0: under in all 4. 031-01.g1 is above in 3 of its 5 boxes (160 against 51 bp in rising calm) and leaves for
choppy calm long (14.5 against 31.4).

| | Today's rules (16) | E1, chosen on 2016-2021 (4) | E1 on all years, description (7) |
|---|---|---|---|
| **Judge, from 2022:** return at the accepted fall | 22.4 % | **21.1 %** | 52.3 % |
| Calmar / worst fall / Sharpe, from 2022 | 1.38 / 17.5 % / 1.44 | 0.71 / 13.1 % / 0.76 | 1.61 / 14.3 % / 1.46 |
| **Judge, all years:** return at the accepted fall | 41.0 % | 123.3 % | 97.5 % |
| Calmar / worst fall / Sharpe, all years | 2.58 / 17.5 % / 2.20 | 2.75 / 15.7 % / 1.82 | 2.68 / 14.7 % / 1.98 |
| **Combine, step 11** (all years, common records): Sharpe (holding 1.06) | 2.006 | 1.914 | 2.003 |
| yearly / worst fall / Calmar | 21.1 % / 8.5 % / 2.50 | 26.7 % / 9.7 % / 2.76 | 22.6 % / 8.1 % / 2.77 |
| yearly at a 20 % worst fall (scale) | 57.8 % (2.47) | 63.2 % (2.16) | 65.1 % (2.57) |
| ready | yes | yes | yes |

**Verdict (frame): does not help** (from 2022: 21.1 % against 22.4 % at the accepted fall). The all-years gain
(123 % against 41 %) is on the years the bar chose on (2016-2021 inside "all years").

| # | Expected | Found | Held? |
|---|---|---|---|
| A | helps from 2022 and all years | all years yes (123 % vs 41 %, mostly the years chosen on); **from 2022 no** (21.1 % vs 22.4 %; Sharpe 0.76 vs 1.44, Calmar 0.71 vs 1.38) | **no** |
| B | helps on all years only: a fit | chosen on 2016-2021: helps on all years, not after; the description (measure on all years) helps on both, as a bar read on the days it is judged on will | **yes** |
| E1-1 | at least 6 of the 16 leave | 14 leave | yes (more than expected) |
| E1-2 | 018-05.b1 leaves | leaves (under in its 4 boxes) | yes |
| E1-3 | at most 3 enter | 2 enter | yes |
| E1-4 | the gaps are noise; lean B or neither | the gaps are tens of bp, not a few (box returns 20 to 160 bp a day held), but they **do not persist**: over 58 (strategy, box) pairs of today's 16, the gap to the peers on 2016-2021 against the gap on 2022-2026: rank correlation **0.04** (p 0.75); same sign in 59 %; of 34 under their peers before 2022, 21 still under after | yes: the bar reads a gap that does not carry |

## Added after the run: the period the bar chooses on (the designer, for the operator, 2026-12-10)
Asked after the run, so **no prediction was written for it**. `box_change_e1/periods.py` (`periods.result.json`): the
judge's own frame (`judge.evaluate`: one size per portfolio, from its all-years factors), cut to 2016-2021; its
from-2022 and all-years rows equal the frame's above (a check).

| Judge's measures | Today 2016-21 | E1 2016-21 | Today from 2022 | E1 from 2022 | Today all years | E1 all years |
|---|---|---|---|---|---|---|
| return at the accepted fall | 57.4 % | 259.4 % | 22.4 % | 21.1 % | 41.0 % | 123.3 % |
| Calmar | **5.39** | **4.88** | 1.38 | 0.71 | 2.58 | 2.75 |
| worst fall | 11.8 % | 15.7 % | 17.5 % | 13.1 % | 17.5 % | 15.7 % |
| Sharpe | 2.71 | 2.37 | 1.44 | 0.76 | 2.20 | 1.82 |

(E1 on all years, the description: 2016-21 141.8 %, Calmar 3.64, fall 14.7 %, Sharpe 2.32.)
**On its own period the rule does not do what it is meant to:** it was meant to remove what lowers the Calmar, and
on 2016-2021, the days its measure reads, the Calmar falls (4.88 against 5.39), the Sharpe falls (2.37 against
2.71) and the worst fall deepens (15.7 % against 11.8 %). Its higher return at the accepted fall there (259 % against
57 %) comes from the size alone (2.30 against 0.87): with 4 strategies the factors' fall is smaller, so the judge
scales it up; per unit of fall it earns less. So the all-years gain above is a scaling effect, not the mechanism.

## Reading
- **The mechanism is real in-sample, the bar does not carry.** A strategy's place against its box peers in
  2016-2021 says almost nothing of its place in 2022-2026 (rho 0.04). The run card's finding (rho 0.48 with the
  Calmar effect) was read with the measure and the effect on the same days.
- **The form is too strict whatever the measure.** "At least the others' mean, in every box" removes about half of
  every box by construction, and a strategy in 4 or 5 boxes almost surely fails one: 14 of 16 left, the portfolio
  fell to 4 strategies, and from 2022 its Sharpe halved (0.76 against 1.44) for a slightly smaller fall.
- **What I would change in the proposal:** not adopt E1. If the mechanism is kept for another test: (1) a bar on
  evidence, as rule 2 already is (a gap shown, t of the difference ≤ -2, not a sign), so noise does not decide;
  (2) on the strategy's pooled days in its boxes, not in each box (one cliff, not four); (3) first check that the
  measure persists (rank correlation between two halves) before any rule reads it: here it does not, which also
  weighs on E3 (weights by the same measure).

Tests: `../helper/test_admission.py` 10 (8 before + 2: the bar on small inputs, the days cut and given back).
