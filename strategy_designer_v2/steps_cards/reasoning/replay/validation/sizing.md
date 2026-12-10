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

## What was found (2026-12-10, after the runs)
Files: `sizing/H006_spec.json` (the spec), `sizing/H006_result.json` (`replay.py`'s result), `sizing/proof.py` and
`sizing/proof.json` (today's deepest fall coin by coin at the live factors; the H006 readings),
`sizing/judge_unchanged.json` (proof 4). The H006 replay takes **33 s**; the whole proof about 3 minutes.

### The proof
| # | Proof | Expected | Found | Held |
|---|---|---|---|---|
| 1 | Today reproduced | the live file's factors, exactly | the 24 coin factors, the default (1.2816) and the correlation factor (1.5633) equal the file's; the worst fall at the factors 0.2138 = `sizing_source`; `check.today_reproduced: true`; today's window 2016-01-01 to 2026-08-31 | yes |
| 2 | The filter neutral at today's window | the same factors | the same (`the_filter_at_today_s_window_is_neutral: true`) | yes |
| 3 | The Book at today's factors | every measure equal | every measure equal, multipliers identical, worst fall 0.2138 = 0.2138, from 2022 and from 2024, **except one, now named**: `factors_fall_judge` (shown only, never decides): the Book measures the factors again on the judge part's days (0.2291 from 2022), `at_factors` keeps the given factors (0.2138). For a sizing replay the factors are what is replayed, so they are kept; the test checks the rest and this one difference | yes, with one difference named |
| 4 | Nothing else moves | the judge's 6 files identical but `seconds` | 6 of 6 identical: the only differing lines are timing lines (load, none, settings, total). Verdicts unchanged (5 does not help, `remove_018-05` helps) | yes |
| 5 | The coin split of a fall is exact | gap below 1e-12 | largest gap 2.1e-17 | yes |
| 6 | Same spec, same file | identical but `seconds` | identical | yes |
| 7 | Tests | all pass | `helper/test_sizing.py` 6 passed (24 s); `pytest reasoning common/test_pinned.py`: **160 passed, 0 failed** (44 s) | yes |

### H006 (first_20261210_run): the factors measured on 2022-2023, judged from 2024-01-01
**The factors** (today = the whole history; three windows ending 2023-12-31). The four coins H006 names, and the
coins that moved most:
| Coin | today | 487 days (2022-09-01 on) | 730 days (2022-01-01 on) | 1095 days (2021-01-01 on) |
|---|---|---|---|---|
| FIL | 1.2409 | 1.1310 | 1.2593 | 1.3464 |
| DOT | 1.2816 | 1.2127 | 1.3857 | 1.4237 |
| SHIB (no record: the median) | 1.2816 | 1.2296 | 1.2847 | 1.2904 |
| GRT | 1.4307 | 1.3267 | 1.4641 | 1.5565 |
| XRP | 0.9512 | 1.4810 | 1.5441 | 1.2249 |
| DOGE | 0.7729 | 0.5387 | 0.6419 | 0.6367 |
| BCH | 1.0851 | 0.7597 | 0.8863 | 0.9405 |
| CRV | 1.2352 | 1.5643 | 1.6111 | 1.5902 |
| correlation factor | 1.5633 | 1.6544 | 1.6757 | 1.6907 |
(All 24 coins: `H006_result.json`, `by_setting.*.decisions`. LDO (1.2847) and NEAR (1.2567) are the same at every
window: their records up to 2023 all lie inside the shortest window. XLM, SOL, UNI, LINK and SHIB have no record, today
and replayed: the window's median.)

**Fall 1** (the deepest, at the accepted size): 2025-07-22 to 2026-05-17 in every replay; depth 17.2 % today, 17.0 to
17.2 % replayed.
| | today | 487 | 730 | 1095 |
|---|---|---|---|---|
| The four coins' share of fall 1's losses | 41.3 % | 40.1 % | 41.1 % | 43.2 % |
| Their share of gross positions over fall 1 | 14.6 % | 14.1 % | 14.5 % | 15.3 % |
| **Ratio** | **2.82** | **2.85** | **2.83** | **2.84** |
| Worst fall at the factors | 0.2138 | 0.2184 | 0.2406 | 0.2391 |
| Size (0.40 ÷ (2 × that fall)) | 0.9355 | 0.9158 | 0.8313 | 0.8365 |
| Calmar, all years | 2.711 | 2.855 | 2.907 | 2.855 |
| Calmar, from 2024 | 1.397 | 1.497 | 1.466 | 1.450 |
| **Return at the accepted fall, all years** | **46.7 %** | **48.8 %** | **49.3 %** | **48.0 %** |
| **Return at the accepted fall, from 2024** | **24.1 %** | **25.7 %** | **25.3 %** | **24.9 %** |
| Judge | | helps | helps | helps |

**Reading.**
- **H006 by its plan's rule: rejected** (E2, ii). Its premise holds (today's ratio 2.82, above 2), but the ratio stays
  above 2 at every window (2.83 to 2.85): the four coins' factors barely move on 2022-2023 (FIL 1.13 to 1.35 against
  1.24), so their excess loss in fall 1 is not a sizing error of their factors. (The plan's Calmar test, read from
  2024 since the window is 2022-2023, rises at every window; it does not save E1, which needs the ratio too.)
- **The judge: helps** at every window: the return at the accepted fall is higher on all years (+1.3 to +2.6 points)
  and from 2024 (+0.8 to +1.6 points). The gain does not come from the four coins: it comes from other coins'
  factors (XRP up, from 0.95 to 1.22-1.54; DOGE and BCH down; CRV up) and a higher correlation factor (1.65 to 1.69
  against 1.56). The judge part is 2024-01-01 to 2026-08-31 (32 months, one window); the window was chosen by the
  assignment, not fitted.
- **What it does not show:** that recent factors help in general (one window; a rolling re-estimate, as the plan
  wrote, is a new rule, not run); which coin's factor carries the gain (not split).

## Differences from the plan, and what is not built
- **Rolling factors (H006's plan):** not built. `sizing.factors` measures factors once on a history; re-estimating them
  at every rebalance on the trailing N days is a new rule, which rule 1 of the card does not allow a replay to write.
  A fixed recent window (as assigned) was replayed.
- **second_20261210_run H010 (open, no plan): how it would be replayed.** H010 says the single scale (the max drawdown
  factor) set by one deepest fall holds the portfolio back, and proposes the scale "per period" or "on the band of the
  5 deepest falls". Neither is a setting of today's function: `sizing.factors` sets the size from the one worst fall at
  the factors over the history it is given. (a) The scale measured on a window (e.g. from 2022) **is** a setting this
  part can take (the same window filter), but the judge's frame sets the size again from the whole history's worst
  fall, so the replay would show only the factors' effect, not the size's; judging a size rule needs the frame to keep
  the replayed size, a change to the judge (the operator's). (b) A scale that changes per period (each year from the
  falls known before it) or from the 5 deepest falls is a new rule: rule 1 stops it. (c) **A single scale cannot move
  H010's measure:** the return per unit of swing (a Sharpe) does not change when every position is multiplied by one
  number (outside rounding to Kraken's units), so any single-scale variant meets H010's if_false by construction; only a
  scale that varies in time can tell its two outcomes apart. So H010 needs the operator: either a rule that varies the
  scale in time is accepted as a new rule to replay (written as a change, `change.md`, kind modify), or the hypothesis
  is restated.

## The designer's convention (2026-12-10, after the first push)
- `parts/sizing.py` declares `SETTINGS` (`from`, `to`, `days`); `replay()` refuses any other name, and any window of
  the band that does not lie inside `chosen_on` (test `test_the_spec_is_refused_outside_settings_or_chosen_on`).
- So the H006 spec's `chosen_on` is now **2021-01-01 to 2023-12-31**: the band's longest window (1095 days) starts
  2021-01-01. The judge part is unchanged (from 2024-01-01). Rerun: the result file differs only in `chosen_on` and
  `seconds`; `proof.json` is unchanged. Tests: **161 passed, 0 failed**.
- A rolling window: not a setting of `sizing.py`'s functions (`factors` measures once on the history it is given), so
  the part keeps the fixed window `{from, to}`.
