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

## Results (2026-12-10; sessions' write-ups: `reasoning/replay/validation/box_change_e1.md`, `box_change_e2.md`,
`box_peers_calmar/e3/reading.md`)
Today's rules on the same 122 candidates (16 strategies) against each change, judge's frame (sized to the 40 %
accepted fall); each change chosen on 2016-2021.
| | Strategies | Return at the accepted fall 2016-21 / from 2022 / all | Calmar 2016-21 / from 2022 / all | Sharpe 2016-21 / from 2022 |
|---|---|---|---|---|
| today's rules | 16 | 57.4 / 22.4 / 41.0 % | 5.39 / 1.38 / 2.58 | 2.71 / 1.44 |
| E1 (vs box peers) | 4 | 259.4 / 21.1 / 123.3 % | 4.88 / 0.71 / 2.75 | 2.37 / 0.76 |
| E2 (vs holding in the box) | 10 | 75.2 / 23.9 / 50.5 % | 5.24 / 1.32 / 2.75 | 2.68 / 1.31 |
| E3 (box money by gain) | 16 | 60.0 / 21.2 / 41.7 % | 4.95 / 1.30 / 2.54 | 2.67 / 1.30 |

**Reading.**
1. **No change raises the Calmar or the Sharpe, not even on 2016-2021, the period its measure reads.** The mechanism
   of the 122-candidate analysis does not hold when applied as a rule.
2. **The measure does not persist:** a strategy's gain per day held against its box peers on 2016-2021 against
   2022-2026: rank correlation 0.04 (E1, 58 strategy-box pairs), 0.02 (E3, 60 pairs). The same-period relation of the
   analysis (0.48) was largely the outcome read twice: a strategy that earned less on a period lowers the Calmar on
   that same period.
3. **Every "gain" in the return at the accepted fall comes from the size**, not from more return per unit of fall:
   fewer or concentrated strategies give a smaller worst fall at the factors, so a larger size (E1: 2.30 against 0.87).
   E1 on 2016-2021: return at the accepted fall 259 % against 57 % while its Calmar falls (4.88 against 5.39).
   **This is a weakness of the judge's criterion** adopted this morning: the size follows the worst fall at the factors
   (19 coins, before the size), which can understate a concentrated portfolio's fall; the criterion should be read with
   the Calmar and the Sharpe beside it until that is settled.
4. Expected outcomes: A no; **B yes** (E1 better on all years only, by the size); C no (E2 removed 9); D yes.

**What this means for the portfolio creation logic.** A per-strategy gain read on past years does not rank what a
strategy will bring later (E1, E2, E3), so no bar or weight built on it carries. The sessions' proposals, for a later
attempt: (a) a bar "below on evidence" (t ≤ −2), as rule 2 does, not "below a mean"; (b) first check that a measure
persists across two halves before building a rule on it; (c) compare per unit of position (E2: a 0.2-0.8 position
was compared with a full one).

## Next (the operator, 2026-12-10): characteristics of a strategy, general, not one case
**Principle kept (the operator: "keep this in mind"): a measure supports a creation rule only if it is stable for a
strategy from one period to the next** (checked first: the same measure on 2016-2021 and 2022-2026, ranked across the
candidates). A measure that does not persist (gain per day held against peers: 0.02 to 0.04) cannot.
Three families proposed by the operator, to define and then check for stability:
1. **Loss potential:** how much a strategy can lose for the money it is given (018-05: 5 % of the weight, 25 % of the
   worst fall).
2. **Loss pattern:** frequent, repeated losses made up by rare large gains, which look profitable on average.
3. **Resistance:** what the strategy does when the market changes and falls (protection, or falling with it).


## Correction (2026-12-10, the operator: "think about your conclusions twice before telling them as facts")
The statement above that "a per-strategy gain read on past years does not rank what a strategy will bring later" was
too broad. What was measured is narrower: among strategies **already selected**, inside one box, their rank **against
each other** on gain per day held does not repeat (0.02 to 0.04). Measured since (`strategy_traits/gain_persistence.py`):
of v8's 122 candidates, all earned in 2016-2021 and **113 of 122 still earn in 2022-2026**; the rank of their mean
return repeats (rank correlation **0.80**), their Sharpe too (0.45); the 15 held earn in both periods (15 of 15),
keeping about 28 % of their 2016-2021 gain (median). **The research's selection carries to years it did not see; what
does not carry is the fine ranking among strategies that all passed it.** E1 to E3 failed for that narrower reason.
