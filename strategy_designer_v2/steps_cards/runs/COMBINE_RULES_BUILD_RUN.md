# COMBINE_RULES_BUILD (2026-12-01): rule 3 dropped, rule 4 on the days of the shared boxes at a provisional 0.6

Asked by the designer for the operator's decision of 2026-12-01 (next steps A19, points 2 and 3; evidence
`PORTFOLIO_RULES_QUICK_RUN.md`). Branch `combine-rules-3-4`. Written before the proofs. No backtest, no model call,
nothing published (no version in `portfolios/`), no strategy or stored result removed, no unseen-coins test.

## Purpose
Change the portfolio function `orchestration/combine/` (card, `helper/combine.py`, `helper/update.py`, tests):
1. rule 3 (one per family) is dropped;
2. rule 4 (unrelated) measures the correlation on **the days of the boxes two strategies share** (defined first in
   `common/regime.md`), not on every day;
3. rule 4's bar becomes 0.6, provisional until the unseen coins confirm it (else 0.5 stays).
Everything else stays (rules 1, 2, 5, 6, rule 4's order, step 10).

## Expected outcomes (written before the proofs)
| # | Outcome | Meaning |
|---|---|---|
| 1 | The cards' tests pass with the pinned environment (pandas 2.3.3) | the change breaks nothing the tests cover |
| 2 | On the quick calculation's fixed input (the 97 candidates naming no market + the replay's 25), the new code gives exactly the 19 books and weights of `portfolio_rules_quick/one_generation.json`, entry "no rule 3, shared days 0.6" (Sharpe 2.07, worst fall 7.3 %) | the code does what the operator decided on the numbers the operator saw |
| 3 | A difference in books or weights | either the script and the code define the shared days differently (said, with which is right by the definition), or an order tie is broken differently |
| 4 | On today's 133 register candidates, `update.py`'s selection (not written) keeps more books than v6's 11 | dropping rule 3 lets variants of one idea in where they do not compete |

## Method
`runs/combine_rules_build/proof.py` (output `proof.json`), pinned environment (pandas 2.3.3, numpy 2.5.1):
(b) the fixed input built exactly as `portfolio_rules_quick/rules.py` builds it (this checkout in place of its
`/root/rf3`), then `update.select` (the new code) and `update.measure`; (c) `update.select` and `update.measure` on
`update.candidates(books.json)`, nothing written in `portfolios/`.

## Reading
| # | Proof | Result |
|---|---|---|
| 1 | The cards' tests (`VENV -m pytest -q strategy_designer_v2/steps_cards`) | **290 passed** (3 new in `combine/helper/test_update.py`: two variants of one idea both enter; the same bet twice is left out on the shared boxes' days; the correlation read on the shared days only) |
| 2 | Fixed input: 97 naming no market + the replay's 25 = 122 | **identical**: the same 19 books, largest weight difference 0.0; Sharpe 2.069, yearly +18.41 %, worst fall 7.3 %, +59.83 % a year at a 20 % fall (scale 2.886), as in `one_generation.json` |
| 3 | A difference | none. One change that could have made one: the brief order's ties are now broken by key (before, by a set's order, which Python does not fix); the script broke them the same way |
| 4 | Today's 133 register candidates (the same list as v6), not written | **19 books** (v6: 11): 10 of v6's kept, 1 left (night7_chopreversal 045-01, related on its shared days), 9 entered (among them night 8's choppycalm 058-02 …b2.e1 and two more of night 6's yearlow 031-01 family, which rule 3 kept out). Sharpe 2.10 (holding 1.06, ready by step 11), yearly +17.2 %, worst fall 7.0 %, Calmar 2.44, +58.0 % a year at a 20 % fall (scale 3.0). Today's rules on the same 133: 11 books, Sharpe 1.90, +15.5 %, 7.5 %, +46.3 % (quick run). 3 of the 19 are old-state strategies (the same 3 as in v6); 112 left out by rule 4, 1 by rule 2 |

**What changes for existing outputs:** v1 to v6 stay as published (built by the earlier rules; their `portfolio.json`
says so by its commit); nothing is rebuilt. The next `update.py` call writes v7 only when the list of candidates
changes (today's list is v6's: it would write nothing); `addition.py` (A8) now builds its two portfolios by the new
rules, so a reading made before today and one made after are not comparable. Removed as obsolete: `combine.family`,
`combine.generations`, `combine.daily` (rule 4's reader of the register's research returns), `update.daily`,
`update.related_on` (moved, as one function, to `combine.related_on`). Two finished scripts called the old functions
and run only at their own commit: `topics/57_review/a2/a2_picture.py` (a two-argument `related`, `cb.RELATED` now 0.6)
and `runs/replay_followup/exposure.py` (`cb.daily`). `ideas_similarities_check` and the register do not use them (grep).

## Step back
- The code does what the operator decided on the numbers the operator saw; rule 4 is now the only rule on similarity.
- On today's register the change reads as on the quick calculation: more books (19 for 11), smaller weights (most at
  1/15), a better return at equal risk (+58 % for +46 % at a 20 % fall). That is read on the same data the 0.6 was
  chosen on: it proves the build, not the bar.
- Next (not done here): the bar's confirmation on the unseen coins; the removal list; the operator's go to merge.
