---
line: 7.g patterns
backtest: 134-01.g1.b1.g1.d1.d1.b1_sharper-fall-more-coins_1d
idea tested: 134-01.g1.b1.g1.d1.d1.b1_sharper-fall-more-coins
step 5: confirmed
step 6: not profitable enough
mode: one call
explorations: 2
cost: 0.4568 USD
---
## Findings
- **F1:** In calm markets, the slide after a sharp fall predicts the later decline. Across 69 calm sharp-fall events (a daily z of -1.5 or lower, the first per 20-bar cell), the 20-day unusual move from the fall's close rises with the 2-day slide that follows it, in usual daily moves: slope +0.045, t 3.20. A deeper slide below the fall's close therefore brings a larger fall over the next 20 days.
- **F2:** The fall's own sharpness does not predict the later move, though the tested idea sizes by it. On the same 69 calm events the slope of the 20-day unusual move on |z| is -0.048, t -0.97, so it cannot be told from 0. By z band the means are -8.8 % (z under -3, n 6), -9.9 % (z -3 to -2, n 23, t -2.86) and -3.7 % (z -2 to -1.5, n 40, t -0.87).
- **F3:** The agitation flips the outcome of a sharp fall. Measured from the close two days after the fall, the 20-day unusual move is -8.3 % in calm markets (t -2.67, n 65) and +19.4 % in agitated markets (t 2.78, n 40). The continuation lives only in calm markets; agitated falls rebound, which the map already holds in falling agitated and choppy agitated long.
- **F4:** Within calm, the continuation is strongest when the trend is choppy. The 20-day unusual move from the fall's close is -10.7 % in choppy calm (t -2.87, n 16), -5.5 % in falling calm (t -1.66, n 33) and -3.8 % in rising calm (t -0.49, n 20). The tested falling-calm confinement is therefore not where the effect is largest.
- **F5:** The slide is what separates the cases. Splitting all sharp falls (z of -2 or lower, one per 20 bars) by their 2-day slide, the deep third has a 20-day unusual move of -8.6 % (t -1.64, n 22) and the middle third -10.3 % (t -1.96, n 22). The rebound third has +7.0 % (t 0.69, n 22).
- **F6:** The tested book's profit is concentrated in one window. Its nonzero days (250) average +0.36 % with 52.8 % positive, and window w9 alone sums +66 % of the summed daily returns, against +17 % in w12 and +10 % in w8. The book is short in very few windows, consistent with the narrow falling-calm-only trigger.
- **F7:** The calm continuation is not uniform across years or coins. In 2020 the calm-fall mean is +15.1 % (n 8), and XRP is +6.5 % (n 11), against LTC at -11.6 % (t -3.57, n 26) and 2018 at -14.1 % (t -3.08, n 15).
- **F8:** Among the other angles, only Saturday's daily return stood out, and it does not hold up. I also looked at volatility quartiles (no unusual move, all |t| < 0.9), the 20-day-return terciles within regimes, and weekdays. Saturday's unusual daily return is +0.57 % (t 2.96, n 808), but against 7 weekdays and the many angles tested it does not stand out enough to count.

## Ideas
- `134-01.g1.b1.g1.d1.d1.b1.g1_calm-slide-depth-fall-continues` (from F1, F2, F3, F5): In a calm market, after a one-day fall that is sharp against the coin's usual daily move, the further the coin's close two days later sits below the fall day's close (measured in usual daily moves), the larger the coin's fall over the next twenty days.
- `134-01.g1.b1.g1.d1.d1.b1.g2_choppy-calm-slide-continues` (from F1, F4, F3): In a choppy, calm market, after a one-day fall that is sharp against the coin's usual daily move, the further the coin's close two days later sits below the fall day's close (measured in usual daily moves), the larger the coin's fall over the next twenty days.

Explorations: `exploration/` (each round's function and its result). Ideas: `ideas/`.
