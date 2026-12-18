# n1218_yields_run: US Treasury yields (10y, 2y, curve), read the next trading day

Run 2026-12-18 on branch `n1218_yields_run`. **Unfinished: the loop was stopped by hand once, then the usage limit refused a model call; the orchestrator said not to restart it.** Budget 20 USD, about 7.4 spent, about 12.6 left (loop's own count, `spent_before` of turn 7: 7.41).

## The brief (quoted from `01_brief/briefs/133_two-year-yield-shifts-lead-coins.md`)
> When the US 2-year Treasury yield has risen over recent weeks by much more than its usual change, money is getting dearer. A coin then tends to fall over the following days to weeks. When the 2-year yield has fallen unusually, the coin tends to rise. The coin's move follows the change in the price of money with a delay, rather than pricing it in on the day.
> The theory would be wrong if: after unusual rises coins do as well or better than after unusual falls; or the coin's whole response happens on or before the day the yield change becomes known.

Instruments: the run's 12 coins (BTC, ATOM, ZEC, INJ, GRT, DOGE, ADA, FIL, NEAR, CRV, AAVE, LTC), 1d bars. The brief names the 2-year yield, the outcome is the coin's own next move.

## Counts
| Item | Count |
|---|---|
| Ideas written (step 2) | 4 (133-01 to 133-04) |
| Ideas backtested (step 4 ran) | 6 (the 4, plus 3 follow-ups: 133-03.a1, 133-01.c1; 133-02.c1 stopped mid-run) |
| Really read the series | 6 of 6: every plan's config uses `YieldChangeComponent` on `us_2y_yield` (133-02.c1 also `us_10y_yield`) |
| Step 5 verdicts | no effect: 3 (133-01 +0.76, 133-02 +0.67, 133-01.c1 +0.93); not observable: 2 (133-03, 133-03.a1); mismatch: 1 (133-04); 133-02.c1: not given (model refused the call) |
| Step 6 | 6 of 6 not profitable enough |
| Real and paying | **0** (no record folder) |

## Ideas
| Id | Idea | Step 5 | Step 6 | USD |
|---|---|---|---|---|
| 133-01 | 2y yield rises unusually, short the coin | no effect | no | 2.06 |
| 133-02 | 2y yield falls unusually, long the coin | no effect | no | 0.63 |
| 133-03 | yield rise not yet priced, catch-up fall (with vetoes) | not observable | no | 1.07 |
| 133-04 | yield fall not yet priced, catch-up rise (with vetoes) | mismatch | no | 0.77 |
| 133-03.a1 | 133-03 on all coins | not observable | no | 1.08 |
| 133-01.c1 | 133-01 in an agitated market, 40 days | no effect | no | 1.05 |
| 133-02.c1 | 133-02 over 3 days | step 5 refused (usage limit) | not run | not counted |

## Years covered
Windows `research_2016.json`: 4-month folds from 2016-01 on; each coin from its own listing (plus warm-up); the yield files start 2016. A first 133-01 BTC run has 28 window folders. I did not read each plan's data limit line separately.

## Components built, failures
- Components built: none (no build record in this run).
- Failures: the usage limit stopped the run at about 03:36 (before my start), then at 133-02.c1 step 5 (about 10:40).
- Engine defects the orchestrator passed me (taken as cherry-picks on this branch, tests pass: 179 in `test_regime_veto_history.py` + `test_built_components.py`): `978e01af341` (yield maturities inside the class) and `f047643c781` (a veto's transforms count in the regime history length).

## To retest (made before `f047643c781`: a windowed transform inside a veto)
- `133-03_unpriced-yield-rise-catchup-fall_1d`: veto `y2_regime` standardise window 365 (min 91).
- `133-04_unpriced-yield-fall-catchup-rise_1d`: veto `y2` percentile (window not read, counted as windowed).
Not affected (read from configs): 133-01, 133-02, 133-02.c1 (no veto), 133-03.a1 (empty vetoes), 133-01.c1 (identity veto only). Nothing edited; no wish index lines removed (no build failed in this run).

## Unfinished
133-02.c1 (rerun step 5 on), its siblings 133-02.c2, c3; the queue after them. Not restarted by order.

## What the series' mechanism got wrong
Nothing seen in this run beyond the two engine defects above (the veto history one may have made 133-03/133-04 results wrong).

## Reading
1. The yields were read as intended (6 of 6 plans), the outcome was the coin's own next move.
2. The clean plain ideas (133-01, 133-02) show no effect, and fail step 6 on Sharpe against holding and Calmar.
3. The two catch-up ideas with vetoes (133-03, 133-04) are not settled: their vetoes ran with the defect.
4. Nothing real and paying; a cost of 7.4 USD for 6 ideas.
5. Next: retest 133-03 and 133-04 on the fixed engine, then finish 133-02.c1 and its siblings, if the operator resumes.
