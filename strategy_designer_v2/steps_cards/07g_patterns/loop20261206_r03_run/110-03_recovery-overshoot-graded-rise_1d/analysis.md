---
line: 7.g patterns
backtest: 110-03_recovery-overshoot-graded-rise_1d
idea tested: 110-03_recovery-overshoot-graded-rise
step 5: not observable
step 6: not profitable enough
mode: one call
explorations: 2
cost: 0.5810 USD
---
## Findings
- **F1:** The tested situation almost never occurs in the explore half. Over 358 non-overlapping 5-day cases in rising agitated markets (204 days), only 4 cases on 4 days had a fall of at least 2 usual moves in the last 10 days followed by a close back at or above the pre-fall close (7 cases on a 3-day grid, 3 on a 10-day grid). The book itself had 3 cases on 2 days and was in a position on 0 % of its regime days.
- **F2:** The brief's grading points the wrong way. Among sharp-fall cases in rising agitated markets, the excess 5-day return falls as the recovery grows (Spearman rho -0.25, p 0.11, 43 cases). It is also negative at 3 days (rho -0.07, 85 cases) and at 10 days (rho -0.08, 21 cases).
- **F3:** Coins that have not recovered show no move either way. Sharp-fall cases still below their pre-fall close have mean excess returns of +0.07 % at 3 days (t 0.06, 63 days), -0.87 % at 5 days (t -0.47, 33 days) and -3.0 % at 10 days (t -0.98, 15 days).
- **F4:** Grading by the size of the fall or by the recovery since the fall gives nothing. The smallest-5-day-scaled-return quintiles in rising agitated markets have mean excess 5-day returns from -1.9 % to +1.6 %, all with |t| ≤ 1.2 (rho -0.03). Recovery quintiles (rho 0.09, p 0.11) have no monotone order: the second quintile is -4.2 % (t -2.9), the top quintile +1.3 % (t 0.65).
- **F5:** The only edge near significance in rising agitated markets is nearness to the 20-day high, and the regime map already holds it. The top quarter by distance from the 20-day high earns +2.4 % excess over 3 days (t 2.02, 91 days), +2.7 % over 5 days (t 1.42, 55 days) and +6.1 % over 10 days (t 1.87, 28 days). This repeats 034-01, 034-01.b1 and 034-01.e1 (rising, long), which are listed in rising agitated long.
- **F6:** Weaker angles do not stand out given how many angles were looked at:
- **F7:** The regime's own 5-day excess swings by window, from -9.3 % (w7) to +5.5 % (w5) around an overall mean of +0.03 %. Any pattern resting on a handful of days is dominated by which window it falls in.

## Ideas
- No ideas: In rising agitated markets the brief's situation, a sharp fall quickly won back, occurs too rarely to measure (4 to 7 cases) and its grading points the wrong way. I looked at fall size, recovery, 5- and 20-day returns, distance from the 20- and 60-day highs, range, close location, volatility, weekday and window. The only pattern near significance, nearness to the recent high (F5), is already held on the regime map, and nothing else stands out from chance.

Explorations: `exploration/` (each round's function and its result). Ideas: `ideas/`.
