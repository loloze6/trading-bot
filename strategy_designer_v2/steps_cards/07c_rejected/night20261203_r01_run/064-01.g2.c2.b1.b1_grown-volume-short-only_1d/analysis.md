---
line: 7.c no effect
backtest: 064-01.g2.c2.b1.b1_grown-volume-short-only_1d
idea tested: 064-01.g2.c2.b1.b1_grown-volume-short-only
step 5: no effect
step 6: not profitable enough
mode: one call
explorations: 3
cost: 0.5438 USD
---
## Findings
- **F1:** In rising agitated markets the coins kept rising, whatever their volume did. On the non-overlapping grid, the mean excess return over the coin's normal drift was +2.5 % over 5 days (t 1.93, 121 cases) and +11.4 % over 20 days (t 1.48, 26 cases), and only 27 % to 35 % of cases ended lower. Step 5 put the normal drift against the short at -3.70 % per 20 days, and the book lost 42.5 % a year.
- **F2:** Grown volume was not followed by a fall, so the tested short points the wrong way. The grown-volume tercile still beat drift, by +1.6 % over 5 days (t 0.79, 40 cases) and +3.3 % over 20 days (t 0.22, 8 cases). The shrunk tercile rose most, by +5.5 % over 5 days (t 2.04, 41 cases) and +22.0 % over 20 days (t 1.29, 9 cases). The Spearman correlation between volume growth and excess return was -0.14 to -0.21 (p ≥ 0.12), which is the brief's original long reading, not a short.
- **F3:** Grown volume was followed by a fall only when the coin had also fallen over the past 10 days.
- **F4:** The fall is graded along each of its two elements, but the evidence is thin.
- **F5:** The pocket of grown volume plus a falling 10-day return did not hold everywhere.
- **F6:** The tested idea's unusual move was -0.43 % per 20 days against a trade cost of 0.29 %, and it was the wrong sign. The pocket's total move of about -2.3 % per 5 days is about 8 times the cost, so a short there could pay if it is confirmed.

## Ideas
- `064-01.g2.c2.b1.b1.c1_grown-volume-after-pullback` (from F2, F3, F4, F5, F6): In a rising, agitated market, the more a coin's total volume over the last 30 days has grown against the 30 days before, the more it falls over the next 5 days, only while the coin's 10-day return is negative.
- `064-01.g2.c2.b1.b1.c2_crowded-coin-s-pullback-extends` (from F3, F4, F6): In a rising, agitated market, when a coin's total volume over the last 30 days has grown against the 30 days before, the more the coin has fallen over the last 10 days, the more it falls over the next 5 days.

Explorations: `exploration/` (each round's function and its result). Ideas: `ideas/`.
