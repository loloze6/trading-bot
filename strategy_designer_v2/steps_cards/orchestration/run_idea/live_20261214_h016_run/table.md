# Run table (run_idea)

One row per idea run; every status is read from the step's own result file. Each step call: `journal.jsonl`; each helper's output: `logs/`.

| Idea | Parent | Step 3 | Step 5 | Step 6 | Unseen dates | Step 7: ideas proposed | USD | Minutes |
|---|---|---|---|---|---|---|---|---|
| 061-01_choppy-agitated-high-close-fade | - | plan | no effect (-0.27) | not profitable enough (failed: Sharpe, Sharpe minus holding's Sharpe, Lowest Sharpe, one window left out, Calmar) | - | 7.c: 061-01.c1_high-close-fades-next-day, 061-01.c2_wide-high-close-day-fades, 061-01.c3_up-day-high-close-reverses | 2.08 | 11.5 |
| 132-01_sharp-rally-fades-in-range | - | plan | inconclusive (+1.04) | not profitable enough (failed: Sharpe minus holding's Sharpe, Lowest Sharpe, one window left out, Calmar) | - | 7.b: 132-01.b1_sharp-rally-fade-more-coins, 132-01.b2_heavy-volume-rally-fades-five-days | 0.89 | 11.5 |
| 132-02_heavy-volume-rally-fades-more | - | plan | inconclusive (+1.04) | not profitable enough (failed: Sharpe, Sharpe minus holding's Sharpe, Lowest Sharpe, one window left out, Calmar) | - | 7.b: no ideas: The theme's effect is not in the data. Sharp rallies in choppy agitated markets do not fade at any horizon consistently (F2, F3) and lean toward further rises (F4). Heavier volume does not make the fade larger (F1, F5). No coin, period or side carries a clear effect to narrow to (F6). With the volume grading going the wrong way, more data would not turn this into a confirmation.; 7.g: 132-02.g1_heavy-volume-rally-next-day-fade | 1.35 | 12.9 |
| 039-02.d3_choppy-market-high-close-giveback | 039-02_agitated-high-close-next-day-giveback | plan | inconclusive (+1.71) | not profitable enough (failed: Sharpe, Sharpe minus holding's Sharpe, Lowest Sharpe, one window left out, Calmar) | - | 7.b: 039-02.d3.b1_choppy-high-close-giveback-more-coins | 0.65 | 11.0 |
| 032-02.b1_choppy-agitated-weekly-rise-fades | 032-02_choppy-agitated-weekly-fall-reverts | plan | no effect (-1.57) | not profitable enough (failed: Sharpe, Sharpe minus holding's Sharpe, Lowest Sharpe, one window left out, Calmar) | - | 7.c: no ideas: In choppy agitated markets a coin's rise over the past days was followed by no fall at any horizon from 1 to 14 days (F1, F3, F4), and if anything by a further rise (F2, F4, F5); the giving back appears only in falling agitated markets (F6), which is off the theme. The theme's effect is not in the data, and no short-side pattern in this regime (F7) is strong enough to act on. | 0.66 | 10.9 |
| 132-01.b1_sharp-rally-fade-more-coins | 132-01_sharp-rally-fades-in-range | plan | inconclusive (+1.04) | not profitable enough (failed: Sharpe, Sharpe minus holding's Sharpe, Lowest Sharpe, one window left out, Calmar) | - | 7.b: 132-01.b1.b1_sharp-rally-fade-all-coins | 0.57 | 11.2 |
| 132-01.b2_heavy-volume-rally-fades-five-days | 132-01_sharp-rally-fades-in-range | plan | inconclusive (+1.32) | not profitable enough (failed: Sharpe minus holding's Sharpe, Lowest Sharpe, one window left out, Calmar) | - | 7.b: 132-01.b2.b1_covering-fade-wider-coin-set; 7.g: no ideas: Across about 20 angles on the choppy agitated bars, nothing stands out on the short side: the rally fade and its volume grading point the brief's way at t near 1 (F1, F2), and the only patterns with t above 2 are rises that favour longs, which the regime map already holds (F3, F4). | 1.17 | 12.8 |
| 076-01_choppy-agitated-high-close-fade | - | plan | inconclusive (+1.28) | not profitable enough (failed: Sharpe, Sharpe minus holding's Sharpe, Lowest Sharpe, one window left out, Calmar) | - | 7.b: 076-01.b1_high-close-fade-all-coins; 7.g: no ideas: Across about fifteen angles on 600 choppy agitated coin-days, no short-side pattern stands out from chance (best t about 1.8, on the extreme high close, which only restates the tested idea's inconclusive effect), and the one clear effect, the low-close rebound, is a long bet the map already holds. | 1.11 | 12.1 |
| 037-01.b1.b1_agitated-chop-falls-continue | 037-01.b1_choppy-extended-fall-continues | plan | no effect (-0.38) | not profitable enough (failed: Sharpe, Sharpe minus holding's Sharpe, Lowest Sharpe, one window left out, Calmar) | - | 7.c: no ideas: the theme's effect is not in the data. In choppy agitated markets, multi-day falls were followed by flat to slightly higher prices, and the grading pointed the other way (F2, F3). The only pockets that fell were not graded and were unstable (F4, F5), so nothing on the short side here is something a trader could act on.; 7.g: no ideas: Across 11 measures (the fall in swing units over 1, 3, 5 and 10 days, the 20- and 60-day range position, the close within the day's range, the upper shadow, the volume surge, the volatility ratio, and the distance to the 20-day high), 3 horizons, the years, the weekdays and the book's trades, no pattern in choppy agitated markets supports a short position beyond chance. The few slopes with a t near 2 point to rises, rest on 34 to 95 cases, and are about what 33 tests would produce by chance. | 1.10 | 11.8 |
| 039-02.d3.b1_choppy-high-close-giveback-more-coins | 039-02.d3_choppy-market-high-close-giveback | plan | inconclusive (+1.71) | not profitable enough (failed: Sharpe, Sharpe minus holding's Sharpe, Lowest Sharpe, one window left out, Calmar) | - | 7.b: 039-02.d3.b1.b1_wide-day-high-close-next-day-giveback; 7.g: 039-02.d3.b1.g1_choppy-agitated-pinned-high-close, 039-02.d3.b1.g2_stretched-rise-high-close-fade | 1.16 | 12.8 |

## Consumption
10 ideas, 10.74 USD, 118.5 minutes in all.

| Step | USD | Minutes |
|---|---|---|
| step3_plan | 2.17 | 4.2 |
| step4_backtest | 0.00 | 92.4 |
| step5_verdict | 2.09 | 6.9 |
| step6_check | 0.00 | 0.4 |
| chart_files | 0.00 | 0.2 |
| step7_7.g | 2.27 | 4.7 |
| step7_7.a | 0.00 | 0.1 |
| step7_7.d | 0.00 | 0.1 |
| step7_7.b | 2.82 | 6.5 |
| step7_7.e | 0.00 | 0.1 |
| step7_7.c | 1.38 | 2.9 |
