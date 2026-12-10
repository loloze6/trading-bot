# Replay, part `sizing`: its proof

(The part: `../helper/parts/sizing.py`; the definition `../../../common/replay.md`; the factors `../../../common/sizing.md`,
code `orchestration/combine/helper/sizing.py`. Written 2026-12-10, **before any run of the proof**; the findings are
added below once run.)

## What the part does (as built)
- **What runs again:** `sizing.frames` and `sizing.factors` (the step's own functions, unchanged) on the version's
  common records, **filtered to the window of the setting** before `factors` runs (an input filter; the step is not
  edited). They give each coin's factor and the correlation factor.
- **The setting:** `{"from": day, "to": day}` (the window the factors are measured on). For the band (`replay.md`: a
  length, ⅔, 1 and 3⁄2), the spec adds `"days"` (the window's length, `to` − `from` + 1) and `"band_on": "days"`: each
  value N of the band is the window of N days ending on `to`. `chosen_on` is the window; the judge part starts the day
  after `to`.
- **Today:** the same functions on the whole history (no filter), as `sizing.for_version` measured the live file.
- **The portfolio with new factors** (the frame's evaluation, `parts/sizing.py`, `evaluate`, called by `replay.py`'s
  `judge_rows`): the Book at the new factors (`portfolio_book.Book.at_factors`, an added method): every row's
  multiplier = the file's size × the new coin factor × the new correlation factor; the worst fall at the factors
  measured at the new factors on the whole history; then the judge's frame as for any change (the size follows the
  new worst fall: 0.40 ÷ (2 × that fall)).
- **Fall 1, coin by coin** (for the hypotheses that name coins; no coin is named in the code): on the portfolio at its
  accepted size, the deepest fall; each coin's share of its losses (the coin's part of the portfolio's daily return,
  summed over the fall's days, ÷ the portfolio's) and of its gross positions (the coin's |position| summed over the
  same days ÷ all coins').

## Expected outcomes (written before the runs)
| # | Proof | Fixed input | Expected |
|---|---|---|---|
| 1 | Today reproduced | the part at today's setting (whole history), v8, the live file's 24 coins | every coin factor, the default factor and the correlation factor equal the live file's `coin_scaling` (4 decimals, as written); the worst fall at the factors equals `sizing_source` (0.2138); `check.today_reproduced` true |
| 2 | The window filter is neutral at today's window | the part with the window = the records' first and last day | the same factors as 1, exactly |
| 3 | The Book at today's factors is today's Book | `Book.at_factors(live factors)` in the judge's frame, judge part from 2022 and from 2024 | every measure of the row equals the judge's row for none (`evaluate` on the Book), exactly |
| 4 | Nothing else moves | the judge's 6 validation changes (`reasoning/judge/validation/changes/*.json`), run before and after this branch's changes | the 6 result files identical byte for byte once the `seconds` are removed |
| 5 | The coin split of a fall is exact | the coins' parts of the daily return (the Book's own `daily`, one coin at a time) | they sum to the portfolio's daily return (largest gap below 1e-12) |
| 6 | Same spec, same file | the H006 spec run twice | identical result files but `seconds` |
| 7 | Tests | `helper/test_sizing.py`; the reasoning suites and `common/test_pinned.py` | all pass |

## The hypotheses replayed
**first_20261210_run H006** (plan `reasoning/plan_test/first_20261210_run/H006.json`): "the coin factors re-estimated
on a recent window: FIL, DOT, SHIB and GRT's share of the deepest fall's losses drops toward their share of positions
and the return per unit of fall rises". As assigned: the factors measured on **2022-01-01 to 2023-12-31** (band: 487,
730, 1095 days ending 2023-12-31), judged from 2024-01-01.
- **Difference from the plan, said:** the plan asks for factors re-estimated at every rebalance on a trailing window
  (rolling). The definition's part measures the factors on **one window** (`replay.md`: "the window they are measured
  on"); a rolling rule is not what `sizing.factors` does today, and building it would be a new rule, not a replay. So
  this replays a fixed recent window, as assigned. The plan's measures are reported (fall 1, the four coins' shares and
  their ratio, Calmar on all years and on the judge part, the worst fall at the factors, the return at the accepted
  fall), and the judge's verdict.
- **SHIB has no common record** (`coins_without_record` in the live file): its factor is the median of the others
  today and replayed; it moves only with that median.
- **Expected (the plan's E1/E2/E3, read on this replay):** supported when today's ratio (the four coins' share of fall
  1's losses ÷ their share of gross positions) is above 2 and, at every window of the band, the replayed ratio is at
  or below 2 and the judge-part Calmar is higher; rejected when today's ratio is at or below 2, or the ratio stays above
  2 at every window, or the judge-part Calmar is not higher at every window; open otherwise. The judge's verdict
  (`helps` when the return at the accepted fall is higher on all years and from 2024, at every window) is reported
  beside it.
- **My prior, before running:** I do not know. 2022-2023 holds the 2022 fall, when the newer altcoins swung hard; their
  factors may come out lower, which would cut their share; but the deepest fall (2025-07-22 to 2026-05-17 on today's
  factors) may be carried by the strategies, not the sizing.

**second_20261210_run H010** (status open, no plan): "the single scale fixed by one deepest fall … replaying the sizing
scaled per period (or on the band of the 5 deepest falls rather than one) raises the return per unit of swing from
2022". Not built (as assigned); how it would be replayed is below, under the findings.
