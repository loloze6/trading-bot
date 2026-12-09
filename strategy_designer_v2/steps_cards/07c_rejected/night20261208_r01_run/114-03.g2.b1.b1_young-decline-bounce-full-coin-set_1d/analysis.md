---
line: 7.c no effect
backtest: 114-03.g2.b1.b1_young-decline-bounce-full-coin-set_1d
idea tested: 114-03.g2.b1.b1_young-decline-bounce-full-coin-set
step 5: no effect
step 6: not profitable enough
mode: one call
explorations: 2
cost: 0.4140 USD
---
## Findings
- **F1:** The tested effect is absent where the plan measured it: on the 10-day grid in the falling regime the coin's 10-day excess return averages +0.42 % (t 0.33, 158 cases), and +0.88 % over 20 days (t 0.43). The total 10-day move is +3.29 %, so the coin drifted up in its falling state rather than sliding.
- **F2:** Neither side of the brief's young-decline story shows. Young falling states (≤ 40 days) after a 10-day fall return -0.60 % over the next 10 days (t -0.21, 35 cases), so they do not keep sliding. After a 10-day rise they return +4.65 % (t 2.19, 30 cases) and +6.31 % over 20 days (t 2.12), so their bounces carry on.
- **F3:** Young falling states rose more than older ones. On a 5-day grid, falling states up to 40 days old return +4.29 % (after a fall) and +4.99 % (after a rise) of excess over 20 days, on 63 and 64 cases. States older than 40 days return -5.88 % and -9.09 % (20 and 19 cases). States aged 50 to 100 days return -15.7 % over 20 days after a fall (t -3.87, 6 cases) and -20.1 % after a rise (t -2.72, 7 cases).
- **F4:** The effect lives in the agitated half of the falling regime. Agitated falling bars return +3.80 % over 10 days (t 1.54) and +7.68 % over 20 days (t 2.25, 48 cases), against -0.87 % and -2.45 % on calm falling bars (90 cases). Young bounces in agitated falls return +7.25 % over 10 days (t 2.15) and +9.81 % over 20 days (t 2.66), on 13 cases over 7 days. In calm falls they return +3.13 % (t 0.84, 15 cases).
- **F5:** The result flips by year. Falling-regime excess over 10 days is -6.17 % in 2018 (t -2.95, 51 cases) and -1.16 % in 2019, against +7.97 % in 2020 (t 3.18) and +3.69 % in 2021 (t 1.48). The young-bounce gain rests mostly on 2021 (+7.55 %, t 3.80, 16 cases over only 7 days).
- **F6:** The grading on the past 10-day return is weak and not specific to young states. Among young cases, the top tercile of the past 10-day rise gives +4.36 % over 10 days (t 1.56) against -0.69 % for the bottom tercile, 21 to 22 cases each. The rank correlation of the past 10-day return with the next 10 days is 0.20 for young states and 0.14 for old ones on the 10-day grid; on the 5-day grid it is 0.06 for young and 0.31 for old.
- **F7:** The idea is too small to pay for its trades: its unusual move is +0.24 % per case (t 0.21, 94 days), 0.010 of a usual 14.5 % move. Its total move of +0.28 % is 0.9 times the 0.30 % cost of a trade. The book's Sharpe is -0.24, and it loses -2.01 bps a day on days in a position.

## Ideas
- `114-03.g2.b1.b1.c1_agitated-young-decline-bounce-persists` (from F2, F4, F6): In a falling, agitated market, the larger the coin's rise over the past 10 days and the fewer days since its falling state began, the larger its rise over the next 20 days.
- `114-03.g2.b1.b1.c2_young-declines-rebound-old-slide` (from F2, F3, F5): In a falling market, the fewer days since the coin's falling state began, the larger its rise over the next 20 days.

Explorations: `exploration/` (each round's function and its result). Ideas: `ideas/`.
