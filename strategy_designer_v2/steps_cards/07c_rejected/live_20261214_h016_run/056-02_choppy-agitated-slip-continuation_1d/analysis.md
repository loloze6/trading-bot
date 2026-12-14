---
line: 7.c no effect
backtest: 056-02_choppy-agitated-slip-continuation_1d
idea tested: 056-02_choppy-agitated-slip-continuation
step 5: no effect
step 6: not profitable enough
mode: one call
explorations: 2
cost: 0.4225 USD
---
## Findings
- **F1:** In choppy agitated bars, the coin did better than its usual drift rather than worse. On the non-overlapping grid the unusual move was +1.07 % over 5 days (t 0.82, 122 cases), +1.09 % over 10 days (63 cases) and +7.13 % over 20 days (t 1.09, 29 cases). The coin closed higher in 51 %, 52 % and 59 % of cases.
- **F2:** At the plan's 20-day horizon, coins down over the past 20 days rebounded. Their unusual move was +12.6 % (t 1.07, 15 cases) against +3.5 % for coins up over 20 days. The rank correlation of the 20-day past return with the next 20 days' unusual move was −0.115 (26 cases), so deeper falls were followed by stronger next 20 days, against the idea. This matches step 5's unusual move of +2.13 % for the short (t 0.78).
- **F3:** Over 5 and 10 days the past 20-day fall leaned faintly the idea's way, but nothing could be told from 0. The rank correlation with the next unusual move was +0.144 over 5 days (p 0.13, 113 cases) and +0.216 over 10 days (p 0.10, 58 cases). The deepest-fall quartile's 10-day unusual move was −1.4 % against +2.2 % for the top quartile.
- **F4:** In the regime, what graded the next days was how quiet the last 10 days were against the past 60 days, not the past fall. The quietest tercile had an unusual move of −3.41 % over 3 days (t −3.16, day t −1.96, 55 cases, 40 days) and −4.12 % over 5 days (t −2.32, day t −1.55, 35 cases). The loudest tercile had +4.37 % (t 2.48) and +6.55 % (t 2.06). The rank correlation of this ratio with the next unusual move was +0.224 over both 3 days (p 0.004, 164 cases) and 5 days (p 0.023, 103 cases).
- **F5:** The quiet-swing weakness was strongest where the coin had also slipped over the past 20 days. Those cases had a 5-day unusual move of −5.20 % (t −2.29, day t −1.46, 25 cases, 17 days), a total move of −3.92 % and only 36 % closing higher. Quiet coins that were up over 20 days had −1.41 % (10 cases). Loud coins had +2.4 % when down and +5.1 % when up.
- **F6:** The quiet-swing weakness was spread across coins and years.

## Ideas
- `056-02.c1_quieted-slip-falls-further` (from F4, F5, F6, F3): In a choppy, agitated market, a coin that has slipped over the past 20 days falls over the next 5 days. The quieter its swings over the last 10 days against its swings over the past 60 days, the larger the fall.
- `056-02.c2_quiet-lull-precedes-drop` (from F4, F6, F1): In a choppy, agitated market, the quieter a coin's swings over the last 10 days against its swings over the past 60 days, the larger its fall over the next 3 days.

Explorations: `exploration/` (each round's function and its result). Ideas: `ideas/`.
