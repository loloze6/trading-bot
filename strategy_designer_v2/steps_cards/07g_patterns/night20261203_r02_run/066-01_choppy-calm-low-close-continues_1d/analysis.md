---
line: 7.g patterns
backtest: 066-01_choppy-calm-low-close-continues_1d
idea tested: 066-01_choppy-calm-low-close-continues
step 5: no effect
step 6: not profitable enough
mode: one call
explorations: 2
cost: 0.4065 USD
---
## Findings
- **F1:** In choppy calm bars, the coin falls more than its normal drift whatever the close location. The mean excess is -0.467 % over the next day (t -2.02, 487 cases), -1.14 % over 3 days (t -1.73, 164) and -2.43 % over 5 days (t -2.24, 97). In choppy agitated bars the sign flips: +0.47 % over 1 day (t 1.25, 426) and +1.07 % over 5 days (86). The fall in choppy calm shows in every year from 2016 to 2021 and on all four coins (BTC -0.39 %, LTC -0.47 %, XMR -0.43 %, ADA -1.10 % a day).
- **F2:** Inside choppy calm, close location is graded against the tested idea. The Spearman correlation between close location (1 = close at the day's low) and the next-day excess return is +0.111 (p 0.014, 486 cases). Closes in the top fifth of the day's range are followed by -1.37 % (t -2.06, 98 cases) and closes in the bottom fifth by -0.50 % (t -0.89, 97). The verdict's own split agrees: closes nearest the low minus closes nearest the high gave +0.38 % (Welch t 1.71).
- **F3:** The upper-wick reading points the same way. Choppy-calm days with the smallest upper wick (closes pinned at the high) are followed by -0.51 % the next day (t -1.08, 98 cases). Days with the largest upper wick are followed by +0.16 % (t 0.42, 97).
- **F4:** Over 5 days, inside choppy calm, the fall is graded by how far the close sits below its 20-day high, with three groups of 31, 30 and 31 cases:
- **F5:** The book lost on these signals, as the size measures show. The book's Sharpe was -0.81, against -0.79 relative to holding, and the per-case total move was -0.25 %, against a cost of 0.34 % per trade. The short was sized largest on low closes, which F2 shows are the weakest falls, and that undid the regime's own downward drift (F1).

## Ideas
- No ideas: every idea is a discovery

## Discoveries (off the brief's theme: each becomes a brief, `discoveries/`)
- `066-01.g1_choppy-calm-high-close-fade` (from F2, F3, F1): In a choppy calm market, the higher a coin closes within its day's range, the larger its fall over the next day.
- `066-01.g2_choppy-calm-slide-continues` (from F4, F1): In a choppy calm market, the further a coin closes below its highest close of the last 20 days, the larger its fall over the next 5 days.

Explorations: `exploration/` (each round's function and its result). Ideas: `ideas/`.
