---
line: 7.g patterns
backtest: 096-02.c1_shock-decline-over-weeks_1d
idea tested: 096-02.c1_shock-decline-over-weeks
step 5: no effect
step 6: not profitable enough
mode: one call
explorations: 2
cost: 0.4908 USD
---
## Findings
- **F1:** The tested shock (a fall of at least 2 usual moves closing in the lowest quarter of the day's range, in rising calm) shows no further decline: rechecked on all such days, the short-direction unusual move is -1.3 % at 1 day, -2.6 % at 3 days, -2.6 % at 5 days, +0.9 % at 10 days and +2.3 % at 20 days (10 cases; t between -1.4 and +0.4), matching step 5's -0.82 % (t -0.30, 39 cases, 32 days).
- **F2:** In rising calm, the ratio of the coin's 10-day daily-return swing to its 60-day swing ranks the next 10 days in the short direction (Spearman rho +0.34, 67 non-overlapping cases; +0.19 at 5 days, 137 cases); this matches the brief's mechanism of risk-sized holders cutting as the swing they measure grows. Most of the spread sits in the lowest fifth, where the coin rises 7.3 % more than its drift over 10 days (t -2.25 short), while the top fifth falls only 3.2 % more (t 0.98).
- **F3:** In rising calm, every day falling at least 1.5 usual moves, whatever its close, is followed by a short-direction unusual move of +3.3 % over 10 days (t 2.09, 38 cases) and +14.1 % over 20 days (t 3.90, 35 cases), after a small rebound over 1 to 5 days (-0.5 % to -0.4 %). These cases are taken on every qualifying day, not on the grid, so the t counts neighbouring days of one episode as separate evidence and overstates how sure the result is; the grid table by the day's fall does not rise steadily across its fifths at 20 days (lowest fifth -0.2 %, 9 cases).
- **F4:** Distance below the 20-day high in rising calm ranks the next 20 days: the coin is rising 11.7 % more than its drift within 1.7 % of the high (t -2.2 short, 8 cases) and falling 12.6 % more at 11-34 % below it (t 1.6, 9 cases). This repeats the nearness-to-high books the map already holds in rising calm on both sides (034-01, 058-02 family), so it is not a discovery.
- **F5:** No other angle stood out against the roughly 40 tables read (upper wick, close location, volume, run of up days, extension over the 50-day mean, range width, weekday). The only |t| near 3 was Friday's next-day rise (t -2.8 short), which is on the long side, outside this research.

## Ideas
- No ideas: every idea is a discovery

## Discoveries (off the brief's theme: each becomes a brief, `discoveries/`)
- `096-02.c1.g1_calm-uptrend-swing-expansion-fade` (from F2, F1): In a rising, calm market, the larger the coin's swing of daily returns over the past 10 days against its swing over the past 60 days, the more the coin falls over the next 10 days.
- `096-02.c1.g2_calm-uptrend-large-fall-weeks` (from F3, F1): In a rising, calm market, a one-day fall that is large against the coin's usual daily move over the past 30 days, wherever the day closes in its range, is followed by a further fall over the next 20 days, larger after larger falls.

Explorations: `exploration/` (each round's function and its result). Ideas: `ideas/`.
