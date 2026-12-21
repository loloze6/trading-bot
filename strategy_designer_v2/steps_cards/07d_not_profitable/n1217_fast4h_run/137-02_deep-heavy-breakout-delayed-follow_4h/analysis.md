---
line: 7.d confirmed, not profitable
backtest: 137-02_deep-heavy-breakout-delayed-follow_4h
idea tested: 137-02_deep-heavy-breakout-delayed-follow
step 5: confirmed
step 6: not profitable enough
mode: one call
explorations: 2
cost: 0.6947 USD
---
## Findings
- **F1:** The effect sits entirely in the strongest breakouts. On 5449 breakout cases (the first breakout of each 3-bar cell), the top decile of depth × volume shows an excess move of +190 bps over 12 hours (t 2.3), +307 bps over 3 days (t 3.3) and +368 bps over 5 days (t 3.1), and the ninth decile +184 bps over 3 days (t 2.0); deciles 0 to 7 range from -43 to +53 bps over 12 hours and from -34 to +54 bps over 3 days, mostly with |t| < 1.
- **F2:** The book trades the weak cases and holds them too briefly, so it pays fees on cases that lose. The bottom forecast quintile of cases loses -37 bps over 12 hours (t -2.4), the bottom product quintile loses -37 bps (t -2.5), and the book's 7580 trades last a median 12 hours. Yet the move per case keeps growing past the 12-hour horizon: the top fifth's total move is 107 to 208 bps over 12 hours and 288 to 420 bps over 3 days, 9 to 14 times the 0.31 % cost of a trade, against the whole set's +0.20 % at 0.6 times the cost.
- **F3:** The strength can be read against the coin's own past breakouts, so a trader knows it at the close. Ranked by depth × volume against the earlier breakouts of the same window, the top two fifths give +157 and +203 bps over 3 days (t 2.1 and 3.0) and +283 and +286 bps over 5 days (t 3.2 and 3.4). The bottom three fifths give -20 to +60 bps over 3 days, none with t above 0.7.
- **F4:** Choppy trend is where both the book and the strong cases lose. The book's daily return there is -4.4 bps (agitated) and -2.5 bps (calm), against +12.1 bps and +13.0 bps in a rising trend. The top-fifth breakouts in a choppy trend give -48 bps over 3 days (t -0.5) and -137 bps over 5 days (t -1.7), and the weaker choppy breakouts -84 bps over 12 hours (t -2.4).
- **F5:** The trend alone does not carry the effect; it comes from the strong breakout inside the trend. In a rising trend, top-fifth breakouts give +405 bps over 3 days (t 2.9) and +454 bps over 5 days (t 3.0), while bars of the same trend with no breakout give -63 bps over 3 days. In a falling trend, the top fifth gives +294 bps (t 3.0) against -74 bps for bars with no breakout. The weaker breakouts in those trends give -15 bps and -7 bps.
- **F6:** The book trails holding and falls deeply because it is long in the wrong situations. It earns +3 to +36 bps a day where holding earns +8 to +199 bps (w1–w6, w13–w16), and its deepest fall is -19.3 %. Those falls fall in windows such as w11, w12 and w18, where the book's mean day is -4 to +0.1 bps, which is consistent with the weak and choppy cases in F2 and F4.

## Ideas
- `137-02.d1_strong-breakout-held-days` (from F1, F2, F3, F6): After a 4-hour bar closes above the coin's highest price of the previous 24 hours, the price rises over the next 3 to 5 days. The rise is larger the more the close clears that high, measured against the coin's average 4-hour range over the past 5 days, and the heavier the bar's volume against its bars of the past 5 days, both together, relative to the coin's own earlier breakouts.
- `137-02.d2_rising-market-deep-heavy-breakout` (from F1, F4, F5): In a rising market, after a 4-hour bar closes above the coin's highest price of the previous 24 hours, the price rises over the next 3 to 5 days. The rise is larger the more the close clears that high, measured against the coin's average 4-hour range over the past 5 days, and the heavier the bar's volume against its bars of the past 5 days, both together.
- `137-02.d3_falling-market-deep-heavy-breakout` (from F1, F4, F5): In a falling market, after a 4-hour bar closes above the coin's highest price of the previous 24 hours, the price rises over the next 3 to 5 days. The rise is larger the more the close clears that high, measured against the coin's average 4-hour range over the past 5 days, and the heavier the bar's volume against its bars of the past 5 days, both together.

Explorations: `exploration/` (each round's function and its result). Ideas: `ideas/`.
