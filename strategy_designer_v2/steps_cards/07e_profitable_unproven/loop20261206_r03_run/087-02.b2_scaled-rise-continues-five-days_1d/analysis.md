---
line: 7.e profitable but not proven
backtest: 087-02.b2_scaled-rise-continues-five-days_1d
idea tested: 087-02.b2_scaled-rise-continues-five-days
step 5: no effect
step 6: profitable enough
mode: one call
explorations: 2
cost: 0.4360 USD
---
## Findings
- **F1:** The book does not earn from its idea outside two boom windows. Of the book's summed gain of 4.22 on in-regime coin-days, 2.10 is the market's own rise and 2.13 is timing. That timing comes from w5 (+1.16), w16 (+1.31) and w6 (+0.50). Without w5 and w16, timing is -0.34 over 1,087 coin-days: the book earns less than its exposure to the coin's drift would.
- **F2:** The gain is concentrated in a few days, a few years and a few coins. The top 30 of 1,822 in-regime coin-days carry 3.35 of the 4.22 summed gain. 2017 (+2.29) and 2021 (+1.57) hold most of it, while 2018 lost (-0.12). By trade, BTC (+1,734 % summed) and ETH (+1,269 %) carry the book, and DOGE (-151 %) and ATOM (+23 %) add nothing.
- **F3:** At the plan's 5-day horizon, the top push quartile (3-day push ≥ 1.15 swing units) earns +3.41 % excess (t 1.47, 67 cases on 46 days). This is entirely w5/w16 (+5.73 %, 38 cases). In the other windows the same cases earn +0.38 % (t 0.21, 29 cases).
- **F4:** The push is graded most clearly on the next day. The next-day excess return by push quintile in the regime is -41, -16, +16, +58 and +42 bps from the weakest to the strongest push. At h = 1 on the non-overlapping grid, the Spearman correlation is 0.04 and the third quartile reads +0.51 % (t 1.94, 338 cases).
- **F5:** Outside w5/w16, cases below the top push quartile fall behind the coin's drift: -2.07 % at 5 days (t -2.19, 119 cases on 97 days) and -3.86 % at 10 days (t -2.30, 56 cases on 47 days). In this market, weak or negative 3-day pushes are followed by giveback.
- **F6:** Among top-quartile pushes, those that also sit on a large 20-day rise (above the median 20-day return in swing units) earn +11.0 % excess over 10 days, against +1.2 % for the others (16 and 17 cases, no t). The 5-day gap is smaller: +3.7 % against +3.2 %.

## Ideas
- `087-02.b2.e1_scaled-push-next-day-continuation` (from F4, F3, F1): In a rising, agitated market, a coin's 3-day return measured against its 30-day daily swing is followed by a rise over the next day, and the larger that scaled 3-day rise, the larger the next day's rise.
- `087-02.b2.e2_push-atop-strong-run-continues` (from F6, F1, F2): In a rising, agitated market, a 3-day rise that is large against the coin's 30-day daily swing, coming on top of a 20-day rise that is also large in swing units, continues over the next 10 days, and the larger the 20-day scaled rise behind the push, the larger the further rise.

Explorations: `exploration/` (each round's function and its result). Ideas: `ideas/`.
