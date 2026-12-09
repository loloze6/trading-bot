---
line: 7.c no effect
backtest: 114-03.g2.b2_young-decline-bounce-five-days_1d
idea tested: 114-03.g2.b2_young-decline-bounce-five-days
step 5: no effect
step 6: not profitable enough
mode: one call
explorations: 2
cost: 0.3958 USD
---
## Findings
- **F1:** Inside the falling state, the 5-day return minus holding was positive while the state was young and negative once it aged: +0.79 % in days 1–30 (t 0.92, n 107), +4.23 % in days 31–50 (t 2.54, n 24), −4.05 % in days 51–80 (t −1.87, n 17) and −1.52 % in days 81–120 (t −1.00, n 9); 20-day returns showed the same split (−18.0 % in days 51–80, t −3.70, only n 4). These are uncensored falling periods on the 5-bar grid, with an ordinary t.
- **F2:** The rise over the past 10 days carried on only in young falls: in falls of 50 days or fewer, a 10-day rise was followed by +2.33 % over 5 days (t 2.13, n 64) and +4.72 % over 10 days (t 2.40, n 27). After a 10-day fall the move was flat (+0.55 %, t 0.51, n 67).
- **F3:** In falls older than 50 days, a 10-day fall was followed by a further −4.92 % over 5 days (t −2.54, n 14) and −7.36 % over 10 days (t −2.19, n 6), so aged declines kept sliding, not slowing. This rests on few cases.
- **F4:** The tested forecast did not separate these cases: bars with a positive forecast earned +0.54 % over 5 days (t 0.64, n 138), against +0.16 % (t 0.21, n 157) for the rest. Its youth weight 1/(1 + days into the state) puts almost all its size in the state's first days, where the effect was weakest (+0.79 %, t 0.92), not in days 31–50 where it was largest (+4.23 %).
- **F5:** Across all falling grid cases, only the top fifth of 10-day rises was followed by a clear 5-day gain, +3.03 % (t 2.25, n 54); the four lower fifths ranged from −1.73 % to +0.48 % with every |t| under 1.8, so the response to the rise was not graded below the top fifth.
- **F6:** Young falls in an agitated market gave +2.20 % over 5 days (t 2.14, n 89), against +0.60 % in calm young falls (t 0.64, n 98). Old calm falls gave −2.21 % (t −1.73, n 69).
- **F7:** The result split sharply by year and coin: 2018 gave −2.91 % (t −2.96, n 95) and 2020 gave +3.91 % (t 3.22, n 56). BTC (−0.51 %, n 103) and LTC (−0.69 %, n 125) were negative, while XMR (+4.62 %, t 2.10, n 18) and ZEC (+4.86 %, t 1.62, n 20) were positive. 45 % of falling bars sit in periods already under way when their window starts, so their age is unknown.

## Ideas
- `114-03.g2.b2.c1_young-decline-bounce-ten-days` (from F1, F2, F5): In a falling market, the larger the coin's rise over the past 10 days, the larger its rise over the next 10 days, while the falling state is still young: the bounce carries on in the first weeks of a decline, rather than being given back.
- `114-03.g2.b2.c2_agitated-young-fall-bounce` (from F2, F6): In a falling agitated market, the larger the coin's rise over the past 10 days and the fewer days since its falling state began, the larger its rise over the next 5 days.
- `114-03.g2.b2.c3_aged-decline-keeps-sliding` (from F1, F3, F6): In a falling market, the larger the coin's fall over the past 10 days and the more days since its falling state began, the larger its fall over the next 5 days.

Explorations: `exploration/` (each round's function and its result). Ideas: `ideas/`.
