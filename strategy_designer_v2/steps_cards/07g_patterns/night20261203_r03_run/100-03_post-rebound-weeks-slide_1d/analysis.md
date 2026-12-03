---
line: 7.g patterns
backtest: 100-03_post-rebound-weeks-slide_1d
idea tested: 100-03_post-rebound-weeks-slide
step 5: no effect
step 6: not profitable enough
mode: one call
explorations: 2
cost: 0.3983 USD
---
## Findings
- **F1:** In rising calm bars (grid samples), the ratio of the coin's 30-day swing to its 90-day swing ranks the short excess return (the move against the coin's normal drift) at every horizon. Over 10 days the rank correlation is 0.378 (p 0.0025, 62 cases); over 5 days it is 0.212 (p 0.015, 131 cases); over 20 days it is 0.405 (p 0.033, 28 cases). This was the strongest of about 15 variable-by-horizon pairs examined, and the only one under p 0.03 at more than one horizon.
- **F2:** Split at that ratio's median, over 10 days, the high half (recent swing grown) gives a short excess of +4.29 % (t 1.88, 31 cases). The low half gives -5.02 % (t -1.50, 31 cases). Over 20 days the halves give +8.98 % (t 1.29, 14 cases) against -8.63 % (t -0.72, 14 cases).
- **F3:** On all rising calm days where the one-day fall was at least 1.5 times the 30-day usual daily move, the short excess from day 3 to day 20 is +13.1 % (t 3.37 by day). These are only 37 overlapping events on 26 days, probably a few episodes, and over the first 2 days the short excess is -0.28 % (t -0.24). This contrasts with step 5's grid of the tested forecast (-0.61 %, t -0.31, 187 cases), so it cannot carry an idea alone.
- **F4:** On grid samples in rising calm, the size of the one-day fall in usual moves does not grade the later move. Over 20 days the rank correlation is 0.067 (p 0.69, 38 cases); over 10 days it is -0.172 (p 0.13, 77 cases). Neither the close's place in the day's range (rank correlation 0.10 to 0.18, p above 0.23) nor the volume (p above 0.6) grades it either.
- **F5:** Shorting rising calm coins without a better situation loses against drift. The short excess is -1.10 % over 5 days (t -1.37, 181 cases) and -4.11 % over 20 days (t -1.05, 45 cases). The book lost on 4 of 5 coins, worst on ZEC (-1.11 % a day) and BTC (-0.83 % a day). By year it lost most in 2020 (-0.97 % a day over 429 coin-days).
- **F6:** Distance below the 20-day high in usual moves weakly grades the short over 10 days (rank correlation -0.215, p 0.061, 77 cases), with closer to the high shorting better. Given the many angles examined, this does not stand out from chance.

## Ideas
- No ideas: every idea is a discovery

## Discoveries (off the brief's theme: each becomes a brief, `discoveries/`)
- `100-03.g1_calm-uptrend-swing-expansion-fade` (from F1, F2, F5): In a rising, calm market, the more a coin's daily swing over the last 30 days has grown against its daily swing over the last 90 days, the more the coin falls behind its usual drift over the next 10 days.

Explorations: `exploration/` (each round's function and its result). Ideas: `ideas/`.
