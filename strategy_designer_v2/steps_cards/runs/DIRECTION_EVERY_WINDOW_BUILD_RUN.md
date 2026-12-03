# The direction read on every window (2026-12-03): build and proof

Build record. Branch `direction-every-window` (from `ccr-6624e33e-aakrpv`). The operator's decision of 2026-12-03 on
the finding of `SHORT_IDEAS_PICTURE_RUN.md`.

## Purpose
The night's 4 loop runs went to short boxes because the direction read a box's need on the 6 weak windows of v8 only
(falling-market windows, where shorts look rich). They tested 93 short ideas; 0 paid. Every book is judged by step 6
on every window, and on every window the coins drift up (a full short loses in every box). **Change the days read:
the need and the supply are read on every window**, the days the judge reads a strategy on. Same coin-days in the box
(regime at the previous close x side), same failed-tries divisor, same ties and no-box case. The weak windows leave
the score; the same rule read on them alone is shown beside, for reading.

## Expected outcomes (as the designer's brief set them, before the build)
| # | Outcome | Meaning |
|---|---|---|
| E1 | v8: the analysis's box becomes **rising agitated, long** (the picture's `with_every_window`) | the rule reads the money the judge reads |
| E2 | v8's other analysis files (`periods.csv`, `contributions.csv.gz`, `supply.csv`) byte-identical to the published ones | only the direction changed |
| E3 | A difference from E1 (in the analysis's box or in the ranking `auto` reads) | said, with its reason |

## What was built
| File | Change |
|---|---|
| `common/direction.md` | the need's words: over every window; "The days read": every window, the days step 6 judges a book on; "The weak windows": out of the score, shown beside (`with_weak_windows_only`); the reason and the evidence; "The days it replaces" |
| `orchestration/portfolio_analysis/helper/analyse_portfolio.py` | `directions`: the rule (`money`, `direction`, unchanged) read on every window; beside it, the same rule on the weak windows alone (None when no window is weak). `direction.json`: `need_from.read_on` = "every window" (the weak windows still named), `with_weak_windows_only` (box and twelve rows) in place of `with_every_window`. `analysis.md` part 6: the box on every window, then the weak windows' table beside |
| `orchestration/portfolio_analysis/card.md` | output 4, the reading order's note, proof 4 |
| `topics/60_the-research-loop.md` | the direction's line: every window |
| tests | `test_analyse_portfolio.py`: 2 new (a drifting coin: weak window says falling calm short, every window says rising agitated long, with need, supply, score to the point; no weak window gives the same direction and nothing beside; the all-negative case and the ties on every window) |
`common/target_box.py` (the ranking, `auto`, the failed tries) and the research loop are unchanged: they read the
analysis's twelve rows, which are now read on every window. One rule for both.

## Reading
**(a) Tests:** 338 passed, 0 failed (below).

**(b) v8** (15 strategies, weak windows w12, w18, w21, w28, w30, w31), rerun into a scratch folder
(`analyse_portfolio.py v8 --out ...`), not into `portfolio_analysis/v8/` (unchanged). `direction_every_window/proof.py`,
its output `direction_every_window/out/proof.md`. Failed tries read now on this branch (the night's 4 runs are not on
it).

**E2: yes.** `periods.csv`, `contributions.csv.gz`, `supply.csv` byte-identical; `direction.json` and `analysis.md`
differ, `analysis.md` only in part 6 (from its line 392). The contributions still add up (difference 0.0, 3,864 days).

**E1: yes, for the analysis's box.** The money left on every window (points):
| Rank | Box | Need | Supply | Score | Failed tries | Ranked |
|---|---|---|---|---|---|---|
| 1 | rising agitated, long | +200.49 | +33.86 | **+166.63** | 6 | +23.80 |
| 2 | falling agitated, long | +72.68 | +6.00 | +66.68 | 2 | +22.23 |
| 3 | rising calm, long | +105.11 | +39.50 | +65.61 | 3 | +16.40 |
| 4 | choppy agitated, long | +77.10 | +20.04 | +57.06 | 0 | **+57.06** |
| 5 | choppy calm, long | +50.21 | +21.36 | +28.85 | 0 | +28.85 |
| 6 | falling calm, short | +1.12 | +11.00 | -9.88 | 17 | -0.55 |
| 7 | falling calm, long | -1.12 | +21.53 | -22.65 | 16 | -1.33 |
| 8 | choppy calm, short | -50.21 | +1.41 | -51.62 | 0 | -51.62 |
| 9 | falling agitated, short | -72.68 | -1.07 | -71.61 | 26 | -2.65 |
| 10 | choppy agitated, short | -77.10 | -0.76 | -76.34 | 20 | -3.64 |
| 11 | rising calm, short | -105.11 | -0.65 | -104.46 | 0 | -104.46 |
| 12 | rising agitated, short | -200.49 | -1.05 | -199.44 | 0 | -199.44 |
Every short box but falling calm has a negative need: a full short lost there over the ten years. Falling calm, short
still has +1.12 of need, but the portfolio already takes +11.00 there: nothing left.
Kinds inside rising agitated, long: sources carry, value, volatility, flow and liquidity, relative value between
assets, event (tied at +200.49; taken: trend +27.45, reversal +10.81, seasonality +8.17); horizons within a day and
months (+200.49; taken: days +28.08, weeks +5.78).

**E3: one difference, in the ranking `auto` and the research loop read.** Divided by its failed tries (6 long ideas
tried there, none a candidate), rising agitated, long ranks **third** (+23.80); **choppy agitated, long is first**
(+57.06, no failed try), then choppy calm, long (+28.85). So `auto` would give the next run **choppy agitated, long**,
and **no kinds** (the kinds are the analysis's for its own box; `kinds_from` says so). The research loop's four slots
would get choppy agitated long, choppy calm long, rising agitated long, falling agitated long: all long. This is the
failed-tries rule of topic 60 working as written, not a fault: the brief's expectation was about the analysis's box.

**The old ranking, for comparison** (published v8, the weak windows; failed tries read now): rising agitated short
(+18.89), choppy calm short (+14.31), rising calm short (+6.48), falling calm short (+2.09 = 37.64 / 18), choppy
agitated short, falling agitated short: the six shorts first, every long below 0 (the night's runs were r01 rising
agitated short, r02 choppy calm short, r03 rising calm short, r04 falling calm short). Beside, in the new file:
`with_weak_windows_only` = falling calm, short, its twelve rows equal to the published table.

## Step back
- **The direction and the judge now read the same money.** On v8 it turns the direction from six short boxes to five
  long ones; the single short box with any need left (falling calm) is already taken by the portfolio.
- **The needs are large and the takes small** (rising agitated long: +200 need, +34 taken): a full long is holding's
  return, which a strategy is not asked to beat in full; the score ranks boxes, it is not a target to earn.
- **The weak windows no longer steer the research.** The portfolio's weakness in falling markets is still shown (the
  table beside); serving it is a hedge question (topic 58), judged by what it adds to the portfolio, not this rule.
- **What a practitioner would do next:** rerun v8's published analysis after the merge, then give the loop its
  ranking; read whether runs in choppy agitated long and rising agitated long find candidates.

## Untested
- The published analyses (`portfolio_analysis/v6`, `v7`, `v8`, `INDEX.md`) are not rerun: the designer reruns them
  after the merge. Until then `auto` and the research loop read v8's old `direction.json` (the weak windows).
- The failed tries with the night's 93 ideas merged (they are not on this branch): short ideas add to the short boxes
  only (already below 0); an idea whose text reads "both" would add to its long box too, lowering it. Not computed.
- `run_brief --target-box auto` and the research loop end to end on the new file (their code is unchanged; tested on
  hand-made analyses).
- A short's or a long's funding cost is not in the need (holding's return is close to close), as before.

## Tests
The cards' tests (pinned venv built from `trading-bot/requirements.txt`): **338 passed**, 0 failed (`pytest -q
strategy_designer_v2/steps_cards`, 6 min 24 s); of them new: 2 in `test_analyse_portfolio.py` (the need on every window
with the weak windows beside, on a hand-made drifting coin; the all-negative case and the ties on every window).
