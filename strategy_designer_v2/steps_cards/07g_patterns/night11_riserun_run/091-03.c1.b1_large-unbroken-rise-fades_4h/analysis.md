---
line: 7.g patterns
backtest: 091-03.c1.b1_large-unbroken-rise-fades_4h
idea tested: 091-03.c1.b1_large-unbroken-rise-fades
step 5: no effect
step 6: not profitable enough
mode: one call
explorations: 2
cost: 0.4615 USD
---
## Findings
- **F1:** The unbroken run carries none of the fade: in a falling market, rises over the last day are followed by a smaller next-day move however few up bars they held. The size of the last 6-bar rise grades the fall only weakly (day-clustered slope of the unusual move on the 6-bar return in usual moves −0.0058, t −1.69, 1,377 cases). Its two top quintiles average −0.85 % (t −3.24, 591 cases on 361 days) and −0.78 % (t −2.09, 427 cases on 249 days).
- **F2:** The length of the up-streak is not graded in a falling market. After 6-bar rises ending in streaks of 0, 1, 2, 3 and 4+ up bars, the unusual moves are −0.28 %, −0.36 %, −1.58 % (t −3.54, 209 cases), −0.47 % and −0.76 %. The longest runs fade less than the 2-bar runs, which contradicts the brief's grading.
- **F3:** The ordinary one-day-rise fade sits in falling calm, not falling agitated: slope −0.0100 (t −2.30, 711 cases) against −0.0030 (t −0.51, 528 cases). Falling calm short is already held by 070-01.b1.b1.b1 and the 074-01 bounce fades, so I write no idea from it.
- **F4:** In a rising market, the wider a 4h bar is against the coin's usual move, the higher the coin closes over the next day than its normal drift. The day-clustered slope is +0.0037 per usual move of range (t 3.41, 2,266 cases). In falling (+0.0010, t 1.02) and choppy (−0.0020, t −1.18) markets there is no such slope. Across all bars, the range quintiles outside a falling market rise steadily from −0.46 % (t −3.28) to +0.60 % (t 2.42).
- **F5:** In a falling market, larger 6-bar falls are followed by larger next-day rebounds (slope −0.0077, t −2.46, 1,539 cases). This repeats the falling agitated long rebounds the map already holds 16 times, so I write no idea from it.
- **F6:** The book cannot pay on this idea. Its mean daily return on days in a position is −0.099 %, Sharpe −0.53, and all eight coins are at or below 0 a day. Per case, the total move is −0.13 %, which is −0.5 times the 0.24 % trade cost.
- **F7:** The next 4h bar opening at 16:00 UTC outside a falling market averages +0.15 % above drift. The t is 4.94 over 6,815 bars, but it is not clustered by day across coins, so I treat it as unconfirmed and write no idea from it.

## Ideas
- No ideas: every idea is a discovery

## Discoveries (off the brief's theme: each becomes a brief, `discoveries/`)
- `091-03.c1.b1.g1_rising-wide-bar-continuation` (from F4): In a rising market, the wider a coin's 4-hour bar's high-to-low range is against its usual 4-hour move, the more the coin rises over the next day.

Explorations: `exploration/` (each round's function and its result). Ideas: `ideas/`.
