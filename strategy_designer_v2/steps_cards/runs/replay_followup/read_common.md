25 common records; engine and steps: 4.7 h in all, median 656 s
step 5 on the common data: {'confirmed': 11, 'inconclusive': 12, 'no effect': 2}
step 6 on the common data: {'profitable enough': 16, 'not profitable enough': 9}
confirmed and paying on the common data: 11
step 6 fails: {'sharpe_vs_hold_min': 4, 'calmar_min': 9, 'leave_one_window_out_sharpe_min': 4}

| Ideas naming | Confirmed and paying (part 2) | Step 5 confirmed, common data | Step 6 paying, common data | **Both** |
|---|---|---|---|---|
| all | 25 | 11 | 16 | **11** |
| calm | 1 | 0 | 1 | **0** |
| choppy agitated | 3 | 1 | 3 | **1** |
| choppy calm | 1 | 1 | 1 | **1** |
| falling | 2 | 0 | 0 | **0** |
| falling agitated | 2 | 0 | 0 | **0** |
| falling calm | 5 | 0 | 0 | **0** |
| rising | 6 | 6 | 6 | **6** |
| rising calm | 5 | 3 | 5 | **3** |

| Idea | Regime | Coins, coin-windows | Step 5 | Step 6 | Sharpe | Calmar |
|---|---|---|---|---|---|---|
| night7_rangefail 035-01.b1_calm-market-nearness-to-high_1d | calm | 23, 302 | inconclusive | profitable enough | 1.17 | 1.27 |
| night9_fallcalmwide 077-01.b1_choppy-agitated-width-graded-reboun | choppy agitated | 23, 302 | confirmed | profitable enough | 1.48 | 1.40 |
| night9_fallcalmwide 077-01_choppy-agitated-wide-low-close-rebound | choppy agitated | 23, 302 | inconclusive | profitable enough | 1.08 | 0.76 |
| night9_fallcalmwide 077-03.d1_choppy-agitated-low-close-rebound_1 | choppy agitated | 23, 302 | inconclusive | profitable enough | 1.26 | 1.03 |
| night9_chopmonth 067-02.b1.b1.d3_calm-choppy-month-rise-contin | choppy calm | 23, 302 | confirmed | profitable enough | 1.05 | 1.63 |
| night9_fallcalmfade 074-01.b1.d1.d1_run-break-fade-after-sharp-le | falling | 25, 398 | inconclusive | not profitable enough | 0.24 | 0.06 |
| night9_fallcalmfade 074-01.b1.d1.d2_depth-graded-run-break-fade_1 | falling | 25, 398 | inconclusive | not profitable enough | 0.12 | 0.01 |
| night7_steadydecline 041-03_agitated-fall-drop-vs-range-rebound_1d | falling agitated | 23, 302 | inconclusive | not profitable enough | 0.32 | 0.11 |
| night8_choppycalm 058-02.b1.g1.b2.b1_agitated-falling-selloffs- | falling agitated | 23, 302 | no effect | not profitable enough | 0.28 | 0.10 |
| night9_fallcalmfade 070-01.b1.b1.b1_deep-calm-decline-relief-fade | falling calm | 23, 302 | inconclusive | not profitable enough | 0.81 | 0.50 |
| night9_fallcalmfade 070-01.b1.b1_calm-decline-depth-fade_1d | falling calm | 23, 302 | inconclusive | not profitable enough | 0.39 | 0.16 |
| night9_fallcalmfade 070-01.g1.d1.b1_deep-slide-run-break-fade-mor | falling calm | 23, 302 | no effect | not profitable enough | 0.49 | 0.23 |
| night9_fallcalmfade 070-01.g1_calm-decline-long-run-break_1d | falling calm | 23, 302 | inconclusive | not profitable enough | 0.18 | 0.03 |
| night9_fallcalmfade 074-01.b1.g2_calm-downtrend-relief-fade_1d | falling calm | 23, 302 | inconclusive | not profitable enough | 0.18 | 0.03 |
| night7_panic 038-02_rising-market-range-scaled-continuatio | rising | 25, 398 | confirmed | profitable enough | 1.60 | 1.80 |
| night7_panic 045-01_rising-market-late-week-gain_1d | rising | 25, 398 | confirmed | profitable enough | 1.41 | 1.33 |
| night7_rangefail 034-01.b1_nearness-to-high-10-days_1d | rising | 25, 398 | confirmed | profitable enough | 1.51 | 1.01 |
| night7_rangefail 034-01.e1_rising-market-breakout-distance-con | rising | 25, 398 | confirmed | profitable enough | 1.42 | 0.88 |
| night7_rangefail 034-01_rising-nearness-to-high-rises_1d | rising | 25, 398 | confirmed | profitable enough | 1.68 | 1.30 |
| night7_rangefail 034-02_rising-break-swings-continues_1d | rising | 25, 398 | confirmed | profitable enough | 1.64 | 1.13 |
| night8_choppycalm 058-02.b1.b2.b1.b2.b1.b1_convex-range-edge-co | rising calm | 23, 302 | inconclusive | profitable enough | 1.53 | 2.02 |
| night8_choppycalm 058-02.b1.b2.b1.b2.b1_calm-rising-range-posit | rising calm | 23, 302 | inconclusive | profitable enough | 1.66 | 2.41 |
| night8_risingagitated 058-03.b1_calm-rise-continuation-all-coins_1d | rising calm | 23, 302 | confirmed | profitable enough | 1.70 | 2.43 |
| night8_risingagitated 058-03.e1_calm-rise-stretch-ten-days_1d | rising calm | 23, 302 | confirmed | profitable enough | 1.55 | 1.75 |
| night8_risingagitated 058-03_calm-rise-stretch-continuation_1d | rising calm | 23, 302 | confirmed | profitable enough | 1.70 | 2.43 |
