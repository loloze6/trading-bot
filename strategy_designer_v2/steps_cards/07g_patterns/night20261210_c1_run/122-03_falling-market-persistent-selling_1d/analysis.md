---
line: 7.g patterns
backtest: 122-03_falling-market-persistent-selling_1d
idea tested: 122-03_falling-market-persistent-selling
step 5: not observable
step 6: not profitable enough
mode: one call
explorations: 2
cost: 0.5744 USD
---
## Findings
- **F1:** The tested book never took a position, so the idea was never actually tested: on all 4,079 falling-regime bars of the explore windows the component's post-pipeline value is recorded but is never below 0 (0 of 4,079), and the forecast is nonzero on 0 of 12,682 bars. Step 6's zero Sharpe and zero trades come from a forecast that cannot go short, not from the market.
- **F2:** Recomputed from the closes, the idea's own situation shows no continuation. In the falling regime, the slope of the 10-day excess return (scaled by the coin's usual 10-day move) on the 20-day share of down days is +0.24 with t 0.29 (332 non-overlapping cases, 90 days). A positive slope means more down days are followed by slightly higher returns, the opposite of the idea.
- **F3:** The two calm and agitated halves of the falling regime split in opposite directions and neither can be told from 0. Falling calm has slope -0.63, t -0.83 (167 cases, 62 days). Falling agitated has slope +1.93, t 1.42 (78 cases, 27 days).
- **F4:** Grouped by down-day share, falling-regime cases do not fall more as selling grows more persistent. The quintile with the most down days (mean share 0.65) has a 10-day excess of -0.07 % (scaled -0.018). The quintile with the fewest (0.40) has -2.67 % (scaled -0.123), which runs against the idea.
- **F5:** The 20-day return in the falling regime does not carry forward either. Its slope has t -0.17 (332 cases, 90 days). The deepest quintile (20-day return -28 %) is followed by +3.9 % over 10 days (scaled excess +0.084), while the middle quintiles show -1.5 % and -1.0 %. That hints at a rebound after deep falls, which the map already holds in falling agitated (041-03, 034-01.b2.b1, 047-01.b1).
- **F6:** The only slope with |t| above 2 among the 36 I read (3 trends × 3 agitation groups × 2 measures, plus the trend-wide ones) is choppy agitated on the 20-day return: slope +0.54, t 2.30, 77 cases, 50 days. With that many angles read, one t of 2.3 is what chance gives and does not stand out.
- **F7:** By regime, the mean scaled 10-day excess is -0.070 after falling calm days (n 201) against +0.163 after falling agitated days (n 90). This repeats the known regime table (falling agitated followed by rises), which no idea here adds to and the map already holds.

## Ideas
- No ideas: The idea was never traded because its component never went below 0 (F1), and when recomputed from the closes neither the down-day share nor the 20-day return predicts further falls in the falling regime (F2–F5). The one slope past t 2 (F6) does not stand out against the 36 angles read, and the deep-fall rebound (F5, F7) is already held on the map in falling agitated. The test itself needs repairing (a down-day share that can produce a short) before the theme can be judged.

Explorations: `exploration/` (each round's function and its result). Ideas: `ideas/`.
