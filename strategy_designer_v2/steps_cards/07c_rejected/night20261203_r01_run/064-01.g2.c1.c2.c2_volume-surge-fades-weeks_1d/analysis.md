---
line: 7.c no effect
backtest: 064-01.g2.c1.c2.c2_volume-surge-fades-weeks_1d
idea tested: 064-01.g2.c1.c2.c2_volume-surge-fades-weeks
step 5: no effect
step 6: not profitable enough
mode: one call
explorations: 2
cost: 0.4165 USD
---
## Findings
- **F1:** In rising agitated markets the coins kept rising whatever their volume did, so a short lost money. The mean raw 20-day forward return on the grid was +17.6 % (26 cases), and +8.0 % over 10 days (58 cases). Even the top tercile of 30-day volume growth rose +5.9 % over 10 days and +21.8 % over 20 days on all bars, with only 35 % and 17 % of cases falling. This is why the book lost (Sharpe -0.73, -43 % a year).
- **F2:** The raw 30-day volume change, read as a level, does point the idea's way against the coin's drift. Its Spearman with the excess forward return was negative on every grid offset: -0.085 at 5 days (5 of 5 offsets negative, about 121 cases), -0.17 at 10 days (10 of 10, about 56 cases) and -0.20 at 20 days (19 of 20, about 23 cases).
- **F3:** The tested forecast is that change standardised over its own past 60 values, and it carried almost none of this. Its mean rho was -0.055 at 10 days (7 of 10 offsets negative) and -0.013 at 20 days (11 of 20). So the test measured the volume change against its own recent history, not the volume growth the idea names.
- **F4:** Volume growth hurt most where a crowd had already chased the price up. Among rising agitated bars with an above-median 30-day return, the next 10 days returned +4.3 % with high volume growth against +19.3 % with low (158 and 122 bars), and 41 % against 27 % of cases fell. Among bars with a below-median 30-day return, the gap was small (+5.9 % against +4.5 %).
- **F5:** The relation does not hold everywhere. By coin, the all-bar rho of volume change with the 10-day return was -0.69 for XRP, -0.56 for XMR and -0.10 for ETH, but +0.22 for BTC (270 bars) and +0.03 for ZEC. By year it was -0.43 in 2021 (266 bars) and -0.22 in 2020, but +0.27 in 2017 (158 bars).
- **F6:** A short-term volume surge worked the opposite way to the monthly one. The last 7 days' volume against the 30 days before had a positive rho with the excess return: +0.08 at 5 days (all 5 offsets positive), +0.13 at 10 days (all 10 positive) and +0.16 at 20 days (18 of 20 positive). So a week of shrinking volume was followed by a smaller rise than usual.

## Ideas
- `064-01.g2.c1.c2.c2.c1_volume-growth-fades-ten-days` (from F2, F3, F5): In a rising, agitated market, the larger a coin's 30-day total volume has grown against the 30 days before, the lower its return over the next 10 days.
- `064-01.g2.c1.c2.c2.c2_chased-rise-volume-surge-fades` (from F4, F2, F1): In a rising, agitated market, after a coin has risen over its past 30 days, the larger its 30-day total volume has grown against the 30 days before, the lower its return over the next 10 days.
- `064-01.g2.c1.c2.c2.c3_weekly-volume-dry-up-lags` (from F6, F1): In a rising, agitated market, the more a coin's volume over the last 7 days has shrunk against its 30 days before, the lower its return over the next 20 days.

Explorations: `exploration/` (each round's function and its result). Ideas: `ideas/`.
