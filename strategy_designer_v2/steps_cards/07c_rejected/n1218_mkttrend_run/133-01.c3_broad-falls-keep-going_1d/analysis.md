---
line: 7.c no effect
backtest: 133-01.c3_broad-falls-keep-going_1d
idea tested: 133-01.c3_broad-falls-keep-going
step 5: no effect
step 6: not profitable enough
mode: one call
explorations: 2
cost: 0.4494 USD
---
## Findings
- **F1:** The idea fails because the plan's regime (3-day breadth below 0) is mostly made of barely-broad falls, where the move is near zero: on the 5-day grid the short-side unusual move is +0.26 % for breadth between -0.3 and 0 (486 cases, 110 days, t 0.18), +0.99 % between -0.6 and -0.3 (442 cases, t 0.72), and +3.76 % only for breadth at or below -0.6 (174 cases, 43 days, t 1.89). Step 5's pooled measure therefore reads -0.0088 % (t -0.017, 2846 cases), and its size reads +0.12 % (t 0.30, 553 days).
- **F2:** Across all six breadth bands the coin's 5-day unusual move follows the market's direction in order: -3.76 %, -0.99 %, -0.26 %, +0.47 %, +0.65 %, +1.28 % from the broadest fall to the broadest rise. Breadth times the unusual move has t 1.77 at 3 days (3724 cases, 770 days) and t 1.57 at 5 days (2188 cases, 452 days), so the effect is a weak both-sided continuation of broad moves, not a short-only one.
- **F3:** The continuation after broad falls (breadth at or below -0.6) lives in a falling market: the coin's 5-day unusual move is -5.61 % there (66 cases, 20 days, t -2.19), against -0.10 % in a rising market (55 cases, t -0.04) and -4.80 % in a choppy one (t -1.03). In calm agitation it is -5.55 % (t -2.25, 22 days) against -0.63 % in agitated (t -0.25).
- **F4:** After a broad fall the coin first bounces, then falls: its next-day unusual move is +1.33 % (777 cases, 164 days, t 1.61), largest in a rising market (+2.31 %, t 1.32) and absent in a falling one (-0.02 %, t -0.04). The continuation shows at 5 days (-3.53 %) and fades by 10 days (-0.81 %, t -0.16).
- **F5:** The brief's laggard catch-up is not in the data. After falls, a coin's 3-day gap to the other coins does not rank its next 5-day move (Spearman -0.024, p 0.45). The coins that held up best (top gap quartile) do only -0.34 % against the market over 5 days (t -0.44), and the coins that fell most beat it by +1.09 % (t 0.79). After rises, the leaders kept leading (+1.38 %, t 1.11).
- **F6:** The book's loss of -28.3 % a year (Sharpe -0.61, 81 % of days in a position) comes from being short on almost every day with breadth below 0 against a coin drift of -0.71 % per 5 days in the short's direction. In the broad-fall case in a falling market, the move per case (about 5.6 % over 5 days) is about 17 times the 0.32 % cost of a trade.
- **F7:** The broad-fall continuation is concentrated in time: by year the 5-day unusual move is -8.13 % in 2018 (t -2.61, 14 days), between -5.1 % and -0.5 % with t under 1.2 in 2019 to 2021, and positive in 2017 (+3.94 %). It points the same way in both halves of the windows: -3.99 % in w1–w9 and -3.14 % in w10–w18.

## Ideas
- `133-01.c3.c1_broad-falls-continue-downtrend` (from F1, F3, F6, F7): In a falling market, after most of the run's coins have fallen together over the last 3 days, a coin falls over the next 5 days. The fall is larger the more of the coins took part in the fall.
- `133-01.c3.c2_broad-moves-carry-each-coin` (from F2, F5): After the run's coins have moved together the same way over the last 3 days, a coin moves the same way as the market over the next 3 days. The move is larger the larger the share of coins that moved together.
- `133-01.c3.c3_uptrend-broad-fall-next-day-bounce` (from F4): In a rising market, after most of the run's coins have fallen together over the last 3 days, a coin rises over the next day. The rise is larger the more of the coins took part in the fall.

Explorations: `exploration/` (each round's function and its result). Ideas: `ideas/`.
