---
line: 7.g patterns
backtest: 072-03.b1.g1_choppy-calm-deep-bounce-fades_1d
idea tested: 072-03.b1.g1_choppy-calm-deep-bounce-fades
step 5: inconclusive
step 6: not profitable enough
mode: one call
explorations: 2
cost: 3.9701 USD
---
## Findings
- **F1:** In choppy calm coin-days, depth below the 20-day high (in 20-day daily-return std units, every day, not only up days) predicts the short-side 10-day excess return. On the 10-day grid from each window's first row, Spearman rho is -0.367 (p 0.018, 41 cases). The deepest fifth gives +7.8 % (t 2.04, 9 cases), against -2.7 % for the shallowest fifth (t -0.73, 8 cases). The deeper three fifths are all above +4.7 % with t above 2.
- **F2:** The F1 depth effect has the same sign on all 10 offsets of the 10-day grid. Rho runs from -0.04 to -0.37 (about 36 to 41 cases each; offsets 0 and 1 have p 0.018 and 0.035). On the 5-day grid all 5 offsets are negative too (-0.07 to -0.24, 77 to 82 cases). This is one effect read ten times, not ten independent tests.
- **F3:** The F1 depth effect is uneven, so it is fragile. On all overlapping 10-day bars it is rho -0.21 in windows w13 to w18 (279 bars) and +0.03 in w1 to w12 (97 bars). By coin it is -0.35 on BTC (123 bars), -0.04 on LTC (144), -0.12 on XMR (87) and +0.20 on ADA (22).
- **F4:** Depth says nothing about the next day. In choppy calm, rho of depth with the 1-day short excess is -0.005 (p 0.93, 403 cases), against -0.12 at 3 days (134 cases) and -0.37 at 10 days (41 cases). The fall after a deep close builds over the following week or two and does not come at once.
- **F5:** Holding a short through choppy calm coin-days earned a mean excess of +4.0 % per 10 days over the coin's normal drift (t 2.19, 41 cases). This is about 12 times the 0.34 % cost of a trade. The up-day-only cases of the tested idea gave a total move of +0.16 % per case, so dropping the up-day filter widens the move a short can capture.
- **F6:** Position in the 20-day range points the same way as depth. Its rho with the 10-day short excess is -0.324 (p 0.039, 41 cases). The lowest two fifths of the range give +8.0 % and +10.8 %, against about 0 % for the upper three fifths. It is a close relative of depth, not a separate pattern.
- **F7:** A close near the day's high in choppy calm is followed by a 1-day fall (rho 0.136, p 0.006, 403 cases). It is not counted as a finding to act on: the day-clustered slope has t 0.99 over 349 days, the effect is in w1 to w12 only (rho 0.21 against 0.06 later), and outside choppy calm it is also present (rho 0.073, 4341 cases). It is neither specific to the box nor sure.

## Ideas
- `072-03.b1.g1.g1_choppy-calm-depth-ten-day-fall` (from F1, F2, F4, F5, F6): In a choppy, calm market, whatever the day's direction, the further a coin closes below its 20-day high, in units of its 20-day daily-return standard deviation, the larger its fall over the next 10 days.

Explorations: `exploration/` (each round's function and its result). Ideas: `ideas/`.
