---
line: 7.g patterns
backtest: 133-03_thinner-hours-larger-reversal_1h
idea tested: 133-03_thinner-hours-larger-reversal
step 5: inconclusive
step 6: not profitable enough
mode: one call
explorations: 2
cost: 0.4801 USD
---
## Findings
- **F1:** The 8-hour reversal after a 4-hour move does not follow quiet hours. For moves larger than the usual 4-hour move, the reversal is concentrated in moves closing at 00–02 UTC: +0.34 %, +0.54 % and +0.42 %, with day-clustered t of 2.2, 3.6 and 2.9 on about 1,100–1,200 days each. Those are habitually busy hours, at 1.03–1.04 times the day's mean volume. The habitually quietest hours, closing 06–12 UTC at 0.85–0.89 times the mean, show no reversal: −0.22 % to +0.07 %, t −1.3 to +0.5. This runs against the brief's mechanism, and it is consistent with the supporting check's quietness coefficient of t −0.90.
- **F2:** For 4-hour moves closing at 00–03 UTC, the 8-hour reversal grows with the move's size in usual 4-hour moves. It is +0.09 % (t 2.8, 1,741 days) under 0.5, +0.19 % (t 3.6) at 0.5–1, +0.38 % (t 5.0, 1,611 days) at 1–2, +0.37 % (t 2.2) at 2–3 and +0.48 % (t 1.4, 587 days) above 3.
- **F3:** For moves larger than the usual 4-hour move at those hours, the reversal is positive in 17 of 18 explore windows; w16 is the exception at −0.48 %. It is strongest in choppy markets (agitated +0.74 %, t 2.3; calm +0.33 %, t 2.1) and in falling calm (+0.42 %, t 3.6). It is near zero in rising markets: calm +0.03 % (t 0.2), agitated +0.20 % (t 0.8).
- **F4:** The book's problem is cost, not direction. The tested idea's move per case is +0.07 % over 8 hours, 0.2 times the 0.31 % trade cost, with 8.4 trades a day. The book loses in 14 of the 17 windows with a nonzero return, at Sharpe −2.26 and −52.6 % a year. By contrast, moves larger than the usual 4-hour move closing 00–03 UTC reverse by about 0.38–0.48 % per case, above the cost.
- **F5:** A 24-hour move made after a day whose hourly swing was low against its 30-day swing continues over the next 24 hours: +0.64 % (t 3.6, 769 days) in the lowest quintile of that swing ratio. The other four quintiles all lean towards reversal, from −0.24 % to −0.58 %. Within the lowest quintile the continuation grows with the move's size: +0.49 % (t 2.6), +0.59 % (t 2.1) and +1.76 % (t 2.7) for moves under 0.5, 0.5–1 and 1–2 usual 24-hour moves.
- **F6:** That low-swing continuation is strongest in falling calm (+0.85 %, t 3.4, 149 days) and choppy calm (+1.08 %, t 2.2). It is absent in agitated markets: choppy agitated −0.09 %, falling agitated −0.29 %. Across windows it is uneven, positive in 12 of 16 measured windows but negative in w12, w13 and w14.
- **F7:** Large 24-hour moves reverse over the next 24 hours, and the reversal grows with size: +0.45 % (t 2.9) at 1–2 usual moves, +0.61 % (t 2.0) at 2–3 and +1.25 % (t 2.2) at 3–5. Small moves under 0.5 usual moves continue instead, at −0.26 % (t −2.3).

## Ideas
- `133-03.g1_day-turn-move-reverses` (from F1, F2, F3, F4): A coin's move over the four hours ending at the turn of the UTC day (the close of the US session) is followed by an opposite move over the next eight hours, larger the larger that move is compared with the coin's usual four-hour move.
- `133-03.g2_choppy-day-turn-move-reverses` (from F2, F3): In a choppy market, a coin's move over the four hours ending at the turn of the UTC day is followed by an opposite move over the next eight hours, larger the larger that move is compared with the coin's usual four-hour move.
- `133-03.g3_quiet-day-move-continues` (from F5, F6): In a calm market, a coin's 24-hour move made while its hourly swings over that day were low against its swings of the past 30 days continues over the next 24 hours, more the larger the move and the lower that day's swing ratio.

Explorations: `exploration/` (each round's function and its result). Ideas: `ideas/`.
