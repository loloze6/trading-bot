---
line: 7.d confirmed, not profitable
backtest: 103-01_scaled-sharp-drop-rebound_1d
idea tested: 103-01_scaled-sharp-drop-rebound
step 5: confirmed
step 6: not profitable enough
mode: one call
explorations: 3
cost: 0.7184 USD
---
## Findings
- **F1:** The book fails against holding because it sits out most regime days while the coin rises anyway. On choppy agitated bars the coin's next day averages +0.74 %, but the book earns +0.26 %. The book is long on only 37 % of those bars, and on its flat bars the coin still gains +0.36 %. Its Sharpe of 1.082 ends 0.008 below holding's. A crude one-day book on falls of at least one usual move reaches a Sharpe of 1.74 against holding's 2.29 on the same days.
- **F2:** Inside the regime the rebound is concentrated in the deepest scaled falls:
- **F3:** The rebound keeps going after the one-day hold ends:
- **F4:** The effect lives only in the regime. Outside choppy agitated markets, scaled falls of 2 or more (250 cases) give +0.21 % next day (t 0.58) and −0.09 % over 3 days (t −0.17).
- **F5:** A sharp fall that extends a decline is the stronger case of the same situation:
- **F6:** Deep regime falls (scaled 1.5 or more) are followed by a positive next day in 8 of the 9 explore windows that have them, w4 excepted at −0.39 %. Their per-case moves of +3 % to +7 % are 10 to 25 times the 0.27 % cost of a trade, so cost is not what holds the book back.

## Ideas
- `103-01.d1_scaled-sharp-drop-three-day-rebound` (from F1, F2, F3, F4, F6): In a choppy, agitated market, the larger a coin's one-day fall measured against its own average absolute daily return over the past 20 days, the larger its rise over the next three days, with the rise growing fastest among the deepest falls.
- `103-01.d2_sharp-drop-extending-decline-rebound` (from F2, F3, F4, F5): In a choppy, agitated market, the larger a coin's one-day fall measured against its own average absolute daily return over the past 20 days, the larger its rise over the next three days, and the more so the further the coin had already fallen over the previous five days.

Explorations: `exploration/` (each round's function and its result). Ideas: `ideas/`.
