---
line: 7.g patterns
backtest: 133-02.g2.d2_crowd-up-burst-in-uptrend_1d
idea tested: 133-02.g2.d2_crowd-up-burst-in-uptrend
step 5: confirmed
step 6: profitable enough
mode: one call
explorations: 2
cost: 0.6339 USD
---
## Findings
- **F1:** Among non-overlapping 10-day grid cells, a 3-day rise with the trade count at or under its 30-day norm and the 3-day average trade size below its 30-day norm is followed by a 10-day move 4.35 % under the coin's drift (t -2.63, 50 cases), against +14.9 % (t 2.23, 57 cases) when the trade count is above its norm.
- **F2:** This fade is graded by the trade-size shortfall. Among 3-day rises with the trade count at or under its norm, the quartile with the deepest shortfall gives -5.4 % over 10 days (t -2.01, 27 cases on 22 days) and the shallowest gives +0.3 % (t 0.10). Inside the quiet small-trade rises, the deepest-shortfall tercile gives -7.5 % (t -2.55, 17 cases on 15 days).
- **F3:** The quiet small-trade fade is negative in choppy markets (-6.2 %, t -1.97, 20 cases) and rising markets (-7.0 %, t -1.59, 13 cases) but near 0 in falling markets (-0.2 %). It is negative in 2018 (-15.0 %), 2020 (-3.7 %) and 2021 (-3.7 %) and flat in 2019 (+0.8 %), so 2018 carries much of its size.
- **F4:** The tested crowd-up rise in a rising market has a large mean (+31.8 %, t 2.35, 26 grid cases) that rests on 2021 (18 cases, mean +36.7 %, median only +5.9 %). The 2020 cases have a median of -2.6 %, so a few very large continuations carry the mean.
- **F5:** In agitated markets, a one-day fall of at least 2 of the coin's 20-day daily swings is followed by a next-day rise of +4.8 % (t 2.88, 30 cases), against +0.08 % after ordinary days (942 cases). In rising markets the next-day rebound is +6.3 % when agitated (t 1.76) and +5.1 % when the agitation is unknown (t 2.11).
- **F6:** The next-day rebound is not strongly graded and is short-lived. Over 3 days in agitated markets, the excess return is +7.7 % for falls beyond 2.5 swings (7 cases), +3.5 % for falls of 1.5 to 2.5 swings (t 1.18), and -1.3 % for falls of 0.5 to 1.5 swings. After a fall of at least 2 swings in a rising market with unknown agitation, the 3-day excess return turns to -7.7 % (t -2.78, 7 cases).
- **F7:** Saturday is the coins' best weekday (+0.59 % a day, t 2.57, 840 coin-days) and is positive in every full year from 2019 to 2021 (+0.70 %, +0.72 %, +0.83 %). The book's own Saturday return is +0.16 % (t 1.84). Given how many angles were looked at, this is not distinct enough to propose.

## Ideas
- `133-02.g2.d2.g1_quiet-small-trade-rise-fades` (from F1, F2, F3): A coin's three-day rise made while its average trade size over the last three days falls below its own 30-day norm and its number of trades stays at or under its own 30-day norm is partly given back over the following 10 days. The larger the trade-size shortfall, the larger the fall.
- `133-02.g2.d2.g2_agitated-sharp-fall-next-day-rebound` (from F5, F6): In an agitated market, a coin's one-day fall that is large against its own daily swings of the last 20 days is followed by a rise over the next day. The larger the fall against those swings, the larger the rebound.

Explorations: `exploration/` (each round's function and its result). Ideas: `ideas/`.
