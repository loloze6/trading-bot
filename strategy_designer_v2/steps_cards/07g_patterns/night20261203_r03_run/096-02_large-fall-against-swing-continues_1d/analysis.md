---
line: 7.g patterns
backtest: 096-02_large-fall-against-swing-continues_1d
idea tested: 096-02_large-fall-against-swing-continues
step 5: no effect
step 6: not profitable enough
mode: one call
explorations: 2
cost: 0.5481 USD
---
## Findings
- **F1:** The tested shock did not continue in rising calm markets, and over 3 days it partly rebounded. Over 5 days the quintile of the largest one-day falls against the 30-day swing gave a short-side unusual move of +1.7 % (t 1.03, 150 grid cases), against a Spearman rho of -0.116 (p 0.16). Over 3 days the same quintile gave -2.4 % (t -2.55, 260 cases), a bounce. The book's 28 trades lost 1.98 % each after fees (21 % winners, t -1.85).
- **F2:** In rising calm markets, the more the coin's 10-day daily swing had grown against its 60-day swing, the larger its later decline. The rank correlation with the short-side unusual move was +0.19 over 5 days (p 0.027, 136 cases) and +0.34 over 10 days (p 0.005, 67 cases). The direction already showed over 1 and 3 days (rho +0.026 and +0.095).
- **F3:** The F2 effect is carried mostly by the lowest quintile of swing growth, where the swing is shrinking. Those cases were followed by a rise above the coin's drift: short-side unusual move -3.4 % over 5 days (t -2.26) and -7.3 % over 10 days (t -2.25). The highest quintile gave -0.7 % over 5 days (t -0.26) and +3.2 % over 10 days (t 0.98).
- **F4:** The same swing-growth reading in rising agitated markets showed no clear link to the next 5 days, with a rank correlation of +0.059 (p 0.46, 160 cases) against +0.19 in rising calm. This is the contrast the brief's mechanism predicts.
- **F5:** Distance below the 20-day high, scaled by the 30-day swing, predicted the 10-day move in rising calm markets. The deepest quintile was followed by a further fall (short-side unusual +8.6 %, t 3.52, 72 cases), and the quintile nearest the high by a rise (-5.0 %, t -2.66). The pattern holds in every regime (rho -0.13, p 0.0002, 790 cases over 5 days). It repeats the nearness-to-high ideas the regime map already holds for rising calm on the short side (034-01.b1, 035-01.b1, 058-02 range position), so it is not a new lead.
- **F6:** Shorting every rising calm day lost money: the short-side unusual 5-day move averaged -1.1 % (t -1.37, 181 grid cases), and no weekday stood out (means from -5.2 % to +2.0 %, 23 to 29 cases each). Any short book here starts against the coin's drift and a 0.30 % cost per trade.

## Ideas
- No ideas: every idea is a discovery

## Discoveries (off the brief's theme: each becomes a brief, `discoveries/`)
- `096-02.g1_calm-uptrend-swing-expansion-decline` (from F2, F3, F4, F1): In a rising, calm market, the more a coin's daily swing over the past 10 days has grown against its daily swing over the past 60 days, the further the coin falls over the next 10 days.

Explorations: `exploration/` (each round's function and its result). Ideas: `ideas/`.
