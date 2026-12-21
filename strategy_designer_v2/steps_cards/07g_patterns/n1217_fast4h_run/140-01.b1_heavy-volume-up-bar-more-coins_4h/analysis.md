---
line: 7.g patterns
backtest: 140-01.b1_heavy-volume-up-bar-more-coins_4h
idea tested: 140-01.b1_heavy-volume-up-bar-more-coins
step 5: confirmed
step 6: not profitable enough
mode: one call
explorations: 2
cost: 0.4718 USD
---
## Findings
- **F1:** On the grid of offset 0, rising 4h bars on light volume (volume under 0.8 times the mean of the 30 prior bars) are followed by an excess 6-bar return of −0.564 % (t −3.20; 3,136 cases over 1,263 days), and this is the strongest bucket of the up-bar volume grading in round 1. That grading runs from −0.612 % (t −3.40) under ratio 0.5, through −0.495 % (0.5–0.8) and −0.263 % (0.8–1.2), to +0.81 % to +0.86 % at ratio 2 and above.
- **F2:** The light-volume fall on up bars does not depend on the grid's phase: on all six grid offsets the excess return is negative, from −0.207 % to −0.564 %, with t from −1.25 to −3.20 (three of the six under −2).
- **F3:** The fall holds across coins and years: all 11 coins show a negative excess after light up bars (DOGE −2.18 %, t −7.10; ZEC −0.43 %, t −2.52; LTC −0.28 %, t −2.04; XRP −0.35 %, t −2.02; ADA −0.32 %, t −1.73), and 5 of 6 years do too (2018 −0.77 %, 2016 −0.34 %, 2021 −0.47 %), with 2017 the only positive year (+0.43 %). These pooled t's mix overlapping offsets.
- **F4:** By trend, the fall after light up bars sits in rising markets (−0.472 %, t −2.78) and choppy markets (−0.439 %, t −2.56), and is small in falling markets (−0.123 %, t −0.90).
- **F5:** Across all rising bars, the 6-bar excess return grows with the log volume ratio on every grid offset (slope +0.19 % to +0.71 % per log unit; t 2.55, 1.93, 2.88, 2.94, 1.63, 2.44). The slope stays positive even among up bars under ratio 1 (t 0.45 to 1.88). So the volume grading covers the whole range of rising bars, not only the heavy tail the book trades.
- **F6:** The heavy side alone is weak. Heavy up bars (ratio at least 2) gain +0.48 % to +2.19 % across offsets, but each with t under 2 (1.24 to 1.96). By trend, the gain is concentrated in rising markets (+1.435 %, t 1.96) against about 0 in choppy (+0.008 %) and falling (+0.113 %). That rising-market case is already held on daily bars (122-01, heavy volume up day continues, in rising, long).
- **F7:** Heavy down bars give no stable pattern: their excess changes sign across grid offsets (−0.609 % to +0.844 %, no t above 1.90). They are not a finding.
- **F8:** Against cost, the light-up fall of about −0.56 % over 24 hours is 1.8 times the 0.31 % a trade costs. A short also gives up the coin's +0.19 % normal drift, which leaves a total move of about 0.37 %, only just above cost. The tested book, by contrast, captures an unusual move of only 0.8 times the cost, and its Sharpe is 0.018 below holding's.

## Ideas
- `140-01.b1.g1_light-volume-rise-fades` (from F1, F2, F3, F4, F8): A rising 4-hour bar traded on volume light against the coin's average 4-hour volume of the past 5 days is followed by a fall over the next 24 hours; the lighter its volume against that average, the larger the fall.
- `140-01.b1.g2_up-bar-volume-grades-direction` (from F1, F5, F6): Over the next 24 hours, a rising 4-hour bar is followed by a move that grows with its volume against the coin's average 4-hour volume of the past 5 days: a fall after the lightest, a rise after the heaviest.

Explorations: `exploration/` (each round's function and its result). Ideas: `ideas/`.
