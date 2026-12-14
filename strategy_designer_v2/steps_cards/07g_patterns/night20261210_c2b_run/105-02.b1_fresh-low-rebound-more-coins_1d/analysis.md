---
line: 7.g patterns
backtest: 105-02.b1_fresh-low-rebound-more-coins_1d
idea tested: 105-02.b1_fresh-low-rebound-more-coins
step 5: no effect
step 6: not profitable enough
mode: one call
explorations: 2
cost: 0.3751 USD
---
## Findings
- **F1:** In the explore windows, falling agitated markets gave only 79 non-overlapping 5-day grid cases (ATOM 10, ETH 19, LTC 33, XMR 17), so the brief's effect has little room to show here.
- **F2:** The tested grading points the idea's way but is not distinguishable from chance: days since the 30-day low against the coin-scaled 5-day excess return has slope t -1.73, -1.55, -1.43, -1.34 and -1.03 on the five possible grid offsets (76 to 79 cases each); none reaches 2, and the five grids reuse the same bars.
- **F3:** The freshest-low buckets look large only on overlapping samples, so they are not independent evidence: mean 5-day excess +9.0 % for a low set that day (10 bars), +5.6 % for 1 to 2 days (15), +4.8 % for 3 to 6 days (31), +3.8 % for 7 to 14 days (58) and +1.7 % for 15 to 29 days (184).
- **F4:** None of the other situations tried stands out after testing 14 of them; the largest is the 20-day swing, top third against bottom third Welch t -1.95 with slope t -1.14, and its offsets run from -1.14 to +0.07. The rest stay within |t| 1.8 or flip sign across grid offsets: the day's close location from +1.26 to -1.80, the volatility-scaled one-day return from +1.67 to -1.99.
- **F5:** The next day's return on all 302 to 394 coin-days in the regime is graded by none of these features (slope t from -1.54 to -0.08).
- **F6:** The regime's own 5-day excess over the coins' normal drift is +1.53 % per case (t 1.37, 79 cases), and on the regime's coin-days the book earned 0.244 % a day against the coin's 0.608 % (394 coin-days), so the book trails holding in the regime because its sizing holds less than the full coin.
- **F7:** The weekday splits rest on 8 to 13 cases each (Tuesday +12.7 % on 11 cases, Thursday -5.7 % on 8 cases), which is too few to be more than noise.

## Ideas
- No ideas: Across the low's recency, depth from the low, bounce size, recent returns, volatility, close location, range, volume, down-day runs, weekday and next-day returns in falling agitated markets (79 independent cases), no pattern beyond the tested idea's own weak lean (t at most -1.73) stands apart from chance.

Explorations: `exploration/` (each round's function and its result). Ideas: `ideas/`.
