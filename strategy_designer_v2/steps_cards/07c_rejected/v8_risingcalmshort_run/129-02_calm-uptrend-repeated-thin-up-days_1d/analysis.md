---
line: 7.c no effect
backtest: 129-02_calm-uptrend-repeated-thin-up-days_1d
idea tested: 129-02_calm-uptrend-repeated-thin-up-days
step 5: no effect
step 6: not profitable enough
mode: one call
explorations: 3
cost: 0.5851 USD
---
## Findings
- **F1:** In rising calm markets the effect is there at the 1-day horizon, which the plan did not test: up days in the thinnest third of volume against the coin's 30-day average (mean log volume ratio -0.79) were followed by a next-day excess return of -0.76 % (t -2.23 with one day's cases summed; 150 cases on 112 days; total move -0.54 %). The middle third was followed by +0.01 % (t 0.03) and the heaviest third by +0.62 % (t 1.17).
- **F2:** The 1-day fall is graded by how thin the up day's volume was: the next-day excess return rises by 1.49 % per unit of log volume ratio among thin up days only (t 2.44, 256 cases) and by 0.82 % across all up days (t 2.40, 451 cases); by volume quintile the next-day excess goes -0.91 %, -0.33 %, +0.17 %, -0.00 %, +0.88 %.
- **F3:** At the plan's 5-day horizon the market did the opposite of the tested idea: after thin up days coins rose (excess +1.49 %, t 1.32, 51 cases; total +2.62 %). Heavy up days rose more (excess +5.72 %, t 1.84, 35 cases). By count of thin up days in the last 5 days the 5-day excess shows no grading: count 0 gave +1.28 %, 1 gave +0.05 %, 2 gave -0.35 %, 3+ gave +1.21 %. This is why the verdict found t +0.78 in the idea's direction on 477 cases.
- **F4:** The fade weakens and turns over as the horizon lengthens. The thinnest third's excess is -0.76 % at 1 day (t -2.23), -0.84 % at 2 days (t -1.08) and -1.17 % at 3 days (t -1.12, 51 cases). At 3 days the heaviest third is also negative (-0.81 %), so the volume contrast is mostly a next-day effect.
- **F5:** The theory says the effect is about volume, not size, and the data agree: thin up days were followed by next-day excess returns of -0.11 %, -0.71 % and -0.23 % for small, mid and big up days (about 85 cases each). Down days in the same regime were followed by +0.11 % (t 0.38, 469 cases).
- **F6:** The 1-day fade sits mostly in the later windows. The thinnest third in w10–w18 gave -0.92 % (t -2.20, 121 cases, 83 days) against -0.11 % (t -0.47, 29 cases) in w1–w9. By year it was -1.15 % in 2021 (t -2.30, 64 cases), against +0.10 % in 2016 and -0.05 % in 2020. By coin it was clearer on XRP (-1.26 %, 30 cases), ADA (-1.27 %, 16) and TRX (-0.46 %, 21), nil on BTC (-0.02 %, 116) and reversed on ZEC (+0.70 %, 26).
- **F7:** The size is borderline against cost. The next-day total move after the thinnest third, -0.54 %, is about 1.8 times the 0.30 % cost of one trade, but cases come once per day, so a daily-turnover short pays the cost on almost every case. The book also earns nothing from drift: in this regime the mean 5-day return was +1.49 %, against the short.

## Ideas
- `129-02.c1_thin-up-day-next-day-fade` (from F1, F2, F4, F5): In a rising calm market, an up day traded on volume lighter than the coin's 30-day average volume is followed by a fall over the next day, and the lighter that day's volume against its 30-day average, the larger the next day's fall.

Explorations: `exploration/` (each round's function and its result). Ideas: `ideas/`.
