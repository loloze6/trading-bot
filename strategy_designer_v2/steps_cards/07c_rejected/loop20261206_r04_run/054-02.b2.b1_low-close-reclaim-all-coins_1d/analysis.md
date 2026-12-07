---
line: 7.c no effect
backtest: 054-02.b2.b1_low-close-reclaim-all-coins_1d
idea tested: 054-02.b2.b1_low-close-reclaim-all-coins
step 5: no effect
step 6: not profitable enough
mode: one call
explorations: 2
cost: 0.4228 USD
---
## Findings
- **F1:** In the explore half the situation almost never occurs. Of 413 falling-agitated coin-days with 30 days of history, only 4 were reclaimed 30-day-low pierces (3 distinct days, on BTC, LTC and ZEC). The engine went long on just 6 of 7,796 bars, so the "no effect" verdict rests mostly on the check half (step 5: 41 cases, 31 days, weighted t +0.20).
- **F2:** The rebound, where it exists, is no larger than an ordinary day in the same market. Step 5 gives the cases an unusual 5-day move of +2.11 % (t 0.91, 34 days, 49 cases). Every falling-agitated day on the non-overlapping 5-day grid earned +1.59 % (t 1.11, 103 cases, 49 days), or +2.48 % on the round-1 grid (82 cases, t 1.41). By the brief's own test, the reclaim adds nothing over "an ordinary day in the same market".
- **F3:** The plan's grading points the wrong way. Step 5's supporting check, high-forecast cases (close low in range) minus low-forecast cases, is -5.12 % over 5 days. On all falling-agitated grid days, a close in the top third of the day's range was followed by +3.55 % unusual over 5 days (t 1.29, 34 cases). The middle third gave -0.25 % (t -0.16, 35 cases) and the bottom third +1.50 % (t 0.60, 34 cases).
- **F4:** Among the 4 explore-half pierces, a weaker day did better, not a stronger one. The day's return ranks at Spearman -1.0 against the 5-day unusual move. The two down-day pierces gave +17.6 % and +16.5 %; the up-day pierces (BTC) gave +5.2 %. With 4 cases this cannot be told from noise, and it conflicts with F3.
- **F5:** The market's drift in falling-agitated windows was mildly upward rather than falling. The 5-day unusual move was positive in 2018, 2019, 2020 and 2021 (+6.9 %, +0.6 %, +1.2 %, +1.8 %), though negative in windows w11 (-7.3 %, 3 cases) and w14 (-2.0 %, 17 cases). So "keep falling" is not what the market did either; the moves are just noise around a small positive drift.
- **F6:** Cost is not what makes the book fail. The total move per case, +2.50 %, is 8.5 times the 0.29 % trade cost. The book loses (Sharpe -0.02, -0.52 bps per day in a position) because the move is not reliable (t 0.91) and is badly graded (F3).

## Ideas
- `054-02.b2.b1.c1_high-close-reclaim-rebound` (from F3, F2, F6): In a falling, agitated market, when a coin's day trades below its lowest price of the past 30 days but closes back above that low, it rises over the next 5 days, and the rise is larger the higher the close sits within the day's range.

Explorations: `exploration/` (each round's function and its result). Ideas: `ideas/`.
