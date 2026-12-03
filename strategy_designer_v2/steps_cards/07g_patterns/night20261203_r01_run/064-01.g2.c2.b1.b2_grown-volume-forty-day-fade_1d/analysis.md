---
line: 7.g patterns
backtest: 064-01.g2.c2.b1.b2_grown-volume-forty-day-fade_1d
idea tested: 064-01.g2.c2.b1.b2_grown-volume-forty-day-fade
step 5: not observable
step 6: not profitable enough
mode: one call
explorations: 2
cost: 0.3919 USD
---
## Findings
- **F1:** In rising agitated bars, the brief's own variable points the short way but is not reliable: the 30-day volume growth has a Spearman correlation with the coin's forward excess return of -0.14 at 5 days (t -1.58, 121 cases), -0.18 at 10 days (t -1.38, 58 cases) and -0.21 at 20 days (t -1.06, 26 cases), all under t 2.
- **F2:** The book lost most where it bet hardest: on rising agitated bars its largest shorts lost -0.446 % per bar (217 bars), the next quartile -0.368 % (215 bars), and its smallest shorts gained +0.009 % (214 bars), so size by volume growth carried losses, not gains.
- **F3:** The only feature that cleared t 2 is nearness to the 20-day high, and it is not specific to rising agitated: at 5 days its slope has a day-clustered t of 2.33 in rising agitated (231 cases on 134 days; lowest third -1.14 %, highest third +4.66 %), and at 10 days it is 1.69 there against 2.37 in rising calm (84 cases on 45 days). It is the same in both halves of the windows (IC 0.13 and 0.15), so it is the nearness-to-high effect already held in rising markets on both sides (034-01, 034-01.b1).
- **F4:** A widening of the 5-day range against its 60-day mean comes before smaller 10-day returns in rising agitated (slope t -1.79, 58 cases on 36 days; lowest third +13.4 %, highest third -3.7 %), but it rests mostly on windows w13-w18 (IC -0.37 against -0.08 in w1-w12) and is under t 2.
- **F5:** In rising agitated bars the next day's return after a Sunday is +1.63 % (194 days), against -0.21 % to +0.55 % on the other weekdays; this is a long pattern, outside this research's short side.
- **F6:** Rising agitated as a whole holds no edge for either side: the coin's mean excess return there is +0.18 % over 5 days (t 0.22, 274 cases) and +1.10 % over 10 days (t 0.59, 135 cases). By year, the 10-day return there goes from +8.8 % (2017, 32 cases) to -1.3 % (2020, 25 cases).

## Ideas
- No ideas: I looked at about 40 feature, horizon and regime combinations (the forecast's volume growth, recent return, nearness to the high, range and its widening, close position, volume spikes, upper wicks, weekdays, years, and the book's position size). No short-side pattern in rising agitated markets cleared t 2 apart from nearness to the high, which the map already holds and which is not specific to this regime. With that many angles, nothing stands out from chance.

Explorations: `exploration/` (each round's function and its result). Ideas: `ideas/`.
