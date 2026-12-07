---
line: 7.b inconclusive
backtest: 110-02.e2_decisive-new-high-short-follow_1d
idea tested: 110-02.e2_decisive-new-high-short-follow
step 5: inconclusive
step 6: not profitable enough
mode: one call
explorations: 2
cost: 0.5449 USD
---
## Findings
- **F1:** The test's main result is on the side the idea predicts: a mean excess 10-day return of +8.46 % with t 2.59 over 78 cases on 69 days. My own reading agrees: taking the first bar with a positive forecast in each 10-day grid cell, the excess return is +8.7 % at 5 days (t 3.26, 60 cases), +9.5 % at 10 days (t 2.93, 59 cases) and +16.5 % at 20 days (t 2.81, 53 cases).
- **F2:** The idea's grading shows when cases are ranked by the raw distance of the close above the prior 90-day high. The top third returns +20.7 % over 10 days (t 3.09, 21 cases), the middle third +4.0 % (18 cases) and the bottom third +2.6 % (20 cases), with a Spearman of 0.28. At 20 days the order is the same: +22.8 % against +20.3 % against +6.4 %.
- **F3:** The supporting check failed (upper minus lower forecast half -6.17 %) because of how the forecast was built and the bets chosen, not because the idea's grading is absent. The forecast is that distance standardised against its own past 90 values. On my first-bar-per-cell cases its terciles still rise (+4.8 %, +7.3 %, +15.8 % over 10 days), but less sharply than the raw distance (Spearman 0.17 against 0.28). Step 5's cases, which require a forecast rise of 2 points, reverse the halves.
- **F4:** The test has few cases per coin, which leaves a median split fragile. 59 cases (my reading) come from 6 coins, with BTC at 23 cases (+4.5 %, t 1.82) and ETH at 18 (+16.1 %, t 2.48), while BCH (3 cases), LTC (4) and XRP (5) are too thin to read. The 2021 cases are negative (-2.1 %, 8 cases), and so is window w18 (-6.8 %, t -1.87, 7 cases).
- **F5:** The brief's own grading, by how long the old peak stood, does not show in these cases. The Spearman of the 10-day excess return is -0.08 with the age of the prior high and -0.04 with the days since price was last that high. The age terciles are not ordered (+6.7 %, +15.3 %, +6.3 % over 10 days).
- **F6:** 47 % of the cases close back below the cleared 90-day high within the next 10 days. The extension above the high is therefore close to a coin flip on its path, even though the mean outcome is strongly positive.

## Ideas
- `110-02.e2.b1_decisive-new-high-more-coins` (from F1, F2, F3, F4): In a rising, calm market, a daily close above the highest close of the past 90 days rises over the next 10 days. The rise is larger the further the close sits above that earlier high.

Explorations: `exploration/` (each round's function and its result). Ideas: `ideas/`.
