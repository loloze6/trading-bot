---
line: 7.g patterns
backtest: 108-03_chop-gain-at-high-continues_1d
idea tested: 108-03_chop-gain-at-high-continues
step 5: no effect
step 6: not profitable enough
mode: one call
explorations: 2
cost: 0.4083 USD
---
## Findings
- **F1:** In choppy agitated coin-days, the day after a fall that is large against the coin's own 60-day volatility (the lowest fifth of the scaled one-day return) carries a next-day return 1.93 % above the coin's normal one-day drift (day-t 2.34, 116 cases on 85 days), while the other four fifths sit between -0.41 % and +0.50 % (day-t -0.70 to 0.74). Unscaled, the lowest fifth of the day's return gives +2.62 % the next day (t 3.67, 131 coin-days) against -0.06 % to +0.83 % for the others.
- **F2:** The rebound after the largest scaled falls is not carried by one coin or one year. Every coin is positive: ETH +1.87 % (13 cases), LTC +1.81 % (33), XMR +2.47 % (19), XRP +1.55 % (16) and ZEC +1.96 % (35). Every year is positive: 2017 +0.58 %, 2019 +4.92 %, 2020 +2.42 % and 2021 +1.60 %. Seven of the eight windows with cases are positive.
- **F3:** The same large scaled falls outside the choppy agitated regime rebound only +0.61 % the next day (day-t 2.00, 881 cases), a third of the size inside it. So the rebound belongs mainly to this regime. It is also 6 times the 0.30 % cost of a trade.
- **F4:** The rebound fades with the horizon. In the lowest scaled-return fifth the excess is +3.40 % over 2 days (day-t 1.82, 47 cases) and +1.68 % over 3 days (day-t 0.76). Across all down days, the size of the fall ranks the next-day excess only weakly (Spearman 0.06, p 0.32, 264 cases). The effect therefore sits in the deepest falls rather than in a smooth grade.
- **F5:** Inside the largest scaled falls, a close higher in the day's range rebounds more: +2.68 % against +1.19 % for the lower-closing half (58 cases each). This sets the pattern apart from the held "choppy agitated low close rebound" ideas (077-01, 077-03.d1), which bet on the low close.
- **F6:** The tested strength idea shows no effect. Its 5-day excess is +1.24 % with t 0.89 (129 cases), and its forecast's Spearman with the excess is 0.12 (p 0.18). The book's Sharpe is 0.49 below holding's.
- **F7:** Of the strength parts, the distance below the 30-day high ranks the 5-day excess better than the combined forecast (Spearman 0.25, p 0.012, 102 cases). Its two upper quartiles give +7.05 % (day-t 1.81) and +1.96 %, and its two lower quartiles give -3.00 % and -3.36 %. The grade is not monotone at the top, and among the 11 features examined it is short of a multiple-testing bar.

## Ideas
- `108-03.g1_agitated-chop-sharp-fall-rebound` (from F1, F2, F3, F4, F5): In a choppy, agitated market, a coin whose one-day fall is large against its own volatility of the past 60 days rises over the next day. The larger the fall measured in its usual daily moves, the larger the next day's rise.

## Discoveries (off the brief's theme: each becomes a brief, `discoveries/`)
- `108-03.g2_chop-nearness-to-month-high` (from F6, F7): In a choppy, agitated market, the nearer a coin closes to its 30-day closing high, the more it rises over the next 5 days.

Explorations: `exploration/` (each round's function and its result). Ideas: `ideas/`.
