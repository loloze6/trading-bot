---
line: 7.c no effect
backtest: 138-01_choppy-fall-volume-compound-rebound_1d
idea tested: 138-01_choppy-fall-volume-compound-rebound
step 5: no effect
step 6: profitable enough
mode: one call
explorations: 2
cost: 0.4094 USD
---
## Findings
- **F1:** At the plan's 2-day horizon, in choppy markets, the fall and the volume do not multiply. Over 474 down-day cases, with day-clustered t, the product term has coefficient -0.0062 (t -0.75), while the fall alone (0.0200, t 1.55) and the volume ratio alone (0.0156, t 1.40) carry the positive sign. The additive fit gives fall 0.0120 (t 1.61) and volume ratio 0.0097 (t 1.28).
- **F2:** Over the next day the compounding does show. Over 975 choppy down-day cases, the product's coefficient is 0.0065 (t 3.68), and the fall alone (-0.0002, t -0.04) and the volume ratio alone (-0.0022, t -0.51) add nothing beside it. The largest third of falls on the heaviest third of volume ends +1.99 % above the coin's drift the next day (186 cases, 123 days, t 2.50).
- **F3:** The 2-day rebound sits only in the largest falls, and among those volume works like a gate rather than a multiplier.
- **F4:** The effect belongs to the choppy market. Large falls on the heaviest third of volume give over 2 days:
- **F5:** Inside the choppy market, the large-fall rebound is strongest when the coin is agitated. Over 2 days it is +3.94 % in agitated (47 cases, t 2.05), +1.78 % in calm (59 cases, t 1.27) and +0.34 % in unknown agitation (52 cases, t 0.28).
- **F6:** The rebound on large choppy falls with middle or heavy volume rests on a few coins and years.
- **F7:** Taken together, choppy down days give only +0.48 % above drift over 2 days (474 cases, 298 days, t 0.80). The same figure is +0.40 % over 1 day (t 1.16) and -0.51 % over 5 days. A broad dip-buy in chop has no edge; what there is lies in the large falls.

## Ideas
- `138-01.c1_choppy-compound-rebound-next-day` (from F2, F1, F4): In a choppy market, after a down day, the rise over the next day grows with the day's fall measured in its 20-day swing multiplied by the day's volume against its 20-day average volume: a large fall on heavy volume rebounds much more the next day than a large fall on ordinary volume or a small fall on heavy volume.
- `138-01.c2_choppy-agitated-heavy-fall-rebound` (from F5, F3, F4): In a choppy, agitated market, after a down day, the rise over the next two days grows with the day's fall measured in its 20-day swing multiplied by the day's volume against its 20-day average volume. A large fall on heavy volume rebounds much more than a large fall on ordinary volume or a small fall on heavy volume.
- `138-01.c3_choppy-fall-plus-volume-rebound` (from F1, F3, F4): In a choppy market, after a down day, the rise over the next two days grows with the day's fall measured in its 20-day swing plus the day's volume against its 20-day average volume. The largest falls on heavier-than-quiet volume rebound the most, and quiet falls the least.

Explorations: `exploration/` (each round's function and its result). Ideas: `ideas/`.
