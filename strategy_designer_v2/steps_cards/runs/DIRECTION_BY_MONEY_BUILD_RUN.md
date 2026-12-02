# The direction by the money (2026-12-02): build and proof

Build record. Branch `direction-by-money` (from `ccr-6624e33e-aakrpv`). The operator's decision of 2026-12-02 on the
finding of `REGIME_OR_STRATEGY_PICTURE_RUN.md`, "Q1. The direction: by days, not by money".

## Purpose
The direction told the next run "falling calm, long". A full long there lost -149 points in the falling-market
windows; the short side made +149. Fix the rule that recommends the direction (`common/direction.md`) so it follows
the money and its side: **need** = what a full position on the box's side made on the portfolio's coin-days in the box,
**supply** = what the portfolio already takes there (every strategy, whatever regime its idea names), **score = need
minus supply, the money left**.

## Expected outcomes (as the designer's brief set them, before the build)
| # | Outcome | Meaning |
|---|---|---|
| E1 | v6: rising agitated, short (need +14.8, taken +0.7) | the rule reproduces the picture's reading |
| E2 | one generation ("no rule 3, shared days 0.6"): falling calm, short (+39.6, +2.5) | the same |
| E3 | v8: a box with a short side, not falling calm, long | the old rule's error is gone on the published version |
| E4 | a difference from E1 or E2 | said, with its reason |

