---
line: 7.g patterns
backtest: 134-04_spread-fall-continues_1h
idea tested: 134-04_spread-fall-continues
step 5: no effect
step 6: not profitable enough
mode: one call
explorations: 2
cost: 0.4300 USD
---
## Findings
- **F1:** The tested idea runs the wrong way. Among big falls (bottom two deciles of the vol-scaled 24-hour return, 48-hour grid), the coin rose more than its drift over the next 48 hours, not less. Evenly spread falls rose most: unusual move +1.44 % (n 229, t 1.45), against +0.90 % for mid-spread falls (n 269, t 1.44) and +0.46 % for burst-made falls (n 302, t 0.74). The tested short loses (-0.17 % unusual per case, t -0.39, 865 cases; book Sharpe -0.47).
- **F2:** Total volume, not its shape, is what separates falls. Falls in the top third of size (scaled by the coin's 30-day swing) and the top third of the day's volume against its 30-day mean were followed by:
- **F3:** The rebound is graded. Across all 1,859 falls, the 48-hour move (in usual-move units) rises with fall size × log relative volume: slope 0.092, t 2.78.
- **F4:** The heavy-volume large-fall rebound is consistent across the sample:
- **F5:** The rebound is not tied to one regime:
- **F6:** There is no mirror on rises. Large rises on heavy volume moved -0.16 % (n 367, t -0.17), and large rises in no volume tercile showed a reliable continuation or reversal, so the effect is one-sided (long).
- **F7:** Weekday, other regime cuts and the general size deciles showed nothing beyond chance. Only the largest-fall decile reached t 1.95 (+1.44 %), and no weekday reached |t| 1.6. Per case, the heavy-volume rebound's total move (about 2 % or more over 48 hours) is several times the 0.34 % cost of a trade.

## Ideas
- No ideas: every idea is a discovery

## Discoveries (off the brief's theme: each becomes a brief, `discoveries/`)
- `134-04.g1_heavy-volume-fall-rebounds` (from F2, F3, F4, F5, F6, F7): When a coin's 24-hour fall is large against its usual daily swing and is made on more volume than its usual day, the price rebounds over the next two days, and it rebounds more the larger the fall and the heavier the day's volume against its usual 30-day level.

Explorations: `exploration/` (each round's function and its result). Ideas: `ideas/`.
