---
line: 7.e profitable but not proven
backtest: 107-02.b1_steady-rise-more-coins_1d
idea tested: 107-02.b1_steady-rise-more-coins
step 5: inconclusive
step 6: profitable enough
mode: one call
explorations: 2
cost: 0.4375 USD
---
## Findings
- **F1:** Nearly all of the book's gain comes from the third to sixth week of a coin's rising calm stretch: of the summed daily gain of 1.792, days 21 to 40 of the stretch carry 1.767 (88 days, 84 % in a position, coin mean +1.54 %/day there). The first 20 days carry 0.057, days 41 to 80 carry −0.032 and later days carry 0 (no position).
- **F2:** The gain sits in a few trades, coins and windows. The top 10 of 46 trades hold 443.8 of 476.2 net percentage points, and one XRP trade in w15 alone holds +85.3. ETH carries 1.01 and XRP 0.71 of the summed gain, while LTC loses −0.16. Windows w14 (0.88) and w15 (0.77) carry most of it, and w13 loses −0.52.
- **F3:** The coin's own rise explains only part of the gain: the market part is 0.587 of the 1.792 summed gain and timing is 1.206. In rising calm days with the forecast on, the 10-day excess return was +14.5 % against −5.1 % with it off (Welch t 2.16; 12 vs 48 grid cases).
- **F4:** The book holds almost only coins already well up. In the top tercile of past 20-day return (mean +30.9 %) it is in a position 87 % of the days and earns 1.121 of the gain. In the bottom tercile (mean −11.0 %) it is in a position 10 % of the days and earns −0.032.
- **F5:** The strong-rise continuation lives only in weeks 3 to 6 of the stretch. On the 10-day grid, the top past-20-day tercile has an excess of +21.4 % in days 21 to 40 (6 cases), against −9.2 % in days 0 to 20 (4 cases) and −1.4 % after day 40 (6 cases). On the 5-day grid the same split reads +10.7 % (12 cases), −4.4 % (10) and −0.9 % (9).
- **F6:** Steadiness itself shows more strongly at 5 days than at the plan's 10 days. On the 5-day rising calm grid its slope on excess return is 0.205 (t 2.47, 93 cases) and stays 0.289 (t 2.22) with the past 20-day return in the regression, where the past return turns negative (t −0.84). At 10 days the controlled t falls to 1.88 (47 cases), and step 5's day-clustered t was 1.80. These t's are not day-clustered and the samples are small.
- **F7:** The longer a coin has been in a rising trend, the larger its excess return in rising calm: slope t 2.02 at 5 days (93 cases) and t 1.99 at 10 days (47 cases). Time spent in rising calm itself shows no slope (t −0.76 and −0.42).

## Ideas
- `107-02.b1.e1_steady-rise-five-day-continuation` (from F6, F3): In a rising, calm market, the more evenly a coin's 20-day rise is spread over many up days rather than concentrated in its three largest up days, the more the coin rises over the next 5 days.

## Discoveries (off the brief's theme: each becomes a brief, `discoveries/`)
- `107-02.b1.e2_early-calm-rise-strength-continues` (from F1, F4, F5, F7, F2): In a rising, calm market that set in a few weeks ago, the larger a coin's 20-day rise, the more it rises over the next 10 days. The continuation is strongest in the weeks just after the calm rise has settled, and it fades as the calm rise ages.

Explorations: `exploration/` (each round's function and its result). Ideas: `ideas/`.
