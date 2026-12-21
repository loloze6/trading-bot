---
line: 7.d confirmed, not profitable
backtest: 134-01.g1.b1.g1.d1.d1.b1_sharper-fall-more-coins_1d
idea tested: 134-01.g1.b1.g1.d1.d1.b1_sharper-fall-more-coins
step 5: confirmed
step 6: not profitable enough
mode: one call
explorations: 2
cost: 0.4689 USD
---
## Findings
- **F1:** The deepest fall of the book on its regime days (explore half) was concentrated in window w9: it lost 9.9 % in 3 days. In that fall the book was short LTC and XMR right after crashes, with a past 20-day return of -45 % and -51 % and closes only 5 % and 3 % above their 60-day lows. LTC rose 7.9 % over those 3 days, so the fall came from shorting coins that were already exhausted. The other windows' deepest falls were 5.8 % (w8), 5.2 % (w12) and 2.6 % or less elsewhere.
- **F2:** The losing trades are the ones where the price had already slid deep after the sharp fall. The 22 trades were split into thirds by the slide from the fall day's close to the close two days later, in usual daily moves:
- **F3:** The same pattern shows on the non-overlapping 20-day signal cases, measured as the unusual move in the short's direction:
- **F4:** The effect is carried by the sharpest falls, and more than in proportion to their size:
- **F5:** A stop-loss would not repair the falls. While a short was held, the coin's next-day return after it had already risen 0 % to 3 % since entry was -1.2 % (18 days); after a rise of 3 % to 8 % it was -1.4 % (t -1.58, 25 days). Adverse moves during a trade were followed by further declines, not by continued rises.
- **F6:** The book is short only and trades rarely: 22 trades, 240 position-days, with a mean gain of 38 bps per position-day. Its gain is about 20 times the 0.31 % trade cost, so costs are not the problem. The failure is the Calmar (0.34 against the 0.75 needed), which comes from a few losing shorts placed after deep slides near exhausted lows (F1, F2).

## Ideas
- `134-01.g1.b1.g1.d1.d1.b1.d1_sharp-fall-shallow-slide` (from F1, F2, F3, F6): In a falling, calm market, after a one-day fall that is sharp against the coin's usual daily move and is not followed by a rebound within two days, the sharper that fall is against how far the price slid in the two days after it (both in usual daily moves), the larger the coin's fall over the next twenty days.
- `134-01.g1.b1.g1.d1.d1.b1.d2_sharpest-falls-carry-the-slide` (from F4, F5, F6): In a falling, calm market, after a one-day fall that is sharp against the coin's usual daily move and is not followed by a rebound within two days, the coin's fall over the next twenty days grows faster than the fall's sharpness, measured in usual daily moves: a fall twice as sharp is followed by more than twice the decline.

Explorations: `exploration/` (each round's function and its result). Ideas: `ideas/`.
