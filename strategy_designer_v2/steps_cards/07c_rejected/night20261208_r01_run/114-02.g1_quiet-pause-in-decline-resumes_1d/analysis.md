---
line: 7.c no effect
backtest: 114-02.g1_quiet-pause-in-decline-resumes_1d
idea tested: 114-02.g1_quiet-pause-in-decline-resumes
step 5: no effect
step 6: not profitable enough
mode: one call
explorations: 3
cost: 0.5963 USD
---
## Findings
- **F1:** The quiet-week short reversed rather than worked: inside the falling regime, the 20-day return in excess of the coin's normal drift fell by 7.8 % for each standard deviation of a wider 5-day closing range in usual daily moves (t -4.78 with the cases of a day taken together, 115 cases on 32 days, Spearman rho -0.28), so the quietest weeks were followed by the largest rises, not the next leg down.
- **F2:** This rebound after a quiet week is strongest in falling calm, with a 20-day slope of -8.8 % per standard deviation (t -5.95, 69 cases, 24 days) and a 10-day slope of -2.4 % (t -2.26, 144 cases, 50 days); in falling agitated the 20-day slope is -4.5 % (t -2.59, 22 cases on only 7 days).
- **F3:** The plan's 10-day horizon caught little of the move: the slope was -1.6 % at 10 days (t -1.30, 263 cases) and -1.6 % at 5 days (t -1.69, 534 cases), against -7.8 % at 20 days, which matches the plan's own result (slope t -2.07, reject rule met) pointing the other way.
- **F4:** The rebound after a quiet week is not stable over time: its 20-day slope is -7.9 % in windows w1 to w12 (t -3.72, 77 cases) but only -1.7 % in w13 to w18 (t -0.27, 38 cases); by year, the 10-day excess return of all falling-regime cases runs from -5.1 % in 2018 (t -2.82, 112 cases) to +6.8 % in 2020 (t 3.32, 51 cases).
- **F5:** The brief's own effect is absent and leans the other way: in falling states whose start is seen, the first 40 days are followed by a 20-day excess return of +0.4 % (t 0.10, 65 cases), while days 60 to 90 are followed by -10.7 % (t -2.12, 25 cases) and days 90 to 150 by -12.7 % (t -2.73, 5 cases); but the overall age slope is weak (-3.7 % per standard deviation, t -1.14, 64 cases; Spearman rho -0.15, p 0.09).
- **F6:** Young declines rebound when agitated: in the first 60 days of a falling state, falling agitated cases gain +12.4 % in excess over 20 days (t 1.84, 33 cases on 10 days), while falling calm cases lose -5.8 % (t -1.64, 46 cases); over all ages, falling agitated gains +3.6 % over 10 days (t 2.03, 74 cases) and falling calm loses -2.2 % (t -1.89, 175 cases).
- **F7:** The tested idea is too small to pay, and its book lost money: the unusual move was +0.65 % per case over 10 days (t 0.95, 607 days), 0.029 of a usual move, against a 0.30 % cost per trade, and the always-short book returned a Sharpe of -0.46 and -24.6 % a year, because the coins' normal drift rose +1.29 % per 10 days against the short.

## Ideas
- `114-02.g1.c1_quiet-pause-rebounds-calm-decline` (from F1, F2, F3, F4): In a falling calm market, the smaller the coin's closing range over the past 5 days compared with its usual daily move over the past 30 days, the larger its rise over the next 20 days: a quiet pause inside a calm decline is followed by a rebound, not the next leg down.
- `114-02.g1.c2_aging-decline-keeps-sliding` (from F5, F6): In a falling market, the more days since the coin entered the falling state, the larger its fall over the next 20 days: older declines keep sliding while young ones do not.

Explorations: `exploration/` (each round's function and its result). Ideas: `ideas/`.
