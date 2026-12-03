---
line: 7.d confirmed, not profitable
backtest: 103-02.d1.e1.d1_wide-day-with-strong-momentum_1d
idea tested: 103-02.d1.e1.d1_wide-day-with-strong-momentum
step 5: confirmed
step 6: not profitable enough
mode: one call
explorations: 2
cost: 0.4416 USD
---
## Findings
- **F1:** The failing measure is the falls. Calmar is 0.71 against a bar of 0.75. The deepest fall of the regime-day chain in the explore half is −17.6 % over 22 regime days, inside w16, and it comes from two coins. XRPUSD lost 10.4 % of book over 13 coin-days: the coin's next-day returns summed to −62 %, it sat 19.8 % below its 20-day high, and its 20-day rise was −2.2 %. XMRUSD lost 8.3 % over 9 coin-days: the coin summed −19.8 % and sat 8.5 % below its 20-day high.
- **F2:** The idea's effect lives only on wide days that close near the coin's 20-day high. On the 3-day grid (193 regime cases), wide days within 10 % of the 20-day high return +4.4 % excess over 3 days (t 3.45, n 55). Wide days deeper than 10 % below the high return −0.8 % (t −0.26, n 30).
- **F3:** Closeness to the 20-day high is not an effect of its own. Narrow days near the high return −0.8 % excess (t −0.90, n 47), and narrow days far below it return +0.04 % (n 38). The gain only appears when the idea's wide day and the near-high condition hold together. The theory supports this: a burst that the uptrend absorbed leaves price near its high, while a wide day well below the high is a breakdown still under way.
- **F4:** The book loses on coin-days far below the 20-day high. In the quarter of regime coin-days furthest below it (dd20 under −17.9 %), the book averages −0.13 % a day at a mean position of 0.13. The other three quarters earn +0.24 % to +0.43 % a day.
- **F5:** Zeroing the book on coin-days with dd20 ≤ −10 % shrinks the deepest fall from −17.6 % to −11.0 %. The yearly return of the regime-day chain rises from 76 % to 84 %, and the Calmar proxy goes from 4.3 to 7.6. With a −5 % cut, the fall is −11.2 % and the Calmar proxy 3.9.
- **F6:** The 20-day rise works the same way as an interaction, not an effect alone. Wide days after a 20-day rise above 5 % return +5.1 % excess (t 3.05, n 56). Wide days after a flat or falling 20 days return −2.2 % (t −1.12, n 29), and narrow days after a rise return −2.3 % (t −1.66, n 39).
- **F7:** Zeroing the book on coin-days whose 20-day rise is ≤ 0 shrinks the deepest fall from −17.6 % to −12.7 %. The Calmar proxy goes from 4.3 to 6.4. Today's book still holds about half a position on those days, because part one of the forecast stays on.

## Ideas
- `103-02.d1.e1.d1.d1_wide-day-near-20-day-high` (from F1, F2, F3, F4, F5): In a rising, agitated market, the wider a day's high-to-low range is against the standard deviation of the coin's daily returns over the past 20 days, the larger the coin's rise over the next 3 days, and the more so the closer that day's close is to the coin's highest close of the past 20 days.
- `103-02.d1.e1.d1.d2_wide-day-only-after-rise` (from F1, F6, F7): In a rising, agitated market, the wider a day's high-to-low range is against the standard deviation of the coin's daily returns over the past 20 days, the larger the coin's rise over the next 3 days, only while the coin's 20-day return is positive, and the more so the larger that return.

Explorations: `exploration/` (each round's function and its result). Ideas: `ideas/`.
