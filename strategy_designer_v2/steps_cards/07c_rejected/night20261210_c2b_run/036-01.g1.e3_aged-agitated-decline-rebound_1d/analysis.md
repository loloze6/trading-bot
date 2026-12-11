---
line: 7.c no effect
backtest: 036-01.g1.e3_aged-agitated-decline-rebound_1d
idea tested: 036-01.g1.e3_aged-agitated-decline-rebound
step 5: no effect
step 6: not profitable enough
mode: one call
explorations: 2
cost: 0.3909 USD
---
## Findings
- **F1:** The idea's gradient is absent: in falling agitated bars (explore half, 42 non-overlapping 5-day cases, 34 of them LTC), the slope of the 5-day excess return on days in the regime has t 1.06, the age quartiles run -0.6 %, +1.6 %, +7.4 %, +4.9 % (not monotonic), and the full test gives slope t 0.13 on 362 cases with an unusual move of +0.02 % (t 0.02, 83 days).
- **F2:** At short horizons the age effect points the other way: the youngest quartile of the stretch rose +2.9 % over 1 day (t 1.53) and the oldest +0.4 % (t 0.33), with an age slope t of -1.33 at 1 day and -0.73 at 3 days.
- **F3:** What the market did instead in falling agitated bars was a level shift, not a graded one: every case beat the coin's mean, by +2.2 % over 1 day (t 2.94), +3.3 % over 3 days (t 2.74) and +3.2 % over 5 days (t 2.05). Falling calm bars ran -1.0 % over 5 days, choppy agitated +0.7 % and rising agitated +1.1 %. The full data does not keep this level shift (+0.02 % unusual move), so it is a feature of the explore half.
- **F4:** In falling agitated bars the one-day move graded the next day as the brief says. Split by the day's return against its 20-day swing, from the biggest fall to the biggest rise, the next-day excess was +3.9 % (t 2.35), +4.9 % (t 2.15), +0.0 % and -0.1 % (9 cases each), with a fall-size slope t of 1.38 at 1 day.
- **F5:** The brief's 3-day and 5-day gradient is not there: the fall-size slope t is 0.13 at 3 days and -0.98 at 5 days, and the biggest-rise quartile beat the biggest-fall quartile over 5 days (+11.7 %, t 2.64, against +5.0 %, t 1.19).
- **F6:** The pattern is specific to falling agitated markets. Among agitated bars, the biggest-fall quartile's 3-day excess was +3.5 % in falling (11 cases), +0.7 % in choppy (11) and -1.2 % in rising (30).
- **F7:** The evidence is thin and uneven. Only 3 coins ran in the explore half (LTC 34 cases, XMR 6, ETH 2), and window w14 went against it at 5 days (-0.5 %, t -0.28) while w10, w13 and w17 were positive.

## Ideas
- `036-01.g1.e3.c1_agitated-fall-next-day-rebound` (from F4, F5, F6): In a falling, agitated market, the larger a coin's one-day fall against its usual daily swing over the past 20 days, the larger its rise over the next day.

Explorations: `exploration/` (each round's function and its result). Ideas: `ideas/`.
