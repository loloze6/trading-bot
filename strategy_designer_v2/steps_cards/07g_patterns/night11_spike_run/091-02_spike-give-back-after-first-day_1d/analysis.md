---
line: 7.g patterns
backtest: 091-02_spike-give-back-after-first-day_1d
idea tested: 091-02_spike-give-back-after-first-day
step 5: no effect
step 6: not profitable enough
mode: one call
explorations: 2
cost: 0.4022 USD
---
## Findings
- **F1:** In falling markets the tested short has no edge at any size of rise. The 3-day unusual move after the day is +1.02 % (t 0.74, 60 cases) for rises of 1 to 2 usual moves and +0.87 % (t 0.26, 30 cases) for rises above 2, in the coin's favour. So the coins kept rising rather than giving back, and the step-5 size (+0.19 %, t 0.68) is 0.6 times the 0.32 % cost of a trade.
- **F2:** In falling markets the leg from the day after the rise to 4 days after it tilts slightly towards continuation, not give-back. On up days above 0.5 usual moves, its correlation with the rise's size is +0.134 over about 237 cases, a t of about 2.1, which does not stand out among the ~20 tables examined.
- **F3:** The book's trades lose more the larger the rise they short. Mean net trade return is −2.43 %, −3.37 % and −4.13 % for the low, middle and high third of entry forecast (543 to 544 trades each). This is in summed trade returns, not the book's daily returns.
- **F4:** The only clear bar pattern in falling markets is a rebound, not a short. After a down day below −2 usual moves the next 3 days gain +4.24 % unusual (t 2.05, 29 cases). That situation is already held by the 16 falling-agitated long strategies on the map.
- **F5:** Weekday effects do not hold as a pattern. In falling markets the day after a Saturday gains +0.59 % (t 3.08, 466 cases), but only in 2018 (t 3.14) and 2021 (t 2.50); other years have t from −1.03 to 1.40, and across all markets the Saturday effect is absent (t −2.67 to 0.77 by year).
- **F6:** Neither the shape of the rise day nor where it sits in the range changes the outcome. In falling markets, up days above 0.5 usual moves show 3-day unusual moves of about −2 % to +1.4 % across upper-wick and 30-day-range-position bins, with every |t| under 1.7. Volume bins on rises above 1 usual move show the same, with every |t| under 1.3.
- **F7:** The book lost in most windows and years. Its mean daily return is negative in 12 of 18 windows and 5 of 6 years, as low as −0.289 % a day in w13. Its Sharpe is −0.50, and even with one window left out the best is −0.64.

## Ideas
- No ideas: Across forecast bins, horizons, wick, range position, volume, 20-day depth, weekday, year and the book's trades, no short-side pattern stands out against the number of angles examined. The continuation hint (F2, t about 2.1) and the Saturday effect (F5, held in only two years) are too weak to count. The one solid pattern, the rebound after a large fall (F4), is already held by the falling-agitated long strategies.

Explorations: `exploration/` (each round's function and its result). Ideas: `ideas/`.
