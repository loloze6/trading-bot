---
line: 7.c no effect
backtest: 122-01_young-deep-fall-rebound_1d
idea tested: 122-01_young-deep-fall-rebound
step 5: no effect
step 6: not profitable enough
mode: one call
explorations: 2
cost: 0.4206 USD
---
## Findings
- **F1:** The test found no effect: the tested forecast's unusual move is -0.18 % per case over 5 days (t -0.22, 155 days, strength -0.008), and its total move of +0.26 % is 0.8 times the 0.34 % cost of a trade, yet on the 5-day grid all falling-agitated bars still rose more than usual, by +1.53 % (t 1.37, 79 cases), so the market did rise here, just not where the forecast pointed.
- **F2:** What drives the rebound is the leg's depth in usual swings. Over 5 days the excess return grows from +0.96 % in the shallow third (t 0.42, 17 days) to +2.11 % in the middle third and +3.77 % in the deep third (t 1.48, 14 days, strength 0.29). Over 10 days the deep third rises +11.1 % above drift (t 2.03, 8 days, strength 0.61) against +1.0 % for the shallow third, and over 3 days the deep third rises +2.17 % (t 1.92, 23 days).
- **F3:** The leg's age works against the brief, not for it. Every deep-third case at 5 days comes from a leg 41 days old or more. Age correlates positively with the excess return: Spearman +0.14 at 3 days, +0.18 at 5 days, +0.28 at 10 days. Legs 0 to 15 days old gave +0.94 % (3 cases) and -0.12 % (5 cases) over 5 days, against +2.13 % for legs 41 days old or more (42 cases).
- **F4:** Among old legs (41 days or more) the rise over 5 days still grows with depth: -1.45 % for shallow (4 cases), +0.55 % for middle (15 cases), +3.77 % for deep (23 cases). Over 10 days it goes from -10.5 % (2 cases) to +1.1 % (8 cases) to +11.1 % (12 cases).
- **F5:** Dividing depth by age weakens the signal. The tested forecast's rank correlation with the excess return is +0.20 at 5 days and +0.18 at 10 days, against +0.22 and +0.30 for depth alone.
- **F6:** The deep-leg rebound rests on a small, concentrated sample. Over 5 days LTC gave +3.2 % (13 cases), XMR +6.5 % (5), ATOM +5.5 % (4) and ETH -9.5 % (1). By year, 2021 gave 19 cases at +4.4 % and 2020 gave 3 at +4.2 %. Two of 3 windows were positive.
- **F7:** The deep third's total move covers the cost several times over: +5.27 % per case over 5 days and +14.3 % over 10 days, against 0.34 % for a trade. A book built on depth alone would not be held back by cost the way the tested forecast was.

## Ideas
- `122-01.c1_deep-leg-rebounds-regardless` (from F2, F3, F4, F5, F7): In a falling, agitated market, the deeper a coin's current leg down below its highest close of the last 90 days, measured in its usual daily swings (its 30-day standard deviation of daily returns), the more the coin rises over the next 10 days, however long the leg has lasted.
- `122-01.c2_old-deep-leg-rebounds` (from F3, F4, F2): In a falling, agitated market, the deeper a coin's current leg down below its highest close of the last 90 days, in units of its 30-day standard deviation of daily returns, and the more days since that high, the more the coin rises over the next 10 days.

Explorations: `exploration/` (each round's function and its result). Ideas: `ideas/`.
