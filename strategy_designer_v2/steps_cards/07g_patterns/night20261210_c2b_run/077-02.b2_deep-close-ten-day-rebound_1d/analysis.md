---
line: 7.g patterns
backtest: 077-02.b2_deep-close-ten-day-rebound_1d
idea tested: 077-02.b2_deep-close-ten-day-rebound
step 5: inconclusive
step 6: not profitable enough
mode: one call
explorations: 2
cost: 0.4122 USD
---
## Findings
- **F1:** Inside falling agitated markets, depth below the 20-day high in 20-day standard deviations does not grade the 10-day excess return. On the 10-day grid the lowest depth tercile earned +9.6 %, the middle +3.9 % and the highest +3.1 % (rho −0.21, n 35). Across the ten grid offsets the mean slope t is −0.34 and the Spearman rho is positive on only 4 of 10 offsets. The tested idea's own signal is flat here, which matches step 5's t of 1.25.
- **F2:** The average daily high-low range of the past 5 days, divided by the 20-day standard deviation of daily returns (rng5_z), is followed by larger excess rises over 10 days.
- **F3:** The one-day version, today's range in 20-day standard deviations, points the same way but is weaker.
- **F4:** A higher 20-day volatility in the regime is followed by smaller 10-day excess returns.
- **F5:** In the regime, the coin's next-day return after the most negative fifth of days was +1.86 % (79 days), against +0.08 % to +0.73 % for the other fifths. This is a one-day rebound after sharp falls, which the regime map already holds in falling agitated long (047-01.b1, 034-01.b2.b1, 041-03).
- **F6:** On the 395 coin-days of the regime the book earned 0.21 % a day against the coin's 0.61 %, with its 1 % and 99 % daily returns at −2.8 % and +4.3 %.
- **F7:** Weekday and window splits show no stable pattern. The 5-day excess return by weekday ranges from −5.7 % to +12.7 % on only 8 to 13 cases each, and the 10-day excess return is positive in 4 of 5 windows.

## Ideas
- No ideas: every idea is a discovery

## Discoveries (off the brief's theme: each becomes a brief, `discoveries/`)
- `077-02.b2.g1_wide-ranges-absorbed-decline-rebound` (from F2, F3, F1): In a falling, agitated market, the wider a coin's daily high-to-low ranges have been over the past 5 days compared with its standard deviation of daily returns over the past 20 days, the larger its rise over the next ten days.

Explorations: `exploration/` (each round's function and its result). Ideas: `ideas/`.
