---
line: 7.g patterns
backtest: 135-02_choppy-agitated-two-day-rise-reversal_1d
idea tested: 135-02_choppy-agitated-two-day-rise-reversal
step 5: inconclusive
step 6: not profitable enough
mode: one call
explorations: 2
cost: 0.4057 USD
---
## Findings
- **F1:** The book's loss comes almost entirely from one coin-window: in w4 (LTC only) the book had 80 days with a non-zero return, a mean of -4.08 % a day and a standard deviation of 20.3 %, with short allocations reaching -2.15. Every other window's mean lay between -0.15 % and +0.25 % a day with standard deviations under 1 %. LTC's summed position gain was -2.13, against -0.74 for ADA and under 0.1 in size for each other coin. The book's failure says more about one squeezed short in one window than about the idea.
- **F2:** In choppy agitated bars, on a non-overlapping 5-day grid, both sides of a large two-day move reversed. After a two-day fall of more than one usual two-day move (z < -1), the next 5 days ran +5.4 % above the coin's mean (t 2.03, 7 cases on 7 days). After a two-day rise of the same size (z > 1), they ran -6.4 % (t -1.85, 10 cases on 10 days). No other regime showed both sides reversing at 5 days.
- **F3:** The 10-day effect grows with the size of the move but is not yet sure. In choppy agitated bars the slope of the 10-day excess return on the scaled two-day move was -0.058 (t -1.76, 36 cases), in the idea's direction, and step 5's own slope t was 1.86 on 93 cases. The per-case total move was +0.21 %, under the 0.31 % cost of a trade, while the unusual move was +1.16 %. Including the fall side would add a long leg where the drift (-0.95 % against the short) would no longer work against the bet.
- **F4:** Outside choppy agitated, large two-day moves continued rather than reversed, but this is already held:
- **F5:** The next day after a Tuesday close in choppy agitated bars ran +2.7 % above the coin's mean (t 2.80, 68 cases), but this is weak given how many cells were checked:

## Ideas
- `135-02.g1_choppy-agitated-five-day-fade` (from F2, F3): In a choppy, agitated market, the larger a coin's two-day move against its usual daily move over the past month, the larger its move the opposite way over the next five days: a two-day fall is followed by a rise and a two-day rise by a fall.

Explorations: `exploration/` (each round's function and its result). Ideas: `ideas/`.
