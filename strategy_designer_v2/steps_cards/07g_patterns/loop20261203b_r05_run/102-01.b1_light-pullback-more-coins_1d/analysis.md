---
line: 7.g patterns
backtest: 102-01.b1_light-pullback-more-coins_1d
idea tested: 102-01.b1_light-pullback-more-coins
step 5: no effect
step 6: not profitable enough
mode: one call
explorations: 2
cost: 0.3766 USD
---
## Findings
- **F1:** On the explore half, across the 188 non-overlapping 5-day cases in rising calm (5 coins), the tested forecast does not sort the next 5 days. Its upper third (forecast 7.7 to 20, 63 cases) earned an excess return of +2.10 %, against +0.62 % for the rest (125 cases). The Welch t is 0.78 and the Spearman correlation is 0.01. This matches step 5's light-minus-heavy t of -0.07 and its unusual move of -0.18 % (t -0.39, 281 days).
- **F2:** The rising calm grid cases rose +2.51 % over 5 days. That is +1.11 % above each coin's normal drift. Most of the book's gain is therefore the regime's own drift, not the volume signal. This fits the book's Sharpe of 0.76 sitting 0.30 below holding's, and a total move per case of +0.67 % against a trade cost of 0.29 %.
- **F3:** Nearness to the 10-day high was the strongest of the 11 measures tried. The upper third of its range position (0.74 to 0.99, 58 cases) gave +3.72 % excess (t 2.07), against -0.76 % for the lowest third (Welch t 2.13, Spearman 0.12). Depth below the 10-day high gave a similar split (t 2.00). Both are at the edge of chance after 11 angles plus weekday. They also repeat ideas the regime map already holds in rising calm long (034-01, 058-02.b1.b2.b1.b2.b1, 058-03.b1.d2.e1).
- **F4:** The other angles gave no Welch t between the top and bottom thirds above 2: the last day's return (t 1.95), distance from the 20-day mean (t 1.87), the 5-day return (1.08), the 5-to-30-day volume ratio (1.09), the short-to-long volatility ratio (0.49), the relative range (0.72) and the close's place in the day's range (0.38). No weekday reached |t| 1.5 (largest 1.50, n 24). The excess returns also lean on single cases: one w16 case returned +64.7 % excess, and 12 ZEC cases averaged +7.8 %.

## Ideas
- No ideas: The volume-fade effect is absent (F1). The only pattern that comes near standing out after more than 12 angles is continuation near the 10-day high, which is at chance level and already held in rising calm long by several mapped strategies (F3). Nothing else separates from noise (F4), so no new idea on or off the theme is supported.

Explorations: `exploration/` (each round's function and its result). Ideas: `ideas/`.
