---
line: 7.g patterns
backtest: 134-01.b1_agitated-market-fall-rebounds_1d
idea tested: 134-01.b1_agitated-market-fall-rebounds
step 5: no effect
step 6: not profitable enough
mode: one call
explorations: 2
cost: 0.4333 USD
---
## Findings
- **F1:** In markets that are not rising (falling or choppy), a market-wide fall deeper than one usual market move (market move / its 30-day mean absolute move < −1) is followed by a next-day coin return above drift of +122 bps (t 2.60, 477 cases on 213 days). Over two days it is +189 bps (t 2.11, 234 non-overlapping cases on 106 days), which is about 5.5 times the 0.34 % cost of a trade. Over three days it fades to +109 bps (t 0.78).
- **F2:** Inside these deep market falls, agitation decides. Non-rising agitated gives +273 bps the next day (t 2.51, 115 cases, 51 days) and non-rising unknown gives +265 bps (t 2.92, 76 cases). Non-rising calm gives only +24 bps (t 0.48, 286 cases). Rising agitated gives +66 bps (t 0.98) and rising calm −1 bp (t −0.01). This matches the brief's lean, weakest in rising markets, and explains why the tested agitated book, which is 37 % rising-agitated cases, read "no effect" (t 0.75).
- **F3:** By single regime, deep market falls rebound next day by +310 bps in choppy agitated (t 2.02, 69 cases), +322 bps in choppy unknown (t 2.16, 42), +79 bps in choppy calm (t 1.16, 111) and +218 bps in falling agitated (t 1.97, 46). Falling calm gives −11 bps (t −0.19, 175).
- **F4:** The rebound follows the market's fall, not the coin's own fall. Within non-rising deep market falls, coins that fell more than the market rebound +145 bps (t 2.42), the middle third +79 bps (t 1.77) and coins that fell less +141 bps (t 1.77). A coin's own fall of more than 3 % on a day the market rose is followed by −61 bps (t −0.46, 27 cases).
- **F5:** The grading is weak and not monotone. In non-rising markets the next-day excess is +91 bps for falls beyond −2 usual moves and +144 bps for falls between −1 and −2 (t 2.39). It is −83 bps for falls between −0.5 and −1 (t −1.73). The forecast-weighted mean over every non-rising market down day is +107 bps with t 1.72 (1,349 cases, 610 days). The effect therefore sits in falls beyond about one usual move.
- **F6:** The effect is concentrated in time. Non-rising deep falls give +245 bps in 2020 (t 2.68) and +284 bps in 2021 (t 2.32), but between −30 and +22 bps in 2016 to 2019 (all |t| < 0.9). By window, 10 of the 14 windows with at least 5 cases are positive. Given the many angles examined (about 60 groups), F1 to F3 stand at the edge of chance and must be confirmed on the check half.

## Ideas
- `134-01.b1.g1_choppy-market-fall-two-day-rebound` (from F1, F3, F4, F5, F6): In a choppy market, after a day on which the crypto market as a whole falls, the coin rises over the next two days, and the rise is larger the deeper that market fall is against the market's own usual daily swing over the past 30 days.
- `134-01.b1.g2_falling-agitated-market-fall-rebound` (from F1, F2, F3, F4, F6): In a falling, agitated market, after a day on which the crypto market as a whole falls, the coin rises over the next two days, and the rise is larger the deeper that market fall is against the market's own usual daily swing over the past 30 days.

Explorations: `exploration/` (each round's function and its result). Ideas: `ideas/`.
