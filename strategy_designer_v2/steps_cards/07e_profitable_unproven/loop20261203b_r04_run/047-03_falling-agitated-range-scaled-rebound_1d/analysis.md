---
line: 7.e profitable but not proven
backtest: 047-03_falling-agitated-range-scaled-rebound_1d
idea tested: 047-03_falling-agitated-range-scaled-rebound
step 5: no effect
step 6: profitable enough
mode: one call
explorations: 2
cost: 0.4477 USD
---
## Findings
- **F1:** The book's gain comes mostly from timing, not from the market's own rise. On its 185 regime days it earns 30.3 bps a day net and 32.0 bps gross; only 9.9 bps of that is drift (position × the coin's mean daily return), and the remaining 22.1 bps is timing, with a Sharpe of 2.13.
- **F2:** The gain is carried by the largest positions. Coin-days in the top fifth of allocation (mean 0.78) are followed by a next-day coin return of +168 bps and a book gain of +128 bps a coin-day. The three lowest fifths earn between −4.6 and 0 bps.
- **F3:** The gain sits on the days after the largest falls. After a fall of at least half a 30-day mean daily range, the book's 47 coin-days carry a gross sum of 0.765. The other 336 coin-days carry 0.577. Mean allocation is 0.60 against 0.24, and next-day coin return is +247 bps against +55.
- **F4:** The rebound lives in the largest falls only, which is why the plan's measure found nothing. It averaged every down day over 3 days. In the top third of falls (mean −0.67 ranges) the excess return is +1.80 % over 1 day (t 1.94, 31 days), +3.90 % over 2 days (t 2.32, 14 days) and +7.96 % over 3 days (t 2.82, 10 days). The middle and small thirds give +0.78 % and +0.66 % over 1 day, and −3.65 % and −1.76 % over 3 days.
- **F5:** The rebound grows with the size of the fall at short horizons. The slope of excess return on fall size has t 1.78 over 1 day, 2.73 over 2 days and 4.11 over 3 days. It vanishes over 5 days (t −0.25, 47 cases).
- **F6:** The next-day rebound after a fall of at least half a range is positive everywhere it was measured. By window it is +0.57 % to +2.38 % (w10, w13, w14, w17). By coin it is +1.65 % to +3.54 % (BCH, LTC, XMR, XRP, ZEC). Across all such cases it is +2.06 % with t 3.07 over 45 cases, far above the 0.33 % cost of a trade.
- **F7:** The same rebound outside the regime is less than half as large: +0.87 % (t 3.43, 648 cases). So the effect is strongest in falling agitated markets but is not exclusive to them.
- **F8:** The book's profit is concentrated. Its 20 best days sum to 0.79 against a total of 0.56, and its 10 worst days to −0.29. In w14 the book earned 0.19 while holding the coins lost 0.08.

## Ideas
- `047-03.e1_sharp-fall-next-day-rebound` (from F3, F4, F6, F7): In a falling, agitated market, a down day is followed by a rise over the next day, and the rise grows faster than the fall itself when the fall is measured in units of its 30-day average daily range: the largest falls carry most of the rebound.
- `047-03.e2_scaled-fall-two-day-rebound` (from F1, F2, F4, F5): In a falling, agitated market, the larger a day's fall in units of its 30-day average daily range, the larger the coin's rise over the next 2 days.

Explorations: `exploration/` (each round's function and its result). Ideas: `ideas/`.
