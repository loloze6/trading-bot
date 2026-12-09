---
line: 7.c no effect
backtest: 114-03.g1.g1.b1_choppy-slide-on-more-coins_1d
idea tested: 114-03.g1.g1.b1_choppy-slide-on-more-coins
step 5: no effect
step 6: not profitable enough
mode: one call
explorations: 2
cost: 0.4567 USD
---
## Findings
- **F1:** Inside the choppy regime, a deeper 20-day fall is not followed by a deeper 10-day fall: on 122 non-overlapping falling cases the slope of the 10-day excess return on the 20-day return is +0.040 (t 0.38). The terciles do not line up either: deepest third −3.0 %, middle −5.8 %, shallowest −0.8 %. Step 5 found the same, with slope t −1.24 over 357 cases and an unusual move of +0.30 % (t 0.32), which is 1.0 times the 0.30 % cost of a trade.
- **F2:** What the market did in choppy falls was a level drift, not a graded one. The mean 10-day excess return of choppy falls is −3.2 %, and it holds in 5 of 6 years and 9 of 10 coins. It is strongest in calm choppy (−5.2 %, t −3.04, n 43) and in choppy stretches that came out of a rising state (−4.6 %, t −3.28, n 90). Within each of these the depth of the past fall still grades nothing (slopes −0.002, t −0.01 and −0.065, t −0.59).
- **F3:** Choppy stretches that just left a rising state fall more the younger they are. The 10-day excess return is −5.5 % in their first 10 days (n 51), −2.8 % in days 10–20 (n 42) and −1.9 % in days 20–40 (n 18). The slope on age is weak once cases of the same day are taken together (t 0.87, 114 cases, 56 days), and the youngest cases also carry the deepest past falls (mean 20-day return −22 % against −7 %).
- **F4:** The choppy regime does show momentum, but it lives on the rise side. Over both sides the slope of the 10-day excess return on the 20-day return is +0.095 (t 2.29 with same-day cases together, 217 cases, 99 days). On rises alone it is +0.171 (t 3.02, 95 cases), while on falls alone it is +0.040 (t 0.38). So the tested short side measured the half without the effect.
- **F5:** The brief's own situation, the age of a falling state, points the other way from the brief: older falling states fall more, not less. The 10-day excess return is −0.1 % at age ≤20 days, +3.0 % at 20–40, −0.5 % at 40–60 and −4.2 % at 60–100. With same-day cases together, the slope of the 5-day excess return on age is −0.00072 (t −1.88, 335 cases) for all falling states. It is −0.00087 (t −2.14, 176 cases, 64 days) in falling calm states, and −0.00087 (t −2.48) when the past 20 days fell.
- **F6:** The age effect in falling states is not uniform. In falling agitated states the 10-day slope on age is positive (+0.0028, t 2.05, 74 cases), so there young declines fall more, as the brief says. By period, falling states with age >40 fell more than younger ones up to 2019 (−4.2 % against −2.1 % over 10 days). From 2020 both ages rose against holding (+4.3 % and +6.9 %, only 14 old cases).

## Ideas
- `114-03.g1.g1.b1.c1_aged-calm-decline-keeps-falling` (from F5, F6): In a falling, calm market, the longer the coin has been in its falling state, the larger its fall over the next 5 days.
- `114-03.g1.g1.b1.c2_young-agitated-decline-slides` (from F6, F5): In a falling, agitated market, the fewer days the coin has been in its falling state, the larger its fall over the next 10 days.
- `114-03.g1.g1.b1.c3_fresh-chop-after-rise` (from F2, F3): In a choppy market that the coin entered from a rising state, the fewer days since it left the rising state, the larger its fall over the next 10 days.

Explorations: `exploration/` (each round's function and its result). Ideas: `ideas/`.
