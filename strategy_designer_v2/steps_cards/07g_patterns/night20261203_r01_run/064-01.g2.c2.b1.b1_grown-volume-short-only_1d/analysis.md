---
line: 7.g patterns
backtest: 064-01.g2.c2.b1.b1_grown-volume-short-only_1d
idea tested: 064-01.g2.c2.b1.b1_grown-volume-short-only
step 5: no effect
step 6: not profitable enough
mode: one call
explorations: 2
cost: 0.4076 USD
---
## Findings
- **F1:** In rising agitated markets the coins rise about as much as usual, so there is no general short edge to build on: the excess over the coin's normal drift is +0.18 % over 5 days (t 0.22, 274 cases), +1.10 % over 10 days (t 0.59, 135 cases) and +0.25 % over 20 days (t 0.06, 62 cases).
- **F2:** The tested short is a loss and carries no timing. The book lost on BTC (-0.32 % a day over 366 days in a position), ETH (-0.21 %, 130 days) and ZEC (-0.13 %, 149 days). Over 20 days its cases fell 3.70 % less than the coins' normal drift, with an unusual move of only -0.43 % (t -0.11).
- **F3:** The best short-side candidates point the right way, but none stands clear of chance across the 32 feature-by-horizon splits tried.
- **F4:** The bars just after a fresh entry into the regime do not fall. In the first 20 days of a regime period whose start is seen inside the window, the 20-day excess is -3.37 % (t -0.47, 15 cases). The -10.9 % (t -1.92, 25 cases) appears only when periods cut by the window's start are added in, and those are not true entries.
- **F5:** The strongest patterns found are on the long side, off this research's short side.

## Ideas
- No ideas: Across 32 feature-by-horizon splits, the weekday returns and the regime-age buckets, no short-side pattern in rising agitated markets reached |t| 2 (the best being wide days at t -1.80 and high volatility at t -1.71). The only patterns that stand out are long-side and continuation, which the regime map already holds in rising agitated (034-01, 034-01.e1, 038-02).

Explorations: `exploration/` (each round's function and its result). Ideas: `ideas/`.
