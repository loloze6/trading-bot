# The part `admission`: its proof

(Part of `reasoning/replay/` (card `../card.md`, definition `common/replay.md`); module `../helper/parts/admission.py`,
tests `../helper/test_admission.py`. Written 2026-12-10, before the proof runs; the findings are added below it.)

## What runs again
- **Rules 1 to 5:** `update.select` (rule 1's rows by `update.cells`, rules 2, 4, 5 by `combine.choose`, rule 4 by
  `combine.related_on` on the common records), called as it is. A threshold (`LOSING_T`, `RELATED`) is set on
  combine's module for the call and given back.
- **Step 6's bar:** `check_profitability.check` with `rule.yaml`, called as it is. Its input: research records keep
  no bars on this machine (only summaries), so step 6 reads the strategy's **common record** (the record the rules
  read), its chart files written in step 6's layout; a period cuts that input (days and trades) before step 6 runs.
- **An added bar** (H015) filters the inputs before `update.select` runs; it is measured by step 6's own `load`.
- **Rule 4 on other days** (H004, H008): `combine.choose` takes rule 4's test as an argument (`related`); the replay
  passes combine's own measure (`coin_day_regimes`, `shared_days_correlation`) on the days of the falls, with
  combine's own bars (`MIN_DAYS` 365, `RELATED` 0.6). So combine's functions do take the days.

## Seen while building (before the proof; said so it is not read as a prediction)
- **Built from does not reproduce today.** The live file (v8, 15 strategies) was built on 2026-12-02 from 122
  candidates with rule 2 = "its return above 0 in each box" (v8's `rules`). Today's code has rule 2 = "t above -2"
  (topic 63, 2026-12-06), and rule 1's rows of the same 122 records differ today from v8's `boxes.csv` in 4 places
  (`in_boxes`) and in 75 returns. Today's code on the 122 gives 16 (the 15 + 028-04.b1, admitted by the t rule);
  with `LOSING_T` 0 (closest to v8's rule) 13. Neither equals the live file.
- **Held only reproduces today:** today's code on the 15 held gives the 15 and the live file's weights exactly.
- So every replay below runs on **held only** (`"inputs": "held only"`): it can show who leaves or is reweighted,
  never who enters. The operator decides whether that is enough (Open, below).

## Expected outcomes (written before the proof)
| # | Replay (spec) | Expected |
|---|---|---|
| E0 | every spec at today's setting | `check.today_reproduced` true (held only); `check.built_from.today_reproduced` false, its differences listed (028-04.b1 enters, weights change) |
| E1 | step 6 on its whole common record, the 15 held | I do not know: step 6 admitted them on their research records, never on the common records; each one that fails here is listed (it shows the record, not the period, removes it) |
| E2 | H005: step 6's bar on 2022-01-01 to 2023-12-31, chosen_on that period, judged from 2024-01-01 | the hypothesis's prediction: at least 3 of the 15 removed, the return at the accepted fall from 2024 higher; I expect at least 3 removed (two-year cuts are short, Calmar 0.75 is a high bar on a falling 2022) and do not know the judge's verdict |
| E3 | H015: the added bar, up windows before 2022, chosen_on 2016-01-01 to 2021-12-31, judged from 2022-01-01 | the hypothesis's prediction: at least 3 removed; I expect it to remove most strategies that hold a regime (flat on most of an up window's days, against holding every one of those days in its regime) and do not know the verdict |
| E4 | H004 / H008: rule 4 on the days of the live portfolio's 5 deepest falls of 2016-2021 | the falls hold fewer than 365 days, so with combine's own MIN_DAYS no pair can be the same bet: `no change`; the pair 001-01.a1.c1 / 018-05.b1: its correlation on those days reported beside today's (on its shared boxes' days) |
| E5 | rule 2's threshold, `LOSING_T` -2 with its band (-2.25, -2, -1.75) | on held only, a looser bar cannot add; a stricter one removes a held strategy only if one of its boxes has t between -2 and -1.75: I expect `no change` |
| E6 | the same spec twice | the same file (but `seconds`) |

## Found
(to be added after the proof runs)

## Open (for the operator)
- Built from or held only: the live file's inputs are on disk but today's rules no longer rebuild it from them (rule 2
  changed after it was built). A replay on held only cannot show an entry. Rebuilding v8 from its own rules would need
  the code of v8's commit; I recommend held only until the live portfolio is rebuilt by today's rules.
