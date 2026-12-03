---
line: 7.c no effect
backtest: 064-01.g2.c1_early-phase-volume-growth-fades_1d
idea tested: 064-01.g2.c1_early-phase-volume-growth-fades
step 5: no effect
step 6: not profitable enough
mode: one call
explorations: 2
cost: 0.4184 USD
---
## Findings
- **F1:** The tested short side lost money. In rising agitated markets on the 5-day grid, cases where 30-day volume had grown against the 30 days before still beat the coin's drift by +1.21 % (43 cases, 40 days, short gain t -0.61), and shrunk-volume cases beat it by +2.94 % (78 cases, t -1.43). The market kept rising after volume growth; it only rose less than after shrinkage (Spearman rho -0.14 at 5 days, -0.18 at 10 days, -0.22 at 20 days; 121, 58 and 26 cases).
- **F2:** The loss sits in long-running phases. Grown-volume cases more than 41 days into the combined rising agitated state ran +4.54 % above drift over 5 days (30 cases, 27 days, short t -2.41) and +6.12 % over 10 days (14 cases). Grown-volume cases within the first 41 days fell -6.50 % against drift over 5 days (13 cases, 13 days, short t +1.56) and -13.59 % over 10 days (7 cases, t +1.38).
- **F3:** Inside that early phase the relation is graded the idea's way. Volume growth's standardised value against the 5-day excess return has rho -0.39 when the state is 41 days old or less (31 cases), and +0.10 after (90 cases). The plan's own active cases on the explore grid (the first ~3 weeks only, 11 cases) gave rho +0.30. The plan's "fresh" cut was narrower than where the fall shows.
- **F4:** Among grown-volume cases, the size of the growth matters. The top third (mean log growth 0.81) fell -5.10 % against drift over 5 days (14 cases). The middle and lower thirds (0.27 and 0.08) rose +4.76 % and +3.77 %. Only a sharp volume jump precedes a fall.
- **F5:** The pattern differs from rising calm markets. There, grown volume was followed by more rise than shrunk volume (+2.96 % vs +0.41 % at 5 days, Welch t +1.17, 117 cases). In rising agitated markets the ordering is the brief's (+1.21 % vs +2.94 %). The lowest-volume quartile carries most of the rise (+7.21 % against drift, 31 cases; the other three quartiles +0.29 % to +0.93 %).
- **F6:** The tested book's size was too small to cover the cost of a trade. Its unusual move was +0.33 % per 5-day case (t 0.35, 126 days) against a 0.29 % cost. The early-phase grown-volume move in F2 (-6.5 % over 5 days, -13.6 % over 10) is twenty or more times that cost, but on few cases. All these sub-samples are small (7 to 31 cases); the age is counted from the state's start inside each window.

## Ideas
- `064-01.g2.c1.c1_early-phase-volume-growth-falls` (from F2, F3, F6): In a rising, agitated market, the more a coin's total volume over the last 30 days has grown against the 30 days before, the lower its return over the next 10 days, only while the coin entered this market within the last six weeks.
- `064-01.g2.c1.c2_volume-surge-fades-rising-market` (from F4, F1, F5): In a rising, agitated market, the larger the jump in a coin's total volume over the last 30 days against the 30 days before, the lower its return over the next 5 days.

Explorations: `exploration/` (each round's function and its result). Ideas: `ideas/`.
