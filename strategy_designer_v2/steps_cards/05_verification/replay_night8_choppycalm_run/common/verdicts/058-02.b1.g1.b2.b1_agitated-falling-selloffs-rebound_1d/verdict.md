---
plan: 058-02.b1.g1.b2.b1_agitated-falling-selloffs-rebound_1d
idea: 058-02.b1.g1.b2.b1_agitated-falling-selloffs-rebound
fit: exact
status: no effect
---
Situation check: 100 % of the active bars match the plan's situation and side
Regime check (code, the record's columns): 100 % of the active bars are in falling agitated (2109 of 2109; 90 % needed).
Evidence:
- Main measure: forecast-weighted mean excess next-day return of bars with forecast > 0: 0.00261149; t of the weighted mean, cases of one day pooled: 0.9945 (threshold: confirm: positive with t >= 2 and top-minus-bottom third > 0; reject: negative with t <= -2)
- Supporting check: top third minus bottom third by forecast, mean excess next-day return: 0.0010774, passed: True
- Counts: cases: 2080, distinct days: 727
- Decided by: The t lies between -2 and 2, which the plan calls inconclusive. No effect (common/verdicts.md): t in the idea's direction +0.995 (below 1), 2080 cases (30 needed).
- Reading: The plan's situation is read as a down day (raw scaled return < 0) taken long; the t is the weighted mean over a day-clustered standard error (forecast-weighted deviations summed per day, with a G/(G-1) correction); thirds are by sorted forecast, split as evenly as possible, compared on unweighted mean excess return; the coin's mean daily return is over all its in-window daily returns; the plan's minimum of 100 cases on 60 days is applied as 'not observable'.
- Size: unusual move +0.15 % (t 0.58, the cases of one day together: 530 days) per case over 1 bars, 0.032 of the coin's usual move (4.82 %); normal drift in its direction +0.08 %, total +0.23 %; 1365 cases
- Effect check (common/verdicts.md): no effect: t in the idea's direction +0.995 (below 1), 2080 cases (30 needed)
Plan: `steps_cards/03_test_plan/replay_night8_choppycalm_run/plans/058-02.b1.g1.b2.b1_agitated-falling-selloffs-rebound_1d.md`
Record: `steps_cards/04_backtest/replay_night8_choppycalm_run/common/backtests/058-02.b1.g1.b2.b1_agitated-falling-selloffs-rebound_1d`
Measure: `measure.py`
