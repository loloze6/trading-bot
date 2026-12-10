# Which candidate lowers the portfolio's Calmar, and how to see it at creation (2026-12-10)

## Purpose (the operator, 2026-12-10)
"Avoid the approach test and see": identify why a strategy lowers the portfolio's Calmar, and which measures of a
candidate, compared with the other candidates of its box, show it at portfolio creation. Then propose changes to the
portfolio creation logic (`orchestration/combine/`), and test each, one session each, on the candidates we have, with
the portfolio it creates backtested.

## What was measured (files in `box_peers_calmar/`)
The 122 candidates of v8 (`combine/portfolios/v8/portfolio.json`, `candidates`), each at the portfolio's multipliers
(`common/portfolio_book.py`). The effect: the live portfolio's Calmar with the candidate minus without it (a held one
removed; one not held added at weight 0.1, the others unchanged).

1. **Measures and effect on the same period (all years)** (`measures_same_period.py`, `stats_same_period.py`): 47 of
   122 lower the Calmar.
   | Candidate | n | Lower the Calmar |
   |---|---|---|
   | earns less per day held than the median of its box peers | 62 | 37 (60 %) |
   | earns more | 60 | 10 (17 %) |
   | earns less **and** own Calmar below its box peers' median | 38 | 27 (71 %) |
   Gain per day held: rank correlation with the effect 0.48 (AUC 0.80 read the right way); own Calmar 0.47; Sharpe
   0.45. No signal: days in the market (0.05), moving with box peers (0.14). 018-05: 17.7 bp a day held, 2.8 below
   its peers; own Calmar 1.05, 0.50 below: flagged by both.
2. **Measures on 2016-2021, effect on 2022-2026** (`measures_two_periods.py`): a different question (predicting a
   later period), kept for the record: days in the market came first (more than box peers: 83 % hurt against 62 %),
   which is the 2022-2026 market (exposure hurt then), not a property of the strategies.

## Why (the mechanism)
Candidates of one box trade the same market state: on the 15 held, the position held is 0.30 to 0.70 and the coin's
swing on a day held 2.6 to 4.1 % for every one. So they carry about the same risk per day held; what separates them is
**what they earn for it**. A candidate that earns less per day held than the box's others adds the box's risk with
less gain, and lowers the portfolio's return per unit of fall. This is the standard condition for adding to a
portfolio (a member improves it when its return per unit of risk is above the portfolio's, times their correlation),
read inside a box, where the risk is alike. Rule 2 asks only "above 0 in each box"; nothing compares a candidate with
what the box's other members earn.

## Proposed changes (each tested in its own session; nothing adopted)
| # | Change | Why this form | Its risk |
|---|---|---|---|
| E1 | **Rule 2, per box: a strategy earns per day held at least the average of the box's other admitted strategies** (else it is out, as rule 2 does for a losing box) | the measured mechanism, read where the risk is alike | relative: the bar depends on who else is admitted; a cliff for strategies near it |
| E2 | **Rule 2, per box: a strategy earns per day held at least holding the coin in that box** (the operator's reference) | absolute: the bar does not depend on the pool | 018-05 passes it (it beats holding in its 4 boxes): it may not catch the mechanism |
| E3 | **Rule 5, per box: the box's money shared in proportion to each strategy's gain per day held** (none below 0) instead of equally | soft: no cliff, a weaker strategy keeps a smaller share | weights from results: the parked risk factor (2026-12-02) lost return; to be judged on years not used |

**Guard against fitting** (the finding came from all years): each change is chosen on 2016-2021 and judged on
three periods: **2016-2021 alone** (the period it chooses on: does the rule do what it is meant to there; the operator,
2026-12-10), **from 2022** (years it did not read: not a fit), and all years. Each is compared with today's rules on the
same inputs (not with the live file, built under an older rule 2).

## Expected outcomes (written before the tests)
- **A:** E1 helps on the years after the choice (return at the accepted fall higher, all years and from 2022): the
  mechanism holds out of the years it was found on.
- **B:** E1 helps on all years only: a fit; the mechanism is real but the bar does not carry.
- **C:** E2 changes little (its bar is easy for selected strategies).
- **D:** E3 helps less than E1 or loses return, as the risk factor did.

## Results
(to be written from the three sessions' reports)
