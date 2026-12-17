---
line: 7.c no effect
backtest: 133-02_much-tested-high-gives-way_1d
idea tested: 133-02_much-tested-high-gives-way
step 5: no effect
step 6: not profitable enough
mode: one call
explorations: 3
cost: 0.6121 USD
---
## Findings
- **F1:** The tested long bet at a much-tested 90-day high shows no unusual move: the record's cases average −0.24 % over 5 days against the coin's drift (t −0.54, 781 cases on 625 days), and on the explore half +0.57 % (t 0.65, 233 cases); the total move per case (+0.42 %) only just exceeds the 0.33 % cost of a trade.
- **F2:** Levels do not wear out with tests: a close within 2 % of a 90-day swing high goes on to close above it within 5 days 63.5 % of the time after 1 test, 63.1 % after 2, 70.8 % after 3, 62.4 % after 4 and 64.0 % after 5 or more (803, 401, 192, 85, 86 visits); at swing lows the shares are 65.3 %, 64.9 %, 63.5 %, 65.2 % and 68.3 %.
- **F3:** Breaks of much-tested highs follow through less, not more: after a close above a 90-day swing high, the 5-day excess return falls with the level's prior tests from +1.92 % (1 test, n 393, t 1.61) and +1.53 % (2, n 136) to +0.50 % (3, n 59) and −4.21 % (5 or more, n 13, t −1.36). Over 10 days it goes from +1.94 % (1 test) to −1.55 %, −4.20 % and −2.43 % for 3, 4 and 5+ tests (t between −0.49 and −0.89). This runs against the brief, though no single bucket is sure.
- **F4:** Breaks of much-tested lows show no follow-through: the short excess return after a close below a 90-day swing low stays within ±3.1 % at every test count and horizon. Over 1 day it ranges from −0.76 % to +0.56 % (all |t| < 1.8); over 5 days the 4-test bucket, at +3.08 % (t 1.52, n 22), is the only one above 1 %.
- **F5:** In the mirror situation, a short at a swing low tested 3 or more times within the past 90 days, with the close within 2 % above it, earns only in a falling trend. Over 3 days its excess fall is +2.44 % (t 3.24, 69 non-overlapping cases); over 2 days +1.28 % (t 2.34, 92); over 5 days +3.33 % (t 2.14, 37); over 10 days it fades to +2.12 % (t 0.40, 19). These t's are plain case t's, not pooled by day.
- **F6:** Outside a falling trend the same short does not hold. In a choppy market it is −0.44 % over 3 days (t −0.42, 32) and −0.40 % over 5 days. In a rising market it is +2.90 % over 3 days (t 2.17, 32) but −0.09 % over 5 days (21).
- **F7:** The falling-trend low effect is spread out and graded by the number of tests. Over 3 days it is +1.91 % in w1–w9 (24 cases) and +2.73 % in w10–w18 (45), positive on 6 of 7 coins (DOGE +7.3 %, XMR +3.4 %, XRP +3.3 %; only ATOM −0.3 % on 3 cases). By prior tests it is −0.30 % at a once-tested low (98 cases), then +2.53 % (2 tests, 75), +1.96 % (3, 31), +3.00 % (4, 16) and +2.72 % (5+, 22).
- **F8:** On the long side the tested idea is weakest in a rising market. The record's own cases there average −0.74 % over 5 days (87 cases), against +1.53 % in choppy (76) and +1.14 % in falling (70). A long at a much-tested high in a rising market gives −1.03 % over 2 days (t −1.12, 71) and −0.15 % over 3 days (50).

## Ideas
- `133-02.c1_much-tested-low-gives-way-falling` (from F5, F6, F7, F2): In a falling market, when a coin's close comes back down to a low it has turned up from several times over the past 90 days, it falls further over the next 3 days, and the more often that low has been tested before, the larger the fall.

Explorations: `exploration/` (each round's function and its result). Ideas: `ideas/`.
