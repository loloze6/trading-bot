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

## Reading (the designer, 2026-12-10 ~02:45 Paris)
**What ran.** 30 turns in five resumes, 95 step calls, 19.02 USD (18.44 in the journal; the diagnosis's 0.58 was not
counted, a key mismatch fixed since), about 45 minutes of steps. 33 hypotheses (15 from the diagnosis, 18 written by the
readings): 26 comparisons, 3 changes, 3 rules, 1 pipeline. Aspects tested: 8 of 10 (ideas and sizing only through a
pipeline brief and a rule proposal, for the operator). **It stopped four times on defects of the layer**, each fixed
and resumed: a retest's files not found by challenge, then by plan_test; a redo the comparison tool refuses (a holding
baseline on trades: specs are now checked by the tool's own `read_spec`); a stale input of a replaced redo.

**Outcome 2, partly**, against the five findings of 2026-12-09:
| # | Finding | Reached? |
|---|---|---|
| F1 | the weakness is in falling markets | **yes**: H003 (from 2022, long entries in down windows no better than random: 13 members, 11,903 trades, difference -0.08; in up windows they still beat random, +0.84, t 3.3); H009 (12 to 13 of 15 strategies lower from 2022 in the agitated labels) |
| F2 | at the entry, not the exit | **yes, and sharper**: H003 for the entry; H001 (6+-bar long trades in down windows keep less than random, the 3+-bar exception of 2026-12-09) |
| F3 | 001-01 and 018-05 carry the falls; removing 018-05 helps | **partly, and a new angle**: H030 supported: 018-05's entries never beat a random entry, even before 2022 (2,632 trades, -0.30, t -0.65): it was admitted against holding, its gains are market exposure; H004 proposes the correlation rule be read inside the falls (a rule, for the operator). Removing it was never judged (below) |
| F4 | keep the gain helps; own results is a fit | **no**: the judge was never called in 30 turns |
| F5 | other information is next | **no request**: the information hypothesis (H012) was tested three times by proxies (market against coin regime), each open |

**New, not reached on 2026-12-09:**
- the weakening since 2022 follows agitation (high swings) whatever the direction; calm choppy and calm falling held (H009);
- before 2022, the strategies trailed holding in the 2016-17 rise and beat it in 2018-21: their edge was standing aside in falls (H011);
- the short book (032-01, 074-01) has no entry edge since 2022 (H019 supported), nor 026-03 (H026);
- step 5 admitted 018-05 against holding, not against a random entry (H030): a test that rule changes could fix (H010, H029: rule proposals).
**Rule proposals for the operator** (none run): H004 (correlation inside the falls), H006 (rolling coin factors), H008
(the unlabelled days), H010 (step 5 judged on 2022+ folds), H029. **A pipeline brief**: H013 (short the weakest coins
while the market falls).

**Defects of the reasoning itself (fixed in `cc31cad3f4f`, to be read in the second campaign):**
1. retests crowded out untested hypotheses (12 of 30 turns; H001 and H002 four tests each): the choose rule now puts a
   never-tested hypothesis before a retest;
2. the challenge reopened without seeing the earlier tests (8 of the last 10 turns reopened): it now gets them and must
   not repeat one;
3. the judge was never reached (3 changes among 33 hypotheses; comparisons always cheaper): read_test now follows a
   supported cause with a candidate fix, a `change` from the judge's list (the cycle's objective: explain and fix).
