---
line: 7.c no effect
backtest: 040-01.g1_falling-agitated-fall-rebound_1d
idea tested: 040-01.g1_falling-agitated-fall-rebound
step 5: no effect
step 6: not profitable enough
mode: one call
explorations: 2
cost: 0.4215 USD
---
## Findings
- **F1:** In falling agitated bars on the explore windows, the effect sits in the large falls. Days that fell more than one usual daily swing (z < −1) were followed by a next-day excess return of +1.81 % (t 1.96 by day, 32 cases). Smaller falls (−1 < z < 0) gave +0.30 % (t 0.62, 130 cases), and up days gave +0.28 % (t 0.68, 196 cases).
- **F2:** The test barely measured those large falls, because the book was in a position on 94 % of the small falls (130 cases, mean forecast 9.7, mean position 0.32) against 32 large-fall days (forecast capped at 20, mean position 0.64). The forecast is standardised against its own last 60 values and clipped at 0, so it puts sizeable longs on falls of under one usual swing, where no rebound shows. This explains the plan's main t of 0.74 and its slope of −1.0e-05.
- **F3:** Over two days on a non-overlapping grid, falling agitated days with z < −1 gained +6.04 % excess (t 1.72, 14 cases); small falls gave −0.03 % (t −0.03, 62 cases). On the down days, the next-day excess return rose with the size of the fall at 1.23 % per usual swing (t 1.75, 162 cases).
- **F4:** The rebound after a large fall follows agitation, not the trend:
- **F5:** The large-fall rebound in falling agitated points the same way in every coin and every year, though each group is thin:
- **F6:** The rebound is not monotone at the extreme. Falls beyond 1.5 usual swings gave only +0.52 % (t 0.22, 8 cases), and the 2 falls beyond 2 swings gave −0.80 %. Most of the gain comes from falls of 1 to 1.5 swings, so the sample at the tail is too thin to tell.
- **F7:** The move at stake per large-fall case (+1.8 % next day, about +6 % over 2 days) is several times the 0.34 % cost of a trade. The book's total move per case was +0.29 % (0.9 times the cost) only because it was diluted by the small falls.

## Ideas
- `040-01.g1.c1_big-fall-two-day-rebound` (from F1, F2, F3, F5, F7): In a falling, agitated market, the larger a coin's one-day fall measured in its usual daily swings, the larger its rise over the next two days.
- `040-01.g1.c2_absolute-scaled-fall-rebound` (from F1, F2, F4, F7): In a falling, agitated market, the larger a coin's one-day fall compared with its usual daily swing, the larger its rise over the next day, with the size of the fall counted in usual daily swings on its own and not against the coin's recent falls.

Explorations: `exploration/` (each round's function and its result). Ideas: `ideas/`.
