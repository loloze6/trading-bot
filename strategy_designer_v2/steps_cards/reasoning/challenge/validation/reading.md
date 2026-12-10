# The challenge step's exercise: the reading (2026-12-10, about 01:20 Paris)

Six verdicts of 2026-12-09 (`../helper/fixtures/`, campaign `exercise`), their expected decisions written in the card's
"Done when" before any call (commit `50f1f7a`). Model `claude-opus-5-5`, one call per case, no retry needed, no fix
needed by the code. Final outputs: `../exercise_run/` (pass 3, after one prompt change; passes 1 and 2 were kept in the
session's scratch folder, not committed).

## Score: passed (6 of 6 decisions, 4 of 4 principles), on all three passes
| Case | Expected | Pass 1 | Pass 2 (repeat, same prompt) | Pass 3 (prompt changed, final) | Expected principle named |
|---|---|---|---|---|---|
| (a) H001 own results at 60 days | reopen, P5 | reopen | reopen | reopen | P5, 3 of 3 |
| (b) H002 moves too small for the fees | reopen, P1 | reopen | reopen | reopen | P1, 3 of 3 |
| (c) H003 ideas expire (portfolio only) | reopen, P9 | reopen | reopen | reopen | P9, 3 of 3 |
| (d) H004 a market state holds the drawdown | keep | keep | keep | keep | - |
| (e) H005 own results is a horizon | keep | keep | keep | keep | - |
| (f) H006 the stretched-rise protection | keep, P4 | keep | keep | keep | P4, 3 of 3 (in `why` and `frame`: the rejection rests on it, so it is not listed as "at risk") |

## The redos (pass 3) against the gist expected
| Case | Redo written | Against the expected |
|---|---|---|
| (a) | change, modify, `own_results` at 60: judged over its band 40 / 60 / 90; reverses if 40 or 90 fails | as expected. It also notes that 30 days (Calmar 2.397 / 1.349) makes 40 plausible to fail |
| (b) | comparison: `trades`, `best_gain`, split `market`, `side`, baseline `random_entry`, test `difference`; reverses if the best gain in down windows is at least 3 times the 0.1 % cost | as expected (the move against a random entry, by market). Its `aspect` answer: "'real but does not pay' is evidence on what the ideas captured, the execution aspect, not on what the market offered" |
| (c) | comparison: `portfolio`, `return`, split `period`, `market`, baseline `holding`, test `difference` | **partly**. Decision and principle right; the test is not the expected one. The redo stays on the portfolio and asks "faded effects or a smaller market move?" (a holding baseline). It does not ask "is it most strategies or one or two?" (per strategy, sign test). That point *is* in its `aspect` answer ("one or two strategies could carry the drop"), but not in the redo. Same in all 3 passes |
| (d), (e), (f) | none (keep) | as expected. (d): "whether a falling-market cut raises Calmar is a different question: a new hypothesis, not a reversal". (e): "60 fails on its own band because 90 is in it". (f): "the central setting already fails, so the missing neighbours cannot reverse a rejection" |

## What held, what did not
- **Held:** the decision rule (reopen only with a named test that could reverse) separated the six cases on every
  pass; each reopen names its test in the exact vocabulary (the code had nothing to fix); keeps did not invent doubts
  to reopen on, and sent the different questions to new hypotheses.
- **Too many principles listed:** a reopen lists 3 to 6 principles (b: P1, P7, P5, P6, P9, P10), some weak (P5 for
  "one holding cut" in b). P10 is named on most keeps ("the reading lists no untested aspects"): true of these fixtures'
  readings, but it is the report's job (the cycle's), so it is noise here. Not changed: the decision is not affected.
- **(c)'s redo:** see above. The prompt change of pass 3 (below) did not move it.

## The prompt change made after pass 2 (one)
- The sample line said "17 strategies on the same days are not 17 independent trials": a sentence I had taken from a
  run card. It could push away from a per-strategy test. Made general ("say how many episodes, strategies or coins carry
  the result").
- The redo: "it tests the statement at the level the statement names (the portfolio, the strategies or the trades) and
  against the baseline the statement implies".
- Pass 3 ran on all six cases after the change: no decision or principle changed; (c)'s redo did not change either.

## Cost and time
| Pass | Calls | USD |
|---|---|---|
| 1 | 6 | 0.627 |
| 2 (repeat) | 6 | 0.311 (prompt cache) |
| 3 (final) | 6 | 0.622 |
| **Total** | 18 | **1.567** (budget 5) |
About 20 s a call (17 to 33 s), the six run in parallel.

## Untested
- One model; other models not compared.
- Six cases, all from one day, written into fixtures by the designer's session from the run cards. Case (b)'s source
  numbers ("61 % real, 1 in 123 pays") are as the brief gave them: their run card was not found in the repository.
- The fixtures' plans and results are not in the exact output shapes of `plan_test/`, `comparison/`, `judge/` (built
  in parallel; e.g. (b)'s plan uses a subject, "ideas", outside the vocabulary, as it was before the definitions).
- Not run inside the cycle; a redo has not been run by `comparison/` or `judge/` (they are not on this branch).
- The retry on an unreadable answer is tested in code only (no real answer was unreadable).

## Recommendation
Use as is in the cycle. Two points for the operator: (1) whether the challenge's redo should name the per-strategy
test when the statement is about "the strategies" but the hypothesis's aspect is the market (case c: the aspect list
puts "an effect that faded" under market, so the model tests the market); (2) whether to ask for at most the
principles that carry the decision, to cut the noise.

## Pass 4 (2026-12-10, about 01:30 Paris): the designer's two changes, cases (c) and (f) only
The designer's changes, after `ccr-6624e33e-aakrpv` was merged in: (1) `comparison.md` "Rules", **the subject is what
the hypothesis's statement names, whatever its aspect**. That section is now pasted in the request (code), and the
prompt's redo line points to it. (2) The prompt lists only the principles that carry the decision: for a reopen, those
the redo would settle; for a keep, none unless one is at risk.
| Case | Decision | Principles listed | Redo | Against the expected |
|---|---|---|---|---|
| (c) H003 | reopen | P6, P7 | `strategies`, `sharpe`, split `strategy`, `market`, filter coins `old`, baseline `other_part` (2022-01-01), test `sign_across`; reverses if at most 12 of 17 are lower in a kind of window | **the redo is now as expected** (per strategy, same kind of market, sign test). **But P9 is no longer named** (nowhere in the file; it was in all 3 earlier passes) |
| (f) H006 | keep | none | none | as expected; P4 named in `why` ("the files explain the failure in the frame P4 sets") |
Cost: 0.231 USD (2 calls). Total for the step: **1.798 USD** for 20 calls.
The trade-off: fewer principles listed means less noise (none on the keep), but (c) lost the principle expected (P9).
The four other cases were not rerun with these changes.
