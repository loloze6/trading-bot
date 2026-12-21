---
line: 7.g patterns
backtest: 133-03.g1.b1_choppy-fall-rebound-more-coins_1d
idea tested: 133-03.g1.b1_choppy-fall-rebound-more-coins
step 5: confirmed
step 6: not profitable enough
mode: one call
explorations: 2
cost: 0.4223 USD
---
## Findings
- **F1:** In choppy bars, after a down day, the next-day excess return rises much more steeply with the fall in 60-day usual moves multiplied by the day's volume against its prior 20-day mean. That product has slope t 4.90 (834 cases, 505 days), against t 2.65 for the scaled fall alone (the tested forecast) and t 2.66 for log relative volume alone.
- **F2:** Choppy down days in the top quartile of relative volume (above 1.27 times their 20-day mean) are followed by +1.00 % next-day excess (t 2.23, 269 cases, 192 days); the lowest quartile is followed by -0.57 % (t -1.51).
- **F3:** Over two days, on a non-overlapping 2-day grid, choppy down days still show the volume slope (t 2.99, 530 cases, 329 days), with a mean excess move of +0.47 %. That is 1.7 times the 0.28 % cost of a trade, while the tested idea's total 1-day move per case is 0.9 times that cost.
- **F4:** The volume effect after down days is specific to the choppy trend: slope t 2.66 in choppy, against 1.36 in falling and 0.78 in rising. In choppy up days, volume carries nothing (t 0.66).
- **F5:** The choppy down-day volume slope is positive in 5 of 6 years of the explore half (2016-2021), with t above 2 in 2018 (2.16) and 2021 (2.27). By agitation it is positive in all three states (agitated t 1.41, calm t 1.89, unknown t 2.41).
- **F6:** The book's gain rests on its tails: over 2,174 days its 20 best days sum to 8,582 bps against 7,534 bps in total, and its 20 worst to -7,403 bps (daily skew -2.35). Plain down-day buying in choppy has a move per case too small to pay costs reliably.
- **F7:** Choppy calm up days are followed by -0.54 % next-day excess (t -2.01, 464 cases, 292 days). Given the many angles looked at (fall size, close position, volume, width, weekday, 5-day returns, regimes), this does not stand out from chance and supports no idea.

## Ideas
- No ideas: every idea is a discovery

## Discoveries (off the brief's theme: each becomes a brief, `discoveries/`)
- `133-03.g1.b1.g1_choppy-heavy-volume-fall-rebound` (from F1, F2, F3, F4, F5): In a choppy market, a down day traded on heavy volume is followed by a rise over the next two days. The rise is larger the larger the day's fall in the coin's usual daily move over the past 60 days, multiplied by the day's volume against its mean over the past 20 days.

Explorations: `exploration/` (each round's function and its result). Ideas: `ideas/`.
