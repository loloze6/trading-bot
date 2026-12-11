---
line: 7.g patterns
backtest: 040-02.g1_falling-agitated-fall-rebound_1d
idea tested: 040-02.g1_falling-agitated-fall-rebound
step 5: no effect
step 6: not profitable enough
mode: one call
explorations: 2
cost: 0.3700 USD
---
## Findings
- **F1:** In falling agitated bars of the explore half (395 coin-days on 216 days, 4 coins), the fifth of days with the largest one-day falls (falls of about 2.5 % to 16 %) were followed by a next-day return 1.49 % above the coin's normal drift (t 2.97, 78 cases). The other four fifths, from small falls to rises of 3 % or more, sat between -0.25 % and +0.35 % (t between -0.49 and 0.69). So the rebound is not proportional to the fall: it appears only in the tail, which is why a linear forecast in the fall found a slope t of 0.09.
- **F2:** Measured against the coin's recent swing (the day's return over its prior 20-day standard deviation), the fifth of days with the deepest falls (below about -0.44 standard deviations, down to -3.5) was again the only fifth with a clear rebound: +1.26 % next-day excess (t 2.30, 66 cases), against +0.01 % to +0.54 % in the other fifths (t 0.02 to 0.85). The tail effect therefore holds whether the fall is read in percent or in units of the coin's own swing.
- **F3:** Per case, the tail rebound of +1.49 % (F1) is about 4.4 times the 0.34 % cost of one trade. The tested linear book's whole-sample total move was +0.32 %, only 1.0 times that cost. Concentrating the position on the largest falls is what could turn the idea's move into one that pays.
- **F4:** Of roughly 100 group means examined, the only other cell standing out at t above 3 was days 4 % to 11 % below the 20-day high. These had +2.22 % next-day excess (t 3.24, 68 cases) and +7.9 % over 5 days (t 2.76, 14 cases). The neighbouring groups are flat or negative (deeper falls +0.62 %, nearest the high -0.60 %), so the pattern is not graded and cannot be told from chance across that many looks.
- **F5:** Weekday, year, coin and window gave no consistent pattern. Weekday means ran from -1.50 % to +1.65 % with about 55 cases each, and the window means ran from -0.29 % to +1.11 %, all positive or near zero. The volume, close-location and day-range groups reached t around 2 only in single, non-graded fifths, which is about what chance gives over this many cells.

## Ideas
- `040-02.g1.g1_falling-agitated-outsized-fall-rebound` (from F1, F2, F3): In a falling, agitated market, a coin's one-day fall is followed by a rise over the next day that grows faster than the fall itself: a fall several times the coin's usual daily swing (its standard deviation over the past 20 days) brings a rebound far larger than a fall of one usual swing, and small falls bring almost none.

Explorations: `exploration/` (each round's function and its result). Ideas: `ideas/`.
