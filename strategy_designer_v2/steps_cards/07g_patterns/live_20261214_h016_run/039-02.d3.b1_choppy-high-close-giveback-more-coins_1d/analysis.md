---
line: 7.g patterns
backtest: 039-02.d3.b1_choppy-high-close-giveback-more-coins_1d
idea tested: 039-02.d3.b1_choppy-high-close-giveback-more-coins
step 5: inconclusive
step 6: not profitable enough
mode: one call
explorations: 2
cost: 0.4481 USD
---
## Findings
- **F1:** In the choppy agitated regime (explore half, 600 coin-days on 416 days), the next-day excess return falls as the close moves up the day's range (slope −102 bps per unit of close location, day-clustered t −2.15), but the fall sits at the top: closes in the top fifth of the range (above +0.68) were followed by −1.02 % (t −1.84, 120 cases), while the middle three fifths were all followed by about +0.57 to +0.59 % (t 0.7 to 0.9).
- **F2:** The relation is carried by the extreme high closes. The cubed close location has a slope of −175 bps (t −2.61), and the upper half alone a slope of −179 bps (t −2.21), against −139 bps (t −1.47) for the lower half. A forecast that grows evenly from mid-range is therefore short on many bars that go on to rise.
- **F3:** The tested book lost on its short side, the side of this research: short coin-days earned −9.0 bps a day (326 days, mean excess +0.07 %), while long coin-days earned +41.6 bps (271 days). Its loss came from shorting mild upper-half closes.
- **F4:** The upper-half close location times the positive part of the 5-day return scaled by the coin's swing predicts the next day best of the angles tried (slope −146 bps, t −2.40, 564 cases on 401 days). Over 2 days on a non-overlapping grid, the upper-half close times the upper half of the 20-day range position gives slope −432 bps (t −2.04, 287 cases on 203 days).
- **F5:** The relation lives in choppy agitated markets. The close-location slope is −102 bps (t −2.15) there, against +2.5 bps (t 0.08) in rising agitated, +21 bps (t 0.62) in rising calm, and −37 to −62 bps (t −1.15 to −1.37) in choppy calm, falling calm and falling agitated.
- **F6:** The top-fifth close is followed by a 1.02 % excess fall, about 3.3 times the 0.31 % cost of a trade, while the linear signal's average move was only 1.2 times that cost.
- **F7:** Other angles did not stand out once the number of looks is counted:

## Ideas
- `039-02.d3.b1.g1_choppy-agitated-pinned-high-close` (from F1, F2, F3, F5, F6): In a choppy, agitated market, the nearer a coin closes to the top of its day's high-low range within the upper half, the larger its fall over the next day, the fall growing faster than the distance from mid-range as the close nears the high.
- `039-02.d3.b1.g2_stretched-rise-high-close-fade` (from F4, F2, F5): In a choppy, agitated market, a coin that closes near its day's high after rising over the past 5 days falls over the next 1 to 2 days. The fall is larger the nearer the close is to the high and the larger the 5-day rise against the coin's usual swing.

Explorations: `exploration/` (each round's function and its result). Ideas: `ideas/`.
