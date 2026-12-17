---
line: 7.g patterns
backtest: 133-03.g1_day-turn-move-reverses_1h
idea tested: 133-03.g1_day-turn-move-reverses
step 5: confirmed
step 6: not profitable enough
mode: one call
explorations: 2
cost: 0.4199 USD
---
## Findings
- **F1:** The day-turn signal's size is far below the cost of trading it: on all windows the faded 4-hour move earns +0.13 % per case over 8 hours (t 3.44, 3542 days), against 0.31 % for a buy and a sell, and the book lost -15.8 % a year (Sharpe -0.94); in the explore half the day-turn slope is weak (5.2 bps per unit, t 0.49, 7771 cases).
- **F2:** At the UTC day turn, a coin whose 24-hour return is in the lowest fifth relative to its usual 24-hour move (mean -1.73 usual moves) rose +146 bps over the next 24 hours (t 4.72, 1548 cases, not clustered by day and not drift-adjusted). The middle fifth earned -0.4 bps and the highest fifth +20 bps (t 0.94). The rebound follows the fall and does not mirror after a rise, and at 146 bps per case it is about 4.7 times the 0.31 % cost.
- **F3:** Inside the day-turn cases, the fade works where the market is calm (slope 16.8 bps, t 2.66, 2278 cases; top fifth of moves +62 bps directional over 8 hours, twice the 0.31 % cost) and not where it is agitated (slope 2.9 bps, t 0.19, 1721 cases; top fifth -21 bps).
- **F4:** Inside the day-turn cases, the fade also works in a choppy trend (slope 31.6 bps, t 2.24, 2019 cases; top fifth +63 bps directional) and not in a rising one (slope -10.9 bps, t -0.58, 2842 cases).
- **F5:** By the hour at which the 4-hour move closes, fading it over the next 8 hours paid most for moves closing at 01:00 to 03:00 UTC (slopes 17.5, 24.3 and 15.3 bps; t 2.04, 1.83 and 1.98; top fifth +68, +47 and +35 bps). Moves closing at 05:00 to 08:00 UTC instead continued (slopes -9.9 to -17.6 bps, t -0.83 to -1.76; top fifth -31 to -40 bps). With 24 hours tested, no single hour stands out on its own, but the block pattern is consistent with a late-night overshoot followed by Asian-session continuation.
- **F6:** The book's daily return by weekday ranged from Thursday +14 bps (t 3.35) to Wednesday -9 bps (t -2.15), over about 1330 days each. With seven weekdays looked at and no link to the idea, I read this as noise and draw no idea from it.

## Ideas
- `133-03.g1.g2_calm-day-turn-move-reverses` (from F3, F1): In a calm market, a coin's move over the four hours ending at the turn of the UTC day is followed by an opposite move over the next eight hours, larger the larger that move is compared with the coin's usual four-hour move.
- `133-03.g1.g3_choppy-day-turn-move-reverses` (from F4, F1): In a choppy market, a coin's move over the four hours ending at the turn of the UTC day is followed by an opposite move over the next eight hours, larger the larger that move is compared with the coin's usual four-hour move.
- `133-03.g1.g4_deep-night-move-reverses` (from F5, F1): A coin's move over the four hours ending one to three hours after the turn of the UTC day (the deepest quiet hours) is followed by an opposite move over the next eight hours, larger the larger that move is compared with the coin's usual four-hour move.

## Discoveries (off the brief's theme: each becomes a brief, `discoveries/`)
- `133-03.g1.g1_day-turn-daily-fall-rebound` (from F2, F1): At the turn of the UTC day, a coin whose return over the past 24 hours is a fall rises over the next 24 hours, more the larger that fall is compared with the coin's usual 24-hour move.

Explorations: `exploration/` (each round's function and its result). Ideas: `ideas/`.
