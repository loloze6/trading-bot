---
line: 7.g patterns
backtest: 058-03.b1.d2_calm-rise-longer-hold_1d
idea tested: 058-03.b1.d2_calm-rise-longer-hold
step 5: inconclusive
step 6: profitable enough
mode: one call
explorations: 2
cost: 0.3953 USD
---
## Findings
- **F1:** In rising calm grid cases, the closer the close stood to its 30-day high, the larger the excess return that followed, and this reading was stronger than the tested 20-day distance. The date-clustered slope t over 15 days was 3.17, 2.02 and 2.25 on the three grid offsets, against 2.47, 0.82 and 1.16 for the 20-day distance. Over 10 days it was 2.68, 2.24, 1.57 and 1.79. Over 15 days the 50-day-high terciles ran from -12.5 % (lowest third) to +16.9 % (highest third), t 2.71 on 45 cases. Nearness to the high in rising calm is already held on the map (034-01.b1, 035-01.b1, 058-02.b1.b2.b1.b2.b1), so it is not a discovery.
- **F2:** The idea itself carries almost no unusual move: +0.15 % per case over 15 days (t 0.09, 140 days), against a trade cost of 0.29 %. The book earns from the drift, a total move of +2.75 % per case, 9.6 times the cost. Its Sharpe of 1.82 beats holding by 0.76.
- **F3:** Among the book's trades, the lowest-forecast third netted +20.8 % per trade over 32 days on average, and the highest-forecast third +15.9 % over 17 days. The longer-held, lower-forecast entries earned more per trade.
- **F4:** In rising calm, a quieter last 20 days relative to the last 60 (the 20/60-day swing ratio) was followed by a larger excess rise. The slope t was negative on all 7 grid offsets at 10 and 15 days (-3.13, -0.82, -1.23 at 15 days; -0.87, -1.70, -1.17, -0.57 at 10 days). For the 10/40 ratio over 10 days the Spearman correlation was negative in every coin (BTC -0.34, ETH -0.36, XMR -0.50, n 27/22/8) and in both halves of the windows (-0.41, -0.25). The ratio is independent of nearness to the high (Spearman 0.03). It is still weak: its 10-day terciles are not monotonic (+6.8 %, -3.3 %, +2.6 %), and only one offset reaches |t| > 2.
- **F5:** In rising calm, Friday's next-day return was +1.33 % (n 136, t 2.95), against +0.47 % on Fridays outside the regime. This late-week gain is already held (045-01), so it is not a discovery.

## Ideas
- `058-03.b1.d2.g1_calm-rise-quieting-continuation` (from F4, F2): In a rising, calm market, the quieter a coin's daily swings have been over the last 20 days compared with the last 60 days, the more the coin rises over the next 15 days.

Explorations: `exploration/` (each round's function and its result). Ideas: `ideas/`.
