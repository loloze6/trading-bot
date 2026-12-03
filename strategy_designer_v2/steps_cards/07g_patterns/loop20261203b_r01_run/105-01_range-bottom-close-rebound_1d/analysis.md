---
line: 7.g patterns
backtest: 105-01_range-bottom-close-rebound_1d
idea tested: 105-01_range-bottom-close-rebound
step 5: no effect
step 6: not profitable enough
mode: one call
explorations: 3
cost: 0.5704 USD
---
## Findings
- **F1:** Inside choppy agitated markets the bars show the tested idea's no-effect directly: the 20-day range position has no grading. On the 3-day grid (225 cases) the excess return by quintile from range bottom to top is +1.24 %, +0.26 %, +1.68 %, +2.62 %, −1.05 %. The day-clustered slope t is −0.27.
- **F2:** What does carry a next-day rebound in this regime is a sharp one-day fall measured against the coin's own swing. Here the swing is the day's log return over its 20-day standard deviation (r1z). In the bottom quintile (r1z ≤ −0.66) the next day's excess return is +2.15 %, with t 2.80 clustered by day (144 cases on 110 days). Its total move is +2.48 %, about 9 times the 0.27 % cost of a trade. The other four quintiles have means of +0.21 %, −0.07 %, +0.05 % and +0.02 %.
- **F3:** The rebound is graded and steepest at the extreme. Splitting the falling days (r1z < 0) into quartiles gives a next-day excess of +3.43 % (t 3.70, 83 cases) for falls beyond −0.94 swings. The next quartiles give +0.15 % (t 0.21) and +0.03 % (t 0.05), and the mildest falls give +1.20 % (t 1.85).
- **F4:** The sharp-fall rebound is broad, not one episode. It is positive in 9 of 10 windows; the exception is w4 at −0.03 %. All 6 coins with cases are positive, between +1.67 % and +2.59 %. By year it ranges from +2.21 % to +2.90 % in 2018 to 2021, and is −0.03 % in 2017.
- **F5:** The effect is short and specific to the regime. Across all in-regime bars at a 1-day horizon, the slope of the next-day excess on the scaled fall has t −2.36 (720 cases), and on the raw return t −2.58 (762 cases). At a 3-day horizon the scaled slope fades to t −0.42 (238 cases). Outside the regime the slope is −0.0023 (t −1.90, 6370 cases), about a quarter of the −0.0097 inside it.
- **F6:** The sharp-fall effect overlaps with, but is not simply, the low-close effect already held in this regime (077 family). In-regime close location alone has a next-day slope t of −3.10 (768 cases). In a joint regression neither the scaled fall (t −1.02) nor close location (t −0.76) stands alone. Within the sharp-fall quintile, days closing in the bottom 30 % of the day's range rebound no more than the rest (+1.93 % against +2.71 %).
- **F7:** The tested book's best and worst days line up with this pattern. Its 20 best position-days follow days with a mean scaled fall of −1.30 swings, and its 20 worst follow days with −0.21 swings. The book earns when it happens to hold after a sharp fall, not from the range position it was built on.

## Ideas
- No ideas: every idea is a discovery

## Discoveries (off the brief's theme: each becomes a brief, `discoveries/`)
- `105-01.g1_choppy-agitated-sharp-fall-rebound` (from F2, F3, F4, F5, F6, F7): In a choppy, agitated market, the larger a coin's one-day fall measured against its usual daily swing over the past 20 days, the more it rises over the next day. A fall of about one usual swing or more is followed by the largest rise, and a small fall by little.

Explorations: `exploration/` (each round's function and its result). Ideas: `ideas/`.
