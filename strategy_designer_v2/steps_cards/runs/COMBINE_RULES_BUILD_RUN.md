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
