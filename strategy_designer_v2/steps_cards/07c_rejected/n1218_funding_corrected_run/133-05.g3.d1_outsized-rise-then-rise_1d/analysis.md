---
line: 7.c no effect
backtest: 133-05.g3.d1_outsized-rise-then-rise_1d
idea tested: 133-05.g3.d1_outsized-rise-then-rise
step 5: no effect
step 6: not profitable enough
mode: one call
explorations: 2
cost: 0.3878 USD
---
## Findings
- **F1:** Across all coins the next-day move runs against the day just closed: over 7,863 non-overlapping cases, regressing the next day's unusual move (in usual 1-day moves) on the day's move in 20-day units (clipped at ±4) gives a slope of -0.047 (t -4.43); over 2 days (3,911 cases) the slope is -0.041 (t -2.70). The momentum the idea bet on is not there; a short reversal is.
- **F2:** The reversal comes from outsized down days. After a fall of more than one 20-day move, the coin's next-day unusual move back up is +1.42 % (t 2.49, 944 cases on 368 days). After a rise of the same size it is only +0.12 % (t 0.41, 1,147 cases on 581 days). Both sides together give +0.71 % (t 2.34, 901 days).
- **F3:** The reversal is strongest in a choppy market: the next-day slope is -0.094 (t -4.46, 1,920 cases), against -0.042 (t -2.71, 2,202) in falling and -0.035 (t -1.90, 3,296) in rising markets. It barely depends on agitation (agitated -0.041, t -1.99; calm -0.039, t -2.57).
- **F4:** The reversal is broad. The next-day slope is negative on all 9 coins (from -0.022 on ZEC to -0.099 on XMR, t -3.94) and in all 6 years (from -0.013 in 2017 to -0.112 in 2018, t -3.52; 2020 -0.081, t -4.49).
- **F5:** Over the tested 5 days there is no graded rise after up days. Rises of 1 to 2 usual moves are followed by +0.93 % unusual (t 0.71, 144 cases). The positive 5-day slope (0.061, t 2.41) rests on 45 cases of rises above 2 usual moves on 35 days (+14.0 %, t 1.63), half carried by DOGE (+36 %, 10 cases). After big up days, 2016 and 2018 are negative (-3.5 % t -3.13; -3.0 % t -1.05).
- **F6:** The next-day rebound after an outsized fall is +1.42 %, 4.4 times the 0.32 % cost of a trade. A strategy built on it can cover its costs, unlike the tested 5-day bet, whose unusual move per case was -0.11 % (-0.4 times the cost).

## Ideas
- `133-05.g3.d1.c1_outsized-fall-rebounds-next-day` (from F2, F4, F6): The larger a coin's last daily fall compared with its daily moves over the last 20 days, the more the coin's price rises over the next day.
- `133-05.g3.d1.c2_outsized-day-reverses-two-days` (from F1, F4): The larger a coin's last daily move compared with its daily moves over the last 20 days, the more the coin moves back the other way over the next 2 days: down after an outsized rise, up after an outsized fall.
- `133-05.g3.d1.c3_choppy-outsized-day-reverses` (from F3, F1): In a choppy market, the larger a coin's last daily move compared with its daily moves over the last 20 days, the more the coin moves back the other way over the next day.

Explorations: `exploration/` (each round's function and its result). Ideas: `ideas/`.
