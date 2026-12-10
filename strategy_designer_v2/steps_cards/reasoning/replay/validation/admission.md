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

## Found (2026-12-10; specs and results in `admission/`, each run through `replay.py SPEC --out ...`)
| # | Expected | Found | Held? |
|---|---|---|---|
| E0 | held only reproduces; built from does not | every spec: `today_reproduced` true on the 15 held (15 strategies, the live weights). Built from (122 candidates of v8): false, 16 chosen (028-04.b1 enters, 13 weights change, e.g. 077-01.b1 stays 0.3333, 001-01.a1.c1 0.0909 for 0.1) | yes |
| E1 | I did not know | step 6 on the whole **common** record: **7 of 15 fail** (074-01.b1.d2, 026-04.b2.d1.d2.d2, 031-01.g1.g1.g1.g3, 030-03.b1.b2.d1, 031-01.g1, 011-01.b2.b1.d1, 026-03.d3.d1.d1; by Sharpe minus holding's and/or Calmar). Step 6 admitted them on their research records, whose bars are not on this machine | answered: step 6 cannot be reproduced on the records here |
| E2 | H005: ≥ 3 removed; return at the accepted fall from 2024 higher | **9 of 15 removed** (001-01.a1.c1, 018-05.b1, 030-03.b1.b2.d1, 011-01.b2.b1.d1, 026-03.d3.d1.d1, 011-01.b2.b2.b1.d3.b1, 031-01.g1, 074-01.b1.d2, 077-01.b1; mostly Calmar under 0.75, five also the lowest Sharpe with a window left out); 6 stay, weights by rule 5 (026-04 0.5, the others 0.3333). Judge from 2024-01-01: return at the accepted fall **0.327 against 0.241**, all years **0.754 against 0.467**: **`helps`**. The fall that sets the size is smaller (0.173 against 0.214: size 1.158 against 0.936); the portfolio's own deepest fall from 2024 is deeper (23.0 % against 17.2 %) | prediction met; see the caveat below |
| E3 | H015: ≥ 3 removed | **15 of 15 removed**: over 2016-2021's up windows (12 of 18 windows up), holding the coins chains +117 % to +700,195 % on the strategies' days, the strategies −5 % to +6,285 % (001-01.a1.c1); every one is below its holding. The portfolio is empty. The frame then judged **today's portfolio against itself** (`does not help`, 0.4672 not above 0.4672): `replay.py`, `judge_rows`, takes `weights or w0`, so an empty portfolio becomes today's. The verdict is not a reading | prediction met; verdict void (a frame defect, below) |
| E4 | `no change`; the falls under 365 days | the 5 deepest falls of 2016-2021 hold **198 days**; 71 pairs tested, at most 197 days in common, so none reaches combine's 365: **`no change`**. 001-01.a1.c1 / 018-05.b1: correlation **0.39 on 191 fall days**, 0.52 on 3,555 days of their 4 shared boxes (today). 5 pairs pass 0.6 on the fall days (best 030-03.b1.b2.d1 / 031-01.g1.g1.g1.g3, 0.81 on 197 days) but none is comparable | yes. H004's E1 (above 0.6 inside the falls) is **not** supported for the pair: 0.39 |
| E5 | `LOSING_T` band: `no change` | the frame stops it (`chosen on the judge part`: rule 2's t reads the whole record). The part called directly (`losing_t.part.json`): −2.25, −2, −1.75 each keep the 15, weights unchanged | yes |
| E6 | the same file twice | h004_h008 run twice: identical but `seconds` | yes |

Seconds: h005 341, h015 223, h004_h008 155 (four specs in parallel); about 2 minutes of each is the built-from check
(rule 1's rows of 122 records, 82 s; rules 2 to 5, 39 s).
Tests: `helper/test_admission.py` 5 (4 on small inputs, 1 today reproduced on the records); with the reasoning layer
and `test_pinned.py`: 159 passed.

**Caveat on H005 (E2).** The replay removes a strategy when step 6 fails on 2022-2023, as the hypothesis says. Five of
the nine also fail step 6 on their whole common record (E1), so the period is not the only cause; the four that fail
on 2022-2023 only are 001-01.a1.c1, 018-05.b1, 011-01.b2.b2.b1.d3.b1, 077-01.b1 (three of the four the hypothesis
named; its fourth, 074-01.b1.d2, fails on both). A replay removing only those four is another rule, not run.

**Caveat on step 6 (E1, E2, E3).** Step 6 runs here on the common record (its chart files: days and trades as the
engine recorded them), never on the research record it judged; its regime days from `regime.with_columns`, as the box
reader reads them.

**After the proof (the designer's convention, 2026-12-10):** the part declares `SETTINGS` (8 names, each with its
kind) and refuses a name it does not declare and a setting that reads past `chosen_on`'s end (`check_spec`); rule 2's
and rule 4's thresholds read the whole common record, so they need `chosen_on` to reach the last day. The proof's
three hypothesis specs are taken (a test); their decisions do not depend on the check, so they were not rerun.
Tests: `test_admission.py` 8.

## Defects found (for the designer)
1. **The frame judges an empty portfolio as today's** (`replay.py`, `judge_rows`: `w = p.get("weights") or w0`).
   H015's 15 removals were judged as no change of weights. A portfolio with no strategy should be reported as such
   (no return to judge), not replaced by today's.
2. `replay.py`, `judge_from`: `pd.Timedelta(days=1)` raises a NumPy deprecation warning on every run (not wrong today).

## Open (for the operator)
- Built from or held only: the live file's inputs are on disk but today's rules no longer rebuild it from them (rule 2
  changed after it was built). A replay on held only cannot show an entry. Rebuilding v8 from its own rules would need
  the code of v8's commit; I recommend held only until the live portfolio is rebuilt by today's rules.
- Step 6 on the common records: 7 of the 15 held fail step 6 on their whole common record. Whether step 6 should be
  read on the common record (what the rules read) or the research bars kept for it is the operator's; until then a
  step 6 replay mixes the record and the setting (the caveat on H005).
- H015's bar as written (chained return against holding's on every up-window day, 2016-2021) removes every
  strategy: holding's +700,195 % is out of reach of any book at its own size. A bar on a measure that does not depend on
  the size (Sharpe in up windows, or the return per unit of exposure) is a different hypothesis, for the cycle.
