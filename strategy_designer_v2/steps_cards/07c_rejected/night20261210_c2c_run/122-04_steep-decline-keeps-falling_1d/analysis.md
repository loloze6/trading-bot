---
line: 7.c no effect
backtest: 122-04_steep-decline-keeps-falling_1d
idea tested: 122-04_steep-decline-keeps-falling
step 5: no effect
step 6: not profitable enough
mode: one call
explorations: 2
cost: 0.3753 USD
---
## Findings
- **F1:** In falling agitated bars, the coins rose rather than fell at every horizon on the non-overlapping grid. The mean return above the coin's normal drift was +0.43 % over 1 day (t 1.96, 363 cases), +1.29 % over 3 days (t 2.30, 120), +3.63 % over 7 days (t 2.29, 53) and +7.83 % over 14 days (t 1.99, 24). Over 7 days 68 % of cases ended higher, which is the opposite of the brief's spread-out decline.
- **F2:** The brief's shape is not there either. On the 7-day grid the next day rose +1.53 % on average (t 2.97), and days 2 to 7 added another +4.60 % (t 2.72). So the several days after the first day continue the rise instead of turning it into a decline.
- **F3:** A deeper 20-day fall is not followed by more decline. The 7-day excess by 20-day-return quintile, from the deepest fall to the largest rise, was +1.5 %, +4.2 %, +5.0 %, -1.2 % and +11.6 % (about 10 cases each). The slope of the 7-day excess on the 20-day return was +0.08 (t 0.96, 49 cases). This agrees with the plan's slope t of -1.01 and its weighted short-side check of -1.58 %.
- **F4:** The only short-side trace is in the coin's last 5 days. The slope of the 7-day excess on the 5-day return was +0.36 (t 1.82, 52 cases). The quartile with the deepest 5-day fall (mean -6.5 %) was the only one with a negative 7-day excess, -2.5 % (13 cases), against +8.6 %, +3.4 % and +7.9 % for the other three. Over 3 days the same deepest quartile was flat (+0.09 %, 28 cases) against +1.5 % to +2.2 %. Over 1 day the slope was flat (t -0.12, 358 cases).
- **F5:** The rise after falling agitated bars is not carried by one coin or one year. The 7-day excess was positive on all four coins with regime cases in the explore half: ATOM +8.9 % (8), BTC +2.4 % (22), XMR +4.5 % (10) and ZEC +4.2 % (9). It was positive in 2018, 2020 and 2021 and about zero in 2019 (-0.2 %, 10). The whole 7-day sample is only 53 cases.
- **F6:** The size cannot pay a short in this form. Per case the unusual move was -0.16 % (t -0.19, 164 days) and the total move -0.94 %, which is -3.0 times the 0.31 % cost of a trade. The book's Sharpe was -0.90 and its yearly return -22.8 %.

## Ideas
- `122-04.c1_five-day-fall-keeps-falling` (from F4, F3, F1): In a falling, agitated market, the larger a coin's fall over its last 5 days, the lower its return over the next 7 days, because a fresh short burst of selling inside a falling regime keeps underwater holders selling into the following week.

Explorations: `exploration/` (each round's function and its result). Ideas: `ideas/`.
