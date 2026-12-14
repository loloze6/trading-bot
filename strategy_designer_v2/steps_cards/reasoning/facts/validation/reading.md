# The facts step on v8: the reading (2026-12-14; `../v8_run/`)
| Expected (`expected.md`) | Happened |
|---|---|
| 1. pieces add up; 973 losing days of 2,174 | met: the code check passed; 973 of 2,174 |
| 2. one episode by hand | met: 2017-03-16 to 03-18, depth 13.18 % and −13.62 points from the high to the low, by hand and in the file |
| 3. two runs identical | met: days.csv, facts.json, facts.md identical (the second run deleted after the check) |
| 4. no final coin, no day after 2021-12-31; 15 coins, 3 in 2016 to 15 in 2021 | met |
| 5. about 40 % of coin-days without a market type | met: 41 %, shown in the coverage line |
| 6. readable, nothing explained | met after two fixes made during the reading: "episodes with a loss there" counted the episodes where a strategy was present (130 for all), now those where it lost; an episode's points were summed to the recovery (near zero), now from the high to the low |
