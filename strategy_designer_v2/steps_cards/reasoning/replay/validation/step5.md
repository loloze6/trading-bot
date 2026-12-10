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

## What was found (runs of 2026-12-10, files in `step5/`)
Three runs, each over the 122 books combine read for v8 ("built from"), 4 in parallel: `h010_2022_2023` (126 s),
`h006_2016_2021` (91 s), `from2022_to_last_day` (106 s, the part alone: a description, not judged).

### Expected outcome 1, today reproduced: **not met as written**
| Books (122) | Count |
|---|---|
| No bars and no chart file on this disk: not replayed | 60 (4 held: 077-01.b1, 067-02…, 001-01…, 018-05…) |
| Measure fails on the chart file (KeyError on a column it lacks: `volume`, `regime`) | 30 (4 held: 030-03…, 031-01.g1, 026-03…, 026-04…) |
| Runs, but **today not reproduced** (22 mismatch / not observable / inconclusive instead of confirmed) | 22 (4 held: 031-01.g1.g1.g1.g3, 031-01.g1.g1.g2.g1.d1, 032-01…, 011-01….b2.b1…d3) |
| **Today reproduced** (same status on every window): replayed | **10 (3 held: 092-01.e1.e1.e1, 074-01.b1.d2, 011-01….b1.d1)** |

- Why the 22 do not reproduce: their measures read columns the chart file does not keep (the engine's `regime`
  column, or a component such as `LHV`, `RAW`, `PPV`); without them the situation check finds no bar of the plan's
  situation (mismatch). This is the input the part rebuilds, not step 5: the check caught it, and none of the 22 is
  replayed. The check is therefore `today_reproduced: false` in the files (22 not reproduced), and every decision
  below is on the 10 books that did reproduce.
- The main measure of the 10 within 1e-4 of today's: **not met** for 3: 031-01.b1.e2 (not held) 8.7 %, 048-01 0.2 %,
  011-01….b1.d1 (held) 0.75 %, 031-01.b1.b2.b1 0.9 %; the other 6 within 2e-4. The chart file rounds forecasts to 2
  decimals and closes; the status is unchanged in all 10.
- Expected 9 held replayed: **3**. I had not foreseen the component columns.

### Expected outcome 2, speed: met (91 to 126 s per spec; tests 25 s).

### Expected outcome 3, H010 (step 5 on 2022-01-01 to 2023-12-31, judged from 2024-01-01)
| Held book (replayed) | Today (all windows) | 2016-2021 | 2022-2023 | 2022 to the last day |
|---|---|---|---|---|
| 092-01.e1.e1.e1 (4h, new data use) | confirmed (30 windows) | confirmed (18 w, t 2.14) | **inconclusive** (6 w, t 2.23) | inconclusive (12 w, t 2.24) |
| 074-01.b1.d2 (1d, folds) | confirmed (24 w) | confirmed (12 w, t 3.46) | **no effect** (6 w, t 0.52) | inconclusive (12 w, t 1.20) |
| 011-01….b1.d1 (1d, folds) | confirmed (24 w) | confirmed (12 w, t 3.50) | confirmed (6 w, t 2.39) | confirmed (12 w, t 4.18) |

- Read on 3 of the 15: **2 fail** on 2022-2023, and both pass on the pre-2022 control. E1 (at least 3 of 15 fail) and
  E2 (at most 1 fails) are not decided: E2 is already false (2 fail); E1 depends on the 12 not read. Its three named
  examples (001-01, 077-01, 018-05) are among the books with no data on this disk.
- The leaving: 092-01.e1.e1.e1 and 074-01.b1.d2; rule 5 reweights the 13 that stay (077-01.b1 0.333, 026-04 0.25,
  031-01.g1.g1.g1.g3 0.143, 067-02 0.125, the others 0.111).
- **The judge: helps.** Return at the accepted fall 0.4672 → 0.4822 (all years), 0.2409 → 0.2643 (judge part, from
  2024-01-01); Sharpe on the judge part 1.355 → 1.371; worst fall 17.2 % → 16.4 %; size 0.9355 → 0.9761.
- Not held, replayed (7): on 2022-2023, 4 no effect, 2 inconclusive, 1 not observable; none enters (all are confirmed
  today; a book not held is never added).
- Description, 2022 to the last day ("chosen on the judge part", not judged): the same two held books leave.

### Expected outcome 4, H006 (2016-01-01 to 2021-12-31, judged from 2022-01-01; 2022 to the last day described)
- Read on 3 of the 15: **2 confirmed on 2016-2021 and not on 2022 to the last day** (092-01.e1.e1.e1, 074-01.b1.d2);
  011-01….b1.d1 confirmed on both. E1 (at least 4) and E2 (at least 13 confirmed on 2022-2026) are not decided on 3.
- 2016-2021 alone: all 3 held stay confirmed: no held book leaves; the portfolio is today's. The frame then still
  judges it, because books not held changed (2 of the 7 not held: confirmed → inconclusive), and says
  "does not help" (0.4672 not above 0.4672): the portfolio did not change. See "For the designer".
- The old fold records hold no window before 2018 (folds B and C are 2018-2021); 092-01 (new data use) reads 2016-2021.

### Expected outcome 5, the judge: not met. Removing the two books that fail on 2022-2023 **helps** (both measures up).

## For the designer and the operator
1. **The bars are missing.** Only 10 of 122 books (3 of 15 held) can be replayed here: step 5 reads `bars.csv.gz`,
   which git does not keep; the committed chart file lacks the engine's columns most measures read. To replay the 12
   other held books, their records' bars are needed: on the disk where the runs happened, or by rerunning step 4 on
   the same configs (a backtest: the operator's decision; the replay itself never runs one).
2. **The rebuilt bars are the part's own choice**, proven per book by today reproduced: a book whose status does not
   reproduce is not replayed. If the operator prefers "the record's bars only", the part needs one line removed, and
   replays nothing on this disk.
3. **The frame and "no change"** (`replay.py`, `run`): "no change" is decided on every input's decision, not on the
   held books; when only books not held change, the portfolio is today's and the judge says "does not help"
   (H006 2016-2021). A rule "no change when no held book changes" would say what happened; not changed here (the
   frame is the designer's).
4. 22 books do not reproduce on the chart file (listed in each result's `check.not_replayed`).

## The designer's convention (2026-12-10, after the runs)
`SETTINGS` declared (`from`, `to`, kind none); an unknown name or a `to` after chosen_on's end is refused; the windows
read are inside both the setting and chosen_on. Proof: `h010_2022_2023.spec.json` rerun on the new code gives the same
file (inputs, check, by_setting, judge, verdict, decided_by equal; the seconds differ). Tests: 182 passed (reasoning +
common/test_pinned.py, with the designer's branch merged; 11 in test_step5.py: one per rule of the convention).
