---
line: 7.b inconclusive
backtest: 132-01.b2_heavy-volume-rally-fades-five-days_1d
idea tested: 132-01.b2_heavy-volume-rally-fades-five-days
step 5: inconclusive
step 6: not profitable enough
mode: one call
explorations: 2
cost: 0.4208 USD
---
## Findings
- **F1:** The tested result points the way the idea predicts but falls short of the bar: the unusual move per case is +2.14 % over 5 days, with t 1.32 (1.36 in the size reading) on 51 cases over 45 distinct days, 0.176 of the coin's usual move; the total move of +1.30 % is 4.2 times the 0.31 % cost of a trade.
- **F2:** The test is starved of cases, not of effect: the choppy agitated regime covers only 6 % of the coins' days, and the explore half has 603 regime coin-days on just 6 coins (LTC 191, ZEC 182, BTC 110, ETH 86, ATOM 19, DOGE 15); that gives 21 sharp-rally signal bars, 18 of them at least 5 days apart, and only 4 on the plan's 5-day grid.
- **F3:** In the explore half the fade appears in most periods but is too noisy for so few cases: the 17 spaced signals give an unusual 5-day move of +2.70 % (t 0.97, 59 % positive) and a 1-day move of +1.82 % (t 1.77); it is positive in 2017 (+4.66 %), 2019 (+6.52 %) and 2020 (+3.27 %) and slightly negative in 2021 (−1.08 %); by coin, ZEC gives +8.16 % (t 2.13, 5 cases), LTC +2.89 % (7 cases) and ETH −6.65 % (3 cases).
- **F4:** The fade is specific to the brief's regime: days at 2 or more swings up are followed by an unusual 5-day short-side move of +2.47 % (t 0.98, 20 cases) in choppy agitated markets, against −4.23 % in choppy calm (t −2.50, 21 cases) and −2.67 % in rising calm (t −1.85, 53 cases), where such rallies keep going.
- **F5:** The volume grading is weak and mixed: the verdict's heavy-minus-light split is +1.49 %, but in the explore half the heavy half fades +1.66 % against +3.62 % for the light half, and the correlation between the volume ratio and the 5-day short-side move is 0.08. This is a second reason, beyond too few cases, why the result is unclear.

## Ideas
- `132-01.b2.b1_covering-fade-wider-coin-set` (from F1, F2, F3, F4): In a choppy, agitated market, when a coin closes a day sharply up, its one-day return large against its usual daily swing over the past 20 days, its price falls over the next 5 days, and the heavier the day's volume against its average over the past 20 days, the larger the fall.

Explorations: `exploration/` (each round's function and its result). Ideas: `ideas/`.
