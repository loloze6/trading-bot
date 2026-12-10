# Replay, part step5: the held books' bars rebuilt (the proof, then the replay)

Why: `step5.md` replayed only 3 of the 15 held books, because git keeps no bars. Here the bars of the 15 held books of
v8 (`trading-bot/portfolios/v8_24coins/portfolio.json`) are rebuilt by running step 4 again, unchanged
(`04_backtest/helper/run_backtest.py`, today's code), on each book's own plan, with the record's coins, bar size and
folds (092-01.e1.e1.e1: its record's `data_use.json`, `--data-use`). The bars are written outside git
(`/home/user/step5_bars/<key>/<plan id>/`); none is committed. The step5 part reads them when told where
(`--bars-root DIR` or `REPLAY_STEP5_BARS`); a book without rebuilt bars is read as before.

## Expected outcomes (written before any backtest is run)
1. **Rebuilt:** 15 of 15 run to the end (the data files are in git; every coin and window of the record's run.md).
   I expect some books' windows to differ from the record where the data files were extended since (092-01: its
   record says BCH w7 "not fetched"; today it may run). I do not know how many.
2. **Proof (step 5 at today's setting: `make_verdict.py --measure` with the saved measure, every window, no model
   call):** a book reproduces when its status equals today's (its verdict folder's `result.json`). I expect most of
   the 15 to reproduce with the main measure equal to today's to 1e-9 (the same engine, the same data, the same
   config), and a few not, where the engine or step 4 changed since the record was made (e.g. the regime columns
   added 2026-11-30, the gap rule, the warm-up rule of topic 62). Guess: 11 to 15 reproduce. A book that does not
   reproduce is not replayed and is listed with the reason.
3. **Time:** the 15 backtests in about 1.5 hours on 4 cores (three hourly books dominate).
4. **H010** (chosen on 2022-01-01 to 2023-12-31, judged from 2024-01-01): `step5.md` found 2 of 3 held books fail on
   2022-2023 (092-01.e1.e1.e1, 074-01.b1.d2). The hypothesis predicts at least 3 of 15 fail. I do not know the count
   on the books that reproduce; I expect the judge's verdict to stay "helps" only if the leavers are weak on 2024+.
5. **H006** (2016-2021, judged from 2022-01-01; 2022 to the last day described): the hypothesis predicts at least 4
   of 15 confirmed on 2016-2021 and not on 2022 to the last day. I do not know the count. The fold records hold no
   window before 2018 (folds B and C are 2018-2021).

## What was found
(filled after the runs)