## What was built
| File | Change |
|---|---|
| `common/direction.md` | "The rule that recommends it: the money left": the business definition (performance attribution against a full position), need, supply, score, ties, the no-box case, the kinds by the same logic, the reason and evidence, the split by the label left for later (beside the score, when the diagnostic exists); the rule it replaces |
| `common/target_box.md` | the paragraph on `auto`: the analysis chooses by the money since 2026-12-02; the market-days rule stays only when the last version has no analysis |
| `common/target_box.py` | `by_money` (the one rule: score, ties, no box), `money_table_md`; `start`: an analysis recommending no box gives the run no box (`box_from` says why) |
| `orchestration/portfolio_analysis/helper/analyse_portfolio.py` | `money` (need, supply and each kind's take by box, on given windows), `direction` (by the money; the kinds inside the box), `holding_by_coin_day`; the market-shares need removed; analysis.md's part 6 rewritten; `--out DIR` for a proof (INDEX.md left alone) |
| `orchestration/portfolio_analysis/card.md` | parts 4 and 6, the inputs, proof 4 marked replaced |
| tests | `test_analyse_portfolio.py`: need, supply, score on a hand-made portfolio; ties (larger need, then the map's order); the all-negative case; kinds. `test_target_box.py`: `auto` with no box recommended |

**The rule, in short.** Ties: scores equal to the hundredth of a point go to the larger need, then the map's order.
No box when the best score is 0 or less (the analysis says "No box recommended", `direction.json` has no regime and
its reason). The kinds: inside the chosen box, score = the box's need minus what the portfolio's strategies of that
kind took there; the values tied at the top all named. **One choice made in the build, against the brief's words:** the
brief wrote "need = the box's money left" for the kinds; I used the box's need, because the money left already
subtracts every kind's take and would count a kind's take twice. The ranking of the kinds is identical either way.

## Reading
**(a) Tests:** 301 passed (below).

**(b) v6 and the one generation** (`direction_by_money/proof.py`, the analysis's own functions; `out/proof.md`):
| Portfolio | Weak windows | New rule | need / supply / score (points) | The picture's numbers | The old rule |
|---|---|---|---|---|---|
| v6 (11 strategies) | w18, w28, w30, w32 | **rising agitated, short** | +14.79 / +0.66 / +14.13 | +14.8 / +0.7 | falling calm, long |
| one generation (19) | w12, w18, w21, w28, w30, w31, w32 | **falling calm, short** | +39.60 / +2.45 / +37.15 | +39.6 / +2.5 | falling calm, long |
**E1 and E2: no difference.** The contributions add up to the portfolio's sum (difference 0.0 and -2.2e-16).

**(c) v8** (the published version, 15 strategies; weak windows w12, w18, w21, w28, w30, w31). The full analysis was
written into a scratch folder (`analyse_portfolio.py v8 --out ...`), not into `portfolio_analysis/v8/` (unchanged; the
designer reruns it after the merge). It and `proof.py` agree.

**New: falling calm, short (+37.64 left). Old: falling calm, long.** E3.
| Rank | Box | Need: a full position there | Supply: the portfolio took | Score: the money left |
|---|---|---|---|---|
| 1 | falling calm, short | +40.30 | +2.66 | +37.64 |
| 2 | rising agitated, short | +19.32 | +0.43 | +18.89 |
| 3 | choppy calm, short | +15.91 | +1.60 | +14.31 |
| 4 | choppy agitated, short | +9.38 | +0.82 | +8.56 |
| 5 | rising calm, short | +6.85 | +0.37 | +6.48 |
| 6 | falling agitated, short | +0.94 | +0.50 | +0.44 |
| 7 | falling agitated, long | -0.94 | -0.31 | -0.63 |
| 8 | rising calm, long | -6.85 | -1.35 | -5.50 |
| 9 | choppy agitated, long | -9.38 | +0.10 | -9.48 |
| 10 | choppy calm, long | -15.91 | -1.90 | -14.01 |
| 11 | rising agitated, long | -19.32 | -1.63 | -17.69 |
| 12 | falling calm, long | -40.30 | -1.21 | -39.09 |
The old rule's box is last: a full long there lost 40.30 points on v8's weak windows.
- **Kinds inside falling calm, short:** source of return: carry, value, volatility, flow and liquidity, relative value
  between assets, event (six tied at +40.30: none of v8's strategies of these kinds took anything there); taken: trend
  +2.26, seasonality +0.95, reversal +0.39. Horizon: months (+40.30); taken: weeks +1.84, days +0.80, within a day +0.02.
- **Beside it:** with every window counted, the same rule says **rising agitated, long**; on the falling-market windows
  (14), falling calm, short (the same on v6 and the one generation).

## Step back
- **The rule now points where the money is and on its side**, on all three portfolios. On v8 the weak windows are
  nearly all falling-market windows, so the short side wins every regime; the long side's need is the exact opposite
  of the short's. As long as the weak windows are the falling ones, the direction will be short.
- **The kinds still hardly narrow** (topic 59's finding, read in money now): six sources of return and one horizon
  tie, because the portfolio holds no strategy of those kinds. That is true, not a fault of the rule; it says the
  portfolio's falling calm, short money is taken only by trend, seasonality and reversal ideas, and little of it.
- **A kind whose strategies lose in the box ranks above a kind never held** (its take is negative). One rule, stated in
  `direction.md`; not seen on v8 (every take is positive).
- **Every window against weak windows:** over every window the market rose, so the long side wins (rising agitated,
  long). The weak windows are chosen after the fact (as before): stated in the picture's risk.
- **What a practitioner would do next:** give the next run `--target-box auto` after the analysis of v8 is rerun, and
  read whether its ideas take part of the +37.6 points; then add the split by the label (right or late) beside the
  score once the "regime or strategy" diagnostic is approved: v6's +14.8 in rising agitated, short is almost all on late
  labels (the picture), money a regime specialist cannot take.

## Untested
- The published analyses (`portfolio_analysis/v6`, `v7`, `v8`, and `INDEX.md`) are not rerun: the designer reruns
  them after the merge. Until then `run_brief --target-box auto` reads v8's old `direction.json` (falling calm, long).
- `run_brief --target-box auto` end to end on a real run (tested on a hand-made analysis only); `combine/update.py`
  calling the analysis after a new version (its call is unchanged).
- A short's holding cost (funding) is not in the need: holding's return is close to close (C4, point 3).
- The no-box case on real data (it is not reached on any of the three portfolios).

## Tests
The cards' tests (pinned venv, pandas 2.3.3): **301 passed**, 0 failed (`pytest -q strategy_designer_v2/steps_cards`, 6 min);
of them new: 3 in `test_analyse_portfolio.py` (need and supply on a hand-made portfolio, ties and the all-negative
case, the supply's counts split out of the old direction test) and 1 in `test_target_box.py` (`auto` with no box).
