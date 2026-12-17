---
line: 7.d confirmed, not profitable
backtest: 133-03.g1.g4.g2_choppy-night-move-day-reversal_1h
idea tested: 133-03.g1.g4.g2_choppy-night-move-day-reversal
step 5: confirmed
step 6: not profitable enough
mode: one call
explorations: 2
cost: 0.4256 USD
---
## Findings
- **F1:** The book pays its costs on far more trading than the effect can carry: 4,492 trades averaged -0.32 % before fees and -0.42 % after (28 h held), against a total move per case of +0.19 % and a trade cost of 0.31 %. Turnover is packed into the 01:00, 02:00 and 03:00 UTC closes (summed allocation change 553, 235 and 196, against under 14 at any other hour), because the forecast is decided again at each of the three closes. Trades entered at the first close lost the most (-0.46 % before fees, 1,972 trades).
- **F2:** Inside choppy, the reversal lives in the agitated and not-yet-settled agitation states and is absent in calm ones. The unusual 24 h move per case was +0.66 % agitated (414 cases, t 1.54), +0.45 % unknown (t 1.46) and -0.14 % calm (812 cases, t -0.44). On the larger half of moves it was +1.06 % agitated (201 cases, t 1.64) against -0.37 % calm (404 cases, t -0.94). The book's day return was +0.18 % on agitated choppy days and -0.08 % on calm choppy days. The agitated condition alone gives a raw 24 h coin mean of +0.62 % against +0.19 % calm, and it bets one side only. The fade bets both sides, so the condition is not the signed effect itself. Agitation belongs to the theory: thin night books are overrun most when stops and impatient orders are frequent.
- **F3:** The reversal grows with the night move's size. Across choppy |z| quintiles the unusual move was -0.29 %, +0.17 %, +0.31 %, +0.70 % and +0.40 %. Outside calm, the top tercile reached +1.12 % (391 cases, t 1.96), against +0.21 % and +0.23 % for the lower terciles. The large cases alone carry a move per case above the 0.31 % cost.
- **F4:** The long side alone clears the cost. After a night fall the total 24 h move was +0.56 % per case (1,030 cases, t 1.60). After a night rise it was -0.03 % (966 cases), whose unusual +0.30 % is eaten by the coins' upward drift in choppy markets. Fading rises pays nothing in total move, and that loss weighs on Sharpe minus holding's.
- **F5:** The night move measured over eight hours ending at 03:00 UTC carries the effect as well as the four-hour one, and it keeps it longer. Its unusual move was +0.31 % over 24 h (t 1.40) and +0.26 % over 48 h. The four-hour move gives +0.25 % over 24 h and +0.03 % over 48 h. A slower, once-a-day read of the night keeps the information without the three re-decisions of F1.

## Ideas
- `133-03.g1.g4.g2.d1_agitated-choppy-night-reversal` (from F2, F3, F1): In a choppy, agitated market, a coin's move over the four hours ending at 03:00 UTC is followed by an opposite move over the next 24 hours, larger the larger that move is compared with the coin's usual four-hour move.
- `133-03.g1.g4.g2.d2_choppy-night-fall-rebounds` (from F4, F3, F1): In a choppy market, a coin's fall over the four hours ending at 03:00 UTC is followed by a rise over the next 24 hours, larger the larger that fall is compared with the coin's usual four-hour move.
- `133-03.g1.g4.g2.d3_whole-night-move-slow-reversal` (from F5, F1, F3): In a choppy market, a coin's move over the eight hours ending at 03:00 UTC is followed by an opposite move over the next two days, larger the larger that move is compared with the coin's usual eight-hour move.

Explorations: `exploration/` (each round's function and its result). Ideas: `ideas/`.
