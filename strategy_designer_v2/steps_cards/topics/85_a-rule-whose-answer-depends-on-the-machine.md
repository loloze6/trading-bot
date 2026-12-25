# Topic 85: a portfolio rule whose answer can depend on how busy the machine is

Status: open (noted, nothing built)  
Where: `orchestration/combine/` (the rule "distinct bets")  
Opened: 2026-12-25, by the 1M study (`runs/study_1m/fast/pull/RUN.md`)

## Question
Should the same records and the same rule always give the same portfolio, on any machine?

## Seen
- The rule searches the largest set of strategies that are different bets, with a time limit of 900 seconds (`combine.largest_set`, `time_limit`). On a loaded machine, at one date of 24, the limit was hit and the best set found so far was kept: the honest figure read +65.4 % a year instead of the published +67.6 (the judge does say "not solved to optimality").
- v28's own judge run was solved at every date.
- **The last tie of the same function is not applied** (2026-12-25, the 1M study's checker, part 31). 22 of the 283 candidates are another candidate under a second name (the same gain every day, 16 groups). Between two such names the rule says "the first by key"; `combine.largest_set` takes the second in all three groups v28 holds, because the term meant to decide (1e-9 a rank) is far below the solver's tolerance. Harmless for the gains, the books being the same; but the names chosen are not what the rule says.

## Why it matters
Two runs of one rule can choose two portfolios, and the difference looks like a finding.

## Options
| Option | Gain | Risk |
|---|---|---|
| A. A step not solved is refused, not kept: the run stops and says so | the same answer everywhere | a run may have to be made again, alone on its machine |
| B. A limit counted in work done, not in seconds | the same answer everywhere, no refusal | an unsolved set is still kept, the same everywhere |

Recommended: **A**, the simplest; it happened once.

## Links
Topics 74, 84; `runs/STUDY_1M_RUN.md` finding 76.
