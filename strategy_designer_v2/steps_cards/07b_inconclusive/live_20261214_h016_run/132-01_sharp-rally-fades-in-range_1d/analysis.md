---
line: 7.b inconclusive
backtest: 132-01_sharp-rally-fades-in-range_1d
idea tested: 132-01_sharp-rally-fades-in-range
step 5: inconclusive
step 6: not profitable enough
mode: one call
explorations: 2
cost: 0.5775 USD
---
## Findings
- **F1:** The verdict's main measure is on the idea's side but small and noisy: +1.16 % unusual 3-day fall per case (t 1.04, 54 cases on 48 days, strength 0.128). The regime holds only 6 % of the coins' days, and the backtest ran just 7 of the brief's 12 coins (ALGO 1 window, DOGE 2, ATOM 4). On the explore half, the plan's situation (day's rise of at least 2 of its 20-day swings) occurs only 21 times on 20 days, too few cases for the measure to settle.
- **F2:** The grading the idea claims is reversed. The verdict's Spearman between the scaled rise and the 3-day fade is -0.11. On the explore half, the largest-rise tercile (mean 3.39 swings) is followed by a 3-day unusual rise of 5.37 % against the trade, while the smallest (2.08 swings) fades by 3.44 % (Spearman of rise size with the 3-day fade -0.40, 20 cases).
- **F3:** The fade is clearer on 5 days than on 3. On the explore half, days rising at least 1.5 swings in the regime give 44 cases with a 5-day unusual fall of +2.89 % (t 2.10), against +1.02 % (t 0.70) over 3 days. The 1.5-to-2-swing band alone fades +3.25 % over 5 days (t 2.63, 24 cases).
- **F4:** Heavy volume marks the stronger fade, as the brief's theory says. Among rises of at least 1.5 swings, the half with the day's volume above the median against its 20-day average fades more at every horizon: 1 day +2.24 % vs +0.62 %, 3 days +1.59 % vs +0.46 %, 5 days +3.34 % vs +2.44 %. Its t values are 1.76, 0.73 and 1.72 on 22-23 cases. The Spearman of the volume ratio with the fade is +0.18 at 1 day but about 0 at 3 and 5 days.
- **F5:** The effect is mixed by coin. Over 3 days, rises of at least 1.5 swings fade +4.28 % on BTC (7 cases) and +1.38 % on ZEC (16), +0.12 % on LTC (14), and rise 2.68 % against the trade on ETH (5). No single coin carries it, so more coins rather than fewer are needed.
- **F6:** Ordinary up days in the regime (under 1 swing) are followed by a further 3-day rise of 1.33 % beyond the drift (t -1.42, 222 cases). The fade belongs to the sharp days only, not to any up-close.

## Ideas
- `132-01.b1_sharp-rally-fade-more-coins` (from F1, F5): In a choppy, agitated market, when a coin closes a day sharply up, its one-day return large against its usual daily swing over the past 20 days, its price falls over the next 3 days, and the larger the day's rise against that swing, the larger the fall.
- `132-01.b2_heavy-volume-rally-fades-five-days` (from F3, F4, F6): In a choppy, agitated market, when a coin closes a day sharply up, its one-day return large against its usual daily swing over the past 20 days, its price falls over the next 5 days, and the heavier the day's volume against its average over the past 20 days, the larger the fall.

Explorations: `exploration/` (each round's function and its result). Ideas: `ideas/`.
