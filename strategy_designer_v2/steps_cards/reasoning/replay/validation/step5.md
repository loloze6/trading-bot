# Replay, part step5: the proof

Part: `helper/parts/step5.py` (step 5's verdict path, run again on the windows a setting names; no model call).

## The state found before building (measured, 2026-12-10)
| What | Count |
|---|---|
| Books combine read when v8 was built (`orchestration/combine/portfolios/v8/boxes.csv`) | 122, all confirmed today; 15 held |
| Each with a verdict folder naming its plan and record, plan config and saved `measure.py` on disk | 122 of 122 |
| With the record's bars (`<coin>/w*/bars.csv.gz`, what step 5 reads) on this disk | **0 of 122** (git does not keep them) |
| With the record's committed chart file (`chart_bars.csv.gz`: coin, window, timestamp, close, forecast, position, value) | 62 of 122; **11 of the 15 held** |
| Held with neither (cannot be replayed on this disk) | 4: 077-01.b1, 067-02.b1.b1.d3, 001-01.a1…, 018-05.b1… |

**How the part reads a record (the inputs, not the step):** step 5's own `make_verdict.py` runs unchanged (`--measure`,
the saved function, no model call) on a copy of the record that holds only the windows inside the setting. When a
record's bars are not on disk, each window's bars are rebuilt from the record's committed chart file (the same rows,
fewer columns). Whether that is faithful is proven per book by "today reproduced": a book whose verdict on every
window does not equal today's is not replayed, and the result says why.

## Expected outcomes (written before any run)
1. **Today reproduced.** Every book that can be rebuilt and whose measure runs on the chart file's columns gives
   today's status exactly with every window read; the measure's main value within 1e-4 (relative) of today's (the
   chart file rounds closes and forecasts). Expected: of the 11 held with a chart file, the 2 whose measure reads
   `volume` (026-04…, 030-03…) cannot run (no such column) and are reported "not replayed"; **9 held replayed**. For
   the 62 built-from books with a chart file, I do not know how many run.
2. **Speed.** One spec (today + one setting, every built-from book with a chart file, 4 in parallel) under 15 minutes.
3. **H010** (first_20261210_run): step 5 on the windows from 2022-01-01 to 2023-12-31 (chosen_on the same, judge part
   from 2024-01-01). The hypothesis predicts at least 3 of the 15 fail; three of its named examples (001-01, 077-01,
   018-05) cannot be replayed here, so the count is read on the replayed held books only, and E1/E2/E3 are said on
   those. I do not know the count. Description (not judged, "chosen on the judge part"): 2022-01-01 to the last day.
4. **H006** (second_20261210_run): 2016-01-01 to 2021-12-31 (judged from 2022-01-01) and 2022-01-01 to the last day
   (described only). The hypothesis predicts at least 4 of the 15 confirmed on the first and not on the second.
   I do not know the count; the old fold records hold no 2016-2017 window (folds B and C are 2018-2021), so their
   first part is 2018-2021.
5. **The judge**: when a held book leaves, the portfolio's rule 5 reweights those that stay; I expect fewer books to
   lower the return at the accepted fall on the judge part ("does not help"), but do not know.

## What was found
(after the runs)
