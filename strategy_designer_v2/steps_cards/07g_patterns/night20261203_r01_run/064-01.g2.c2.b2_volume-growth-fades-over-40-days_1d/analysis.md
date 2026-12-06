---
line: 7.g patterns
backtest: 064-01.g2.c2.b2_volume-growth-fades-over-40-days_1d
idea tested: 064-01.g2.c2.b2_volume-growth-fades-over-40-days
step 5: confirmed
step 6: not profitable enough
mode: one call
explorations: 2
cost: 0.5006 USD
---
## Findings
- **F1:** In rising agitated bars, the book's short positions lost -12.9 bps per bar (661 bars), while its long positions earned +30.6 bps per bar (718 bars), so the short side of the volume-growth forecast is where the book lost.
- **F2:** Volume growth sorts the next 5 days only at the shrunk end, not the grown end: the lowest quartile of 30-day volume growth was followed by +7.4 % excess over 5 days (t 2.22, 31 cases), but the highest quartile was still +0.4 % (t 0.16, 30 cases), never below the coin's drift; the slope t was -2.85. So grown volume does not lead to a fall that a short could take.
- **F3:** In rising agitated bars, a sharp recent fall keeps falling: the lowest quartile of 5-day return was followed by -4.2 % excess over the next 5 days (t -2.49, 66 non-overlapping cases), against +0.7 % to +2.3 % in the other three quartiles.
- **F4:** This continuation is graded. The slope of the next 3 days' excess return on the past 3-day return was 0.155 (t 3.07, t 2.01 with the cases of a day taken together, 452 cases on 264 days). Over the next 5 days it was 0.184 (t 2.42, day-clustered t 2.13, 264 cases on 155 days). It fades by 10 days (t 1.44, 125 cases).
- **F5:** The book's gains are not on Sundays only, but the regime's Sunday-to-Monday return stood out at +1.63 % (t 3.08, 194 days). This is a long-side pattern that this short-only research cannot use.
- **F6:** Other angles were tried and did not stand out once grid offsets and day clustering were applied. These were the 20-day against 90-day volatility ratio (5-day slope t -1.81, day-clustered -2.22, but 10-day t from -1.52 to 0.00 across offsets), the volatility-scaled 5-day move (t 0.21 to 1.26 across offsets), 20-day volatility (20-day t -2.33 on only 52 cases) and distance to the 20-day high (5-day slope t 2.33, lowest quartile -1.3 %, t -0.83).

## Ideas
- No ideas: every idea is a discovery

## Discoveries (off the brief's theme: each becomes a brief, `discoveries/`)
- `064-01.g2.c2.b2.g1_agitated-rise-sharp-drop-continues` (from F3, F4, F1): In a rising, agitated market, the larger a coin's fall over the last 3 days, the further it falls over the next 3 to 5 days.

Explorations: `exploration/` (each round's function and its result). Ideas: `ideas/`.
