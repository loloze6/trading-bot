---
line: 7.e profitable but not proven
backtest: 136-01.g1_choppy-agitated-scaled-fall-rebound_1d
idea tested: 136-01.g1_choppy-agitated-scaled-fall-rebound
step 5: inconclusive
step 6: profitable enough
mode: one call
explorations: 2
cost: 0.6098 USD
---
## Findings
- **F1:** The book's gain comes from a handful of very large down days, not from the graded forecast across all falls. The top 20 of its 392 gain coin-days carry 89 % of the summed position × next-day return (the top 10 carry 56 %). 90 % of those 20 days followed a down day, with a mean prior-day fall of −9.2 % (−1.57 of the 20-day swing) and a next-day coin rise of +15.0 %.
- **F2:** Inside choppy agitated, the 2-day rebound is convex in the fall's size, not linear. Measured as excess over drift on the 2-day grid, down days that fell 0 to 1 swing earned +0.05 % (n 65) and +0.49 % (n 48). Falls of 1 to 1.5 and 1.5 to 2.5 swings earned +5.7 % (n 18) and +5.8 % (n 8). In raw terms, falls beyond −4 % gave +3.2 % to +3.4 % (n 123), while falls of 0 to −4 % gave −0.3 % to +0.5 % (n 181).
- **F3:** The effect is most sure at one day and on the raw percentage fall. The day-clustered slope of the next-day excess return on the raw fall is 0.30 (t 2.10, 304 cases, 235 days). The same slope on the scaled fall has t 1.63 at one day, 1.94 at two days, and 1.23 at three days. The 5-day mean excess after down days is +0.39 % (t 0.23, n 65).
- **F4:** Only part of the gain is the market's own rise, but the regime days themselves were rising days. Position × the coin's all-window mean return sums to 0.39 of the 1.75 total (22 %). The coins' next-day return on choppy-agitated days averaged +0.69 %, against a +0.28 % all-window mean, so the book beat holding by only 0.13 Sharpe.
- **F5:** The gain is concentrated in time. Windows w15 and w17 hold 40 % and 25 % of it, and the year 2020 holds 48 % (0.85 of 1.75). Even so, the 2-day down-day excess stays between +0.96 % and +2.14 % whichever single window is left out.
- **F6:** The rebound does not depend on a close near the low. After down days, the 2-day excess is +1.6 % for a close in the lowest third of the range (n 156), +1.0 % in the middle (n 127) and +2.1 % in the top third (n 21).
- **F7:** The same scaled-fall slope also shows elsewhere, but weaker in mean. In falling agitated the slope is 0.039 (t 2.43, 99 cases, 54 days) with a mean of +0.70 %, a regime the map already fills with rebound ideas. In choppy calm the slope is 0.013 (t 1.88) with a mean of only +0.27 %. Choppy agitated has the highest 2-day mean after down days, +1.56 % (n 152).

## Ideas
- `136-01.g1.e1_choppy-agitated-next-day-rebound` (from F1, F3, F6): In a choppy, agitated market, the larger a coin's one-day fall in percent, the larger its rise over the next day, wherever the day closed in its range.
- `136-01.g1.e2_convex-scaled-fall-rebound` (from F1, F2, F5): In a choppy, agitated market, a coin's rise over the next two days grows faster than its one-day fall: falls of less than its usual daily move (its 20-day swing of daily returns) are followed by almost nothing, and each further usual move of fall adds more rise than the one before.

Explorations: `exploration/` (each round's function and its result). Ideas: `ideas/`.
