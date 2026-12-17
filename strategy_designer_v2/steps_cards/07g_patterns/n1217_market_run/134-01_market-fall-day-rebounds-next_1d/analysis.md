---
line: 7.g patterns
backtest: 134-01_market-fall-day-rebounds-next_1d
idea tested: 134-01_market-fall-day-rebounds-next
step 5: inconclusive
step 6: not profitable enough
mode: one call
explorations: 2
cost: 0.4437 USD
---
## Findings
- **F1:** The tested market-fall signal is not graded across all bars. The deepest market-fall decile (z ≤ -1.5 usual swings) is followed by a next-day excess of +1.10 % (t 1.33, 181 days). The next decile gives +0.72 % (t 1.58), but the third gives -0.56 % (t -1.18). The largest market-rise decile also gives +0.68 % (t 1.74). Large market moves in either direction are followed by small rises, not a rebound that grows with the fall.
- **F2:** Splitting by regime, a market fall of more than one usual swing is followed by a next-day excess of +2.07 % in falling agitated (t 2.05, 57 cases) and +2.80 % in choppy agitated (t 2.25, 83 cases). It gives +0.43 % in rising agitated (t 0.68), -0.12 % in falling calm (t -0.21) and +0.02 % in rising calm. This is the leaning the brief predicted: strong in falling or agitated markets, weak in rising agitated.
- **F3:** Inside falling agitated, all three terciles of market fall depth are followed by a rise: shallowest +0.55 % (t 0.49), middle +1.60 % (t 1.61), deepest +1.41 % (t 1.37), on 22 to 28 days each. Inside choppy agitated the terciles are not graded: deepest +2.84 % (t 2.21), middle -1.72 % (t -2.17), shallowest +1.77 % (t 2.51).
- **F4:** On market-fall days, both extremes of the coin's own move against the market are followed by a rise. Coins that fell most below the market give +0.77 % (t 2.04), and coins that held up most above it give +0.77 % (t 2.02), with the middle quintiles between -0.05 % and +0.64 %. This U-shape does not support "the market's fall carries the rebound".
- **F5:** The coin's own fall carries more than the market's. Its largest own one-day fall decile (below -6.5 %) is followed by +1.93 % next-day excess (t 2.69, 340 days), and the other nine deciles range from -0.44 % to -0.01 %. On the vol-scaled own move the bottom decile gives only +0.80 % (t 1.74). This own-fall rebound, and the wide low-close day rebound (+1.16 %, t 2.29), repeat ideas the regime map already holds (scaled fall rebounds in falling agitated, wide low-close rebounds in choppy agitated and choppy calm).
- **F6:** In falling calm, a market rise of more than one usual swing is followed by a next-day coin excess of -0.97 % (t -2.48, 186 cases), negative in all six windows with enough cases (w8 -2.00 %, w9 -1.53 %, w10 -0.80 %, w12 -1.39 %, w14 -0.27 %, w18 -0.60 %). It is not graded by the size of the rise (terciles -0.58 %, +0.07 %, -1.02 %), and the falling calm short cell already holds eight relief-fade books.
- **F7:** Over the whole book, the idea's unusual move is +0.08 % per case (t 0.49), 0.2 times the 0.34 % cost of a trade. In falling agitated, a market fall of more than one usual swing is followed by +2.07 % (F2), about six times that cost. Only a narrower regime gives a move large enough to pay.

## Ideas
- `134-01.g1_agitated-bear-market-fall-rebound` (from F2, F3, F7): In a falling, agitated market, after a day on which the crypto market as a whole falls, the coin rises over the next day, and the rise is larger the deeper that market fall is against the market's own usual daily swing over the past 30 days.

Explorations: `exploration/` (each round's function and its result). Ideas: `ideas/`.
