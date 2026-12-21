---
line: 7.g patterns
backtest: 135-02.b1_two-day-rise-reversal-more-coins_1d
idea tested: 135-02.b1_two-day-rise-reversal-more-coins
step 5: confirmed
step 6: not profitable enough
mode: one call
explorations: 2
cost: 0.4497 USD
---
## Findings
- **F1:** On every weekday except Saturday, a coin's next-day return falls as its day's move grows, both measured in its own 30-day daily standard deviations: slope −0.067, t −3.61, over 4,064 coin-days. On Saturdays the slope is +0.031 (t 0.72, 675 coin-days).
- **F2:** Saturday is the weekday the coins rise most. The mean over coins per day is +0.93 % (t 3.28, 310 days), against +0.28 % to +0.58 % on the other days and −0.16 % on Thursday. Saturday minus the other days is +0.68 % (Welch t 2.17). It is positive in each year 2016 to 2021 (+0.28 % to +2.1 %). It is strongest after a falling agitated close (+1.21 %, t 4.11, 52 days) and after a rising agitated close (+1.28 %, t 2.23, 170 days).
- **F3:** The tested reversal is mostly on rises. In choppy agitated, a scaled two-day rise predicts a lower 5-day excess return (slope −0.046, t −2.18, 49 cases) and 10-day excess return (slope −0.026, t −1.49, 26 cases). Yet rises are followed by a mean 10-day excess of +0.08 % (t 0.03, 26 cases). Two-day falls are followed by +14.1 % (t 1.49, 13 cases), and the lowest fifth by +28 % (t 2.15, 8 cases): too few cases to count.
- **F4:** The book lost on every reading: Sharpe −0.82, yearly return −77.6 %, all 113 trades short with mean net −25.9 %. The idea's size is below the cost: per case, the total move is +0.21 % against a cost of 0.31 %, because the coins' drift runs against the short (−0.95 % per case). The smallest-forecast quartile of trades lost the most (−60.5 % mean, entry forecast −8.1).
- **F5:** In rising calm, a larger scaled 20-day rise is followed by a larger 10-day excess return (slope +0.017, t 2.91, 53 cases). A larger scaled 5-day rise is followed by a larger 5-day excess return (t 3.21, 104 cases). This is the calm rise continuation the regime map already holds with 27 strategies, so it is not a discovery.
- **F6:** In falling calm, the scaled two-day move continues over 5 days: slope +0.012, t 2.72, 204 cases. It points the same way in both halves of the windows (t 1.93 and 1.41) and on LTC and XMR (t 2.36 and 2.44). It comes from falls (t 1.56, 122 cases), not rises (t 0.08). It is close to the calm decline continuation shorts the map already holds (070-01 family), so it is not a discovery.

## Ideas
- No ideas: every idea is a discovery

## Discoveries (off the brief's theme: each becomes a brief, `discoveries/`)
- `135-02.b1.g1_one-day-overshoot-reverses` (from F1, F4): The larger a coin's one-day move is against its usual daily move over the past month, the larger its move the opposite way over the next day: a sharp up day is followed by a fall, a sharp down day by a rise.
- `135-02.b1.g2_weekend-rise-repeats` (from F2): The larger a coin's gain over its last four Saturdays is against its usual daily move over the past month, the larger its rise over the next Saturday.

Explorations: `exploration/` (each round's function and its result). Ideas: `ideas/`.
