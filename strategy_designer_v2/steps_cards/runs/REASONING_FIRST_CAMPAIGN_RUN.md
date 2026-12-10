# The reasoning layer's first campaign, on the live portfolio (night of 2026-12-09 to 10)

(Written before the campaign runs, the designer, 2026-12-10 ~01:45 Paris. Topic 72; the layer: `../reasoning/`.)

## Purpose
Run the reasoning layer end to end on the live portfolio (`trading-bot/portfolios/v8_24coins/portfolio.json`), with the
real steps (diagnosis, plan_test, comparison or judge, read_test, challenge) chained by the cycle, **side by side**: it
changes nothing that trades. Read it against what the step back of 2026-12-09 reached by hand (topic 68).

## Settings
Campaign `first_20261210`; `--budget 8` USD; `--turns 8`; model `claude-opus-5-5`. No pipeline or rule plan is run
(the operator's switches).

## The five findings of 2026-12-09 (reached by hand)
| # | Finding | Where |
|---|---|---|
| F1 | the weakness is in falling markets (more falling windows since 2022; the strategies lower there, not in rising ones) | `EXPIRY_17_RUN.md`, `MARKET_REGIME_CHECK_RUN.md` |
| F2 | in falling markets the entries lost their edge, not the exits (against a random entry) | `MOVE_KEPT_RUN.md` |
| F3 | two strategies (001-01, 018-05) carry most losses in the falls; removing 018-05 helps | `WORST_FALLS_RUN.md`, the judge's P5 |
| F4 | keeping the gain helps across its band; the own-results protection is a fit | the judge's P1 to P4 |
| F5 | the next aspect is other information (funding, crowding), which does not exist: an information request | topic 68, the catalogue |

## Expected outcomes (one of)
1. **The layer reproduces the step back:** at least 3 of F1 to F5 are reached (a hypothesis supported or rejected by
   its test, or an information request, saying the same thing) within the 8 turns, with no step failing.
2. **Partly:** 1 or 2 are reached, or a step fails on some turns; the reading names which step and why.
3. **Not:** none is reached; the reading names where the chain broke (diagnosis, choice, plan, run, reading, challenge).
Also read: the cost and time per turn; how many verdicts the challenge reopened, and whether each reopen was right;
the aspects tested and not tested; anything the layer found that the step back did not.

## Reading
(below, after the campaign)
