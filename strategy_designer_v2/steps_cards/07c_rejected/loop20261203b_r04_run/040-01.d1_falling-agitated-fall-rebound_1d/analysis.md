---
line: 7.c no effect
backtest: 040-01.d1_falling-agitated-fall-rebound_1d
idea tested: 040-01.d1_falling-agitated-fall-rebound
step 5: no effect
step 6: not profitable enough
mode: one call
explorations: 2
cost: 0.4096 USD
---
## Findings
- **F1:** Inside falling agitated markets the next-day excess return is flat or zero after small falls and large only after large ones. Falls of 1 to 1.5 usual daily swings below the coin's 60-day mean return gave +3.04 % (15 cases, 10 days, day-clustered t 4.40). Falls of 0.5 to 1 swing gave +2.17 % (37 cases, t 1.74). Falls under 0.5 swing gave +0.71 % (94 cases, t 0.94). Up days gave -0.05 % (233 cases, t -0.13).
- **F2:** The tested forecast puts most of its positions on the falls that do not rebound. Its 0-to-6 forecast bars (109 cases) earned -0.01 % and -0.23 %, against +1.62 % / +2.21 % / +1.86 % for its 6–10, 10–15 and 15–20 bars (t 1.75, 2.12, 1.77). Step 5's linear slope over 2,407 in-regime bars, most of them at forecast 0 or small, therefore reads t 0.61 and an unusual move of +0.01 % per case.
- **F3:** The rebound lasts beyond the plan's one-day horizon. After falls of more than half a usual swing, the 2-day excess return is +3.47 % (52 cases, 29 days, t 3.35). On the non-overlapping grid, the rank correlation of fall size with excess return is 0.14 at 1 day (p 0.05), 0.30 at 2 days (p 0.004) and 0.39 at 3 days (p 0.004), then -0.04 at 5 days.
- **F4:** The rebound is tied to agitation, as the brief's reason says. Falls of more than half a swing in falling calm markets gave only +0.37 % the next day (180 cases, 133 days, t 0.81). Falls of more than one swing gave -0.02 % in falling calm (89 cases), against +2.93 % in falling agitated (16 cases, t 5.14) and +3.29 % in choppy agitated (47 cases, t 2.46).
- **F5:** The effect points the same way on every coin but its strength is uneven over time. Falls of more than half a swing next-day:
- **F6:** The book's profit comes from the large falls only, and their move clears the cost of a trade. Its summed position returns were +35.1 % on falls of 1 to 1.5 swings (234 bps per bar) and +35.3 % on falls of 0.5 to 1 swing (95 bps). Falls under half a swing added only +14.4 % at 15 bps per bar. A large-fall case moves +2 % to +3.5 %, roughly 6 to 10 times the 0.33 % cost of a trade, against a total move of +0.11 % (0.3 times the cost) for the tested idea's average case.

## Ideas
- `040-01.d1.c1_big-agitated-fall-two-day-rebound` (from F1, F2, F3, F6): In a falling, agitated market, the larger a coin's one-day fall measured against its usual daily swing over the past two months, the larger its rise over the next two days, the rise growing faster than the fall so that the biggest falls carry nearly all of it.
- `040-01.d1.c2_swing-scaled-fall-next-day-rebound` (from F1, F2, F4, F5, F6): In a falling, agitated market, the larger a coin's one-day fall measured against its usual daily swing over the past two months, the larger its rise over the next day, the rise growing faster than the fall.

Explorations: `exploration/` (each round's function and its result). Ideas: `ideas/`.
