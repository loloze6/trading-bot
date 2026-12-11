---
line: 7.e profitable but not proven
backtest: 122-02_heavy-volume-multiday-rise-continues_1d
idea tested: 122-02_heavy-volume-multiday-rise-continues
step 5: no effect
step 6: profitable enough
mode: one call
explorations: 2
cost: 0.6491 USD
---
## Findings
- **F1:** The book's gain is mostly the market's rise and one window, not volume timing. On rising days it earns a mean 10.11 bps a day: 4.60 bps from the coins' own drift and 5.93 bps from timing. Window w16 alone gives 2.25 of the roughly 3.52 summed daily return, and without w16 the book's Sharpe falls from 1.375 to 1.191, against 1.357 for holding the same coins.
- **F2:** Coin by coin, the gain is narrow. ETH (sum 1.50), DOGE (0.99, 36.2 bps a day), XMR (0.79) and LTC (0.62) carry it, while ATOM (-0.24), ZEC (-0.28) and ALGO (-0.09) lose.
- **F3:** Inside the rising market, the volume grading the idea names is not there. Among 5-day rises, excess 5-day return regressed on the 5-vs-30-day log volume ratio has t 0.47 (346 cases), and t -0.24 over 10 days. By volume quartile the 5-day excess returns are -1.10 %, +2.86 %, +5.59 % and +4.25 %: only the thinnest quarter stalls, and the heaviest does not lead.
- **F4:** What separates good cases from bad in the rising market is the 5-day rise itself. Cases after a 5-day rise have a 5-day excess of +2.87 % (t 2.01, n 346), against -1.03 % after a 5-day fall (n 301); Welch t is about 2.4. By quartile of the 5-day return the excess rises steadily: -2.11 %, +0.04 %, +1.77 %, +4.39 %. This yes/no gate is what the book's config uses.
- **F5:** The grading by the 5-day rise is weak and does not hold up across years. Regressed on the swing-scaled 5-day return, the slope's t is 1.40, and only 0.97 with cases of one day taken together (186 days). Its sign flips by year (2016 t -2.74, 2019 t -1.35, 2021 t +1.00). It is strongest in rising calm, with t 1.87 over 10 days (147 cases), where the book also earns most per day (15.27 bps against 5.38 in agitated days).
- **F6:** The strongest volume pattern in the data is outside the brief's regime. In choppy agitated markets, after a 5-day fall, heavier 5-day volume against the prior 30 days is followed by a larger 5-day excess return: slope 0.121, t 4.98, 60 cases. No other regime shows a slope above |t| 1.9.

## Ideas
- `122-02.e1_rising-market-swing-scaled-continuation` (from F1, F3, F4, F5): In a rising market, the larger a coin's 5-day rise measured against its own usual daily swing, the larger its rise over the next 5 days.

## Discoveries (off the brief's theme: each becomes a brief, `discoveries/`)
- `122-02.e2_choppy-agitated-capitulation-rebound` (from F6, F3): In a choppy, agitated market, after a coin has fallen over the last 5 days, the heavier its volume over those 5 days against its own average of the prior 30 days, the larger its rise over the next 5 days.

Explorations: `exploration/` (each round's function and its result). Ideas: `ideas/`.
