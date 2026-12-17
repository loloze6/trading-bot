---
line: 7.b inconclusive
backtest: 133-03.b2.b1_calm-broken-low-more-coins_1d
idea tested: 133-03.b2.b1_calm-broken-low-more-coins
step 5: inconclusive
step 6: not profitable enough
mode: one call
explorations: 1
cost: 0.2356 USD
---
## Findings
- **F1:** On the explore half (w1 to w18), the short cases (88 cases, 78 with ten later bars, on 74 days) show a mean unusual 10-day fall of +4.31 % (t 3.15, 64 % positive). The full test found only +1.17 % (t 1.33, 357 cases, 280 days). The effect is on the side the idea predicts but weaker in the later windows, which leaves the test short of the bar.
- **F2:** The record ran only 7 coins, the brief's own list (LTC, ETH, XMR, XRP, DOGE, ATOM, ALGO), not the 19 coins the idea names, and ATOM and ALGO produced 0 cases. Every coin that produced cases points the idea's way: ETH +11.1 % (t 3.95, 12 cases), LTC +3.3 % (t 1.81, 32), XMR +2.7 % (t 0.81, 18), XRP +2.2 % (t 0.61, 12), DOGE +5.9 % (t 0.98, 4). The effect looks broad but thin per coin, and more coins would bring more cases.
- **F3:** The move builds after the fifth day: the unusual fall is +0.43 % at 3 days (t 0.47), +1.11 % at 5 days (t 1.05), +4.31 % at 10 days (t 3.15) and +6.40 % at 20 days (t 2.89). The plan's 10-day horizon sits where the effect shows, so the horizon is not why the result is unclear.
- **F4:** The effect varies by year. 2020 goes against it (-11.7 %, t -3.03, 5 cases, all negative), while 2018 (+10.9 %, t 2.42, 12 cases) and 2019 (+6.7 %, t 2.89, 21 cases) carry it. A few periods are enough to pull the whole result's t under 2.
- **F5:** The grading is weak at the top. The three lower forecast quartiles give +5.2 %, +6.2 % and +6.1 % (t 2.18, 2.10, 1.98), but the largest quartile gives -0.13 % (t -0.07, 20 cases). The raw break depth behaves the same way: its top quartile gives +0.6 % (t 0.23) against +4.4 % to +6.9 % below it.
- **F6:** The effect holds under every trend inside calm, with no trend carrying it alone: choppy +4.9 % (t 2.17, 24 cases), falling +4.3 % (t 2.05, 43), rising +3.2 % (t 1.23, 11).

## Ideas
- `133-03.b2.b1.b1_calm-broken-low-all-coins` (from F1, F2, F3, F6): In a calm market, when a coin closes below a low it had bounced from several times over the past 90 days, it keeps falling over the next 10 days, and the more often that low had held before, the larger the further fall.

Explorations: `exploration/` (each round's function and its result). Ideas: `ideas/`.
