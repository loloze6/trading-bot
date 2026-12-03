---
plan: 058-02.b1.g1.b2.b1_agitated-falling-selloffs-rebound_1d
idea: 058-02.b1.g1.b2.b1_agitated-falling-selloffs-rebound
fit: exact
status: confirmed
---
Situation check: 100 % of the active bars match the plan's situation and side
Regime check (code, the record's columns): 100 % of the active bars are in falling agitated (788 of 788; 90 % needed).
Evidence:
- Main measure: forecast-weighted mean excess next-day return of bars with forecast > 0: 0.00609943; t of the weighted mean, cases of one day pooled: 2.26518 (threshold: confirm: positive with t >= 2 and top-minus-bottom third > 0; reject: negative with t <= -2)
- Supporting check: top third minus bottom third by forecast, mean excess next-day return: 0.00334002, passed: True
- Counts: cases: 778, distinct days: 471
- Decided by: The weighted mean excess return is positive with t >= 2 and the top third beats the bottom third (confirm rule).
- Reading: The plan's situation is read as a down day (raw scaled return < 0) taken long; the t is the weighted mean over a day-clustered standard error (forecast-weighted deviations summed per day, with a G/(G-1) correction); thirds are by sorted forecast, split as evenly as possible, compared on unweighted mean excess return; the coin's mean daily return is over all its in-window daily returns; the plan's minimum of 100 cases on 60 days is applied as 'not observable'.
- Size: unusual move +0.53 % (t 1.89, the cases of one day together: 328 days) per case over 1 bars, 0.120 of the coin's usual move (4.73 %); normal drift in its direction +0.12 %, total +0.65 %; 516 cases
- Direction check on folds A, D (the years step 7 does not explore): agrees: main measure +0.003259 on the check folds against +0.006099 on every fold
Plan: `steps_cards/03_test_plan/replay_night8_choppycalm_run/plans/058-02.b1.g1.b2.b1_agitated-falling-selloffs-rebound_1d.md`
Record: `steps_cards/04_backtest/replay_night8_choppycalm_run/backtests/058-02.b1.g1.b2.b1_agitated-falling-selloffs-rebound_1d`
Measure: `measure.py`
