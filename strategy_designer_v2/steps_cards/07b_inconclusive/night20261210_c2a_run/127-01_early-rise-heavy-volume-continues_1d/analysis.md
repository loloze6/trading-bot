---
line: 7.b inconclusive
backtest: 127-01_early-rise-heavy-volume-continues_1d
idea tested: 127-01_early-rise-heavy-volume-continues
step 5: inconclusive
step 6: profitable enough
mode: one call
explorations: 2
cost: 0.3812 USD
---
## Findings
- **F1:** The tested forecast's grading runs backwards. Among the forecast > 0 grid cells (272 cases, 132 days), the two lowest forecast quartiles earn a 5-day excess of +5.7 % (t 1.37) and +8.4 % (t 1.35), while the two highest earn +0.5 % (t 0.26) and +0.07 % (t 0.03). The forecast is mostly the close's nearness to its mean, correlating -0.71 with the stretch in 20-day swings, which is why step 5's supporting check failed (high minus low -2.3 %).
- **F2:** Heavy-volume rising days that close nearest their 20-day mean, the "early burst" the idea bets on, show no rise. The lowest stretch tercile has a 5-day excess of +0.3 % (t 0.15, 90 cases), -0.2 % at 3 days (t -0.27) and -1.6 % at 10 days (t -0.41). The whole positive main measure (+2.0 %, t 1.82) comes from elsewhere.
- **F3:** The rise after heavy volume grows with the stretch above the mean, the opposite of the brief's late-fade claim. By stretch tercile of heavy rising days, the 5-day excess is +0.3 %, +2.0 % and +8.9 % (t 0.15, 0.88, 1.51); the 3-day excess is -0.2 %, +2.4 % and +5.9 % (top tercile t 2.00, 85 days); the 10-day excess is -1.6 %, +3.7 % and +14.9 % (top t 1.78). The rank correlation of stretch with the excess is 0.21 at 10 days.
- **F4:** The stretched-burst effect is not one coin's outlier. Without DOGE, the top stretch tercile still earns +5.3 % over 5 days (median +3.0 %, t 1.65) against +0.3 % in the bottom tercile, and it is positive on all 9 coins with cases. It is concentrated in the strong-trend years, though: +12.4 % in 2017 and +14.8 % in 2021, against +0.2 % in 2020 and negative in 2016 and 2019 (few cases).
- **F5:** The result is small and noisy against this data, not absent. The unusual move per case is +0.97 % (t 1.69, 865 days), 0.061 of a usual 5-day move, and 3.0 times the 0.32 % cost of a trade. Within the stretched tercile, heavy days beat light days only modestly: +5.7 % (t 1.42, 153 cases) against +2.5 % (t 1.59, 102 cases).

## Ideas
- `127-01.b1_stretched-heavy-burst-continues` (from F1, F2, F3, F4, F5): In a rising market, a day traded on heavier volume than the coin's 30-day average that closes stretched far above its 20-day mean, measured in its 20-day swing, is followed by a further rise over the next 10 days. The further the close sits above that mean and the heavier the volume, the larger the rise.

Explorations: `exploration/` (each round's function and its result). Ideas: `ideas/`.
