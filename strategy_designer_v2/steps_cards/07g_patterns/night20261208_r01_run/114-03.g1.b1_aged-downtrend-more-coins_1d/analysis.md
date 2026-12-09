---
line: 7.g patterns
backtest: 114-03.g1.b1_aged-downtrend-more-coins_1d
idea tested: 114-03.g1.b1_aged-downtrend-more-coins
step 5: inconclusive
step 6: not profitable enough
mode: one call
explorations: 2
cost: 0.4405 USD
---
## Findings
- **F1:** In the falling regime, the day after a coin's largest one-day falls (the lowest fifth of prior-day returns, -17.6 % to -2.48 %) the coin's next-day excess return was +0.93 % (t 3.70, 298 coin-days), while every other fifth of prior-day returns was followed by -0.37 % to -0.06 % (t -1.92 to -0.23). That rebound is about 3 times the 0.30 % cost of one trade, and it is the one pattern among the many angles looked at whose t is above 3.5.
- **F2:** The falling state's age does not grade the 10-day move: the Spearman correlation of age with the 10-day excess return was -0.061 (p 0.47, 145 non-overlapping cases), and the age fifths gave -0.28 %, +2.94 %, -0.70 %, +1.40 % and -1.21 % with no t beyond ±1. This agrees with step 5's inconclusive slope (t 1.54) and its size of -0.70 % (t -0.68).
- **F3:** Inside the falling regime, agitated coins rose more than their usual 10-day drift (+3.80 %, t 1.54, 46 cases, 61 % up) rather than falling, so the always-short book lost: Sharpe -0.119, -16.5 % a year, -1.66 bps a day in a position, with a total move per case of -1.40 % against a 0.30 % cost.
- **F4:** In the choppy regime, coins fell more than their usual 10-day drift: choppy agitated -3.74 % (t -2.56, 58 cases) and choppy calm -3.40 % (t -1.84, 56 cases). The weakness was strongest after a moderate 20-day fall: -2.9 % to -17.6 % gave -9.11 % (t -3.68, 19 cases, 21 % up), and the deepest 20-day falls gave -3.77 % (t -1.78, 37 cases).
- **F5:** The other angles showed nothing that stands out against the number of looks. Weekday in the falling regime gave Thursday at most t 2.03 of 7 days. The 10-day, 20-day, 20-day range position and volatility fifths in falling were U-shaped or flat, the strongest being the top 10-day-return fifth at t 2.12 with a Spearman of 0.175 (p 0.04).

## Ideas
- No ideas: every idea is a discovery

## Discoveries (off the brief's theme: each becomes a brief, `discoveries/`)
- `114-03.g1.b1.g1_downtrend-sharp-day-rebound` (from F1, F3): In a falling market, the larger a coin's one-day fall measured against its usual daily swing, the larger its rise over the next day.
- `114-03.g1.b1.g2_choppy-slide-keeps-falling` (from F4): In a choppy market, the larger a coin's fall over the past 20 days, the larger its fall over the next 10 days.

Explorations: `exploration/` (each round's function and its result). Ideas: `ideas/`.
