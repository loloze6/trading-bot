---
line: 7.e profitable but not proven
backtest: 063-01.d2.e1.e1.e1.e2_calm-two-week-rise-continues_1d
idea tested: 063-01.d2.e1.e1.e1.e2_calm-two-week-rise-continues
step 5: inconclusive
step 6: profitable enough
mode: one call
explorations: 2
cost: 0.4226 USD
---
## Findings
- **F1:** On the explore half's 547 rising-calm days the book averaged 40.1 bps a day, and 17.7 bps of that is the market's own rise (position × the coin's mean daily return over all windows), leaving 22.4 bps of timing; holding the same coins on the same days earned 40.0 bps (Sharpe 2.35 for the book against 1.90 for holding), so about half of the gain is the coin's drift inside a rising calm market.
- **F2:** The gain sits in one year: 2020 brings 2.77 of the book's 4.12 summed daily returns (67 %), mostly windows w14 (1.50) and w15 (1.34); in the top quartile of the swing-scaled 10-day rise, 2020 holds 27 of 40 grid cases (5-day excess +6.9 %), and outside 2020 the top quartile is +1.08 % with t 0.77 on 13 cases.
- **F3:** The effect is not linear but sits in the tail. The 5-day excess return is about zero across the lower three quartiles of the swing-scaled 10-day rise (−0.26 %, +0.21 %, +0.69 %) and jumps to +5.07 % (strength 0.37, t 1.95, 39 cases) in the top quartile; at 10 days the same quartiles give −1.44 %, −0.55 %, +0.81 % and +9.91 % (t 1.77, 20 cases). The plan's straight-line slope across all forecast-positive cases is therefore diluted (t 1.33).
- **F4:** Among the bars the book holds, the low half of positive forecasts loses against drift (5-day excess −1.60 %, t −1.17; 10-day −3.30 %), while the high half gains (5-day +5.18 %, t 2.29; 10-day +8.80 %, t 2.01). The book's timing comes from its largest positions only.
- **F5:** A shorter look-back captures the same tail at least as well. In the top quartile of the swing-scaled 5-day rise, the 5-day excess is +5.80 % (strength 0.43, t 2.18, 39 cases) and the 10-day excess is +10.0 % (t 1.80). A single day's swing-scaled rise gives top-quartile excesses of +5.00 % at 5 days (t 1.69) and +9.38 % at 10 days (t 1.78), with the 10-day Spearman at 0.22–0.28 across these signals.
- **F6:** Outside rising calm the tail is much weaker: the top quartile of the swing-scaled 10-day rise has a 5-day excess of +1.11 % against −0.68 % for the bottom quartile, on about 194 cases each, compared with +5.07 % against −0.26 % inside the regime. This is consistent with the effect living in calm uptrends, and the existing map already holds several rising-calm continuation books (058-03 family).

## Ideas
- `063-01.d2.e1.e1.e1.e2.e1_calm-rise-exceptional-burst-continues` (from F3, F4, F5, F6): In a rising, calm market, the further a coin's 5-day rise, measured in its usual 5-day swings, stands above the size of its usual 5-day rises, the larger its rise over the next 10 days beyond its normal drift.
- `063-01.d2.e1.e1.e1.e2.e2_calm-big-day-rise-continues` (from F5, F3, F6): In a rising, calm market, the larger a coin's one-day rise measured in its usual daily swing, the larger its rise over the next 10 days beyond its normal drift.

Explorations: `exploration/` (each round's function and its result). Ideas: `ideas/`.
