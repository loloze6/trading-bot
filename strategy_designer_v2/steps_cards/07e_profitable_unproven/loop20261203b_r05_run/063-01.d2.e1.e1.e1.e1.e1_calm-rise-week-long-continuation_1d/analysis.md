---
line: 7.e profitable but not proven
backtest: 063-01.d2.e1.e1.e1.e1.e1_calm-rise-week-long-continuation_1d
idea tested: 063-01.d2.e1.e1.e1.e1.e1_calm-rise-week-long-continuation
step 5: no effect
step 6: profitable enough
mode: one call
explorations: 2
cost: 0.4315 USD
---
## Findings
- **F1:** On its rising calm days the book earns 38.7 bps a day; 24.6 bps of that (64 %) is the market's own rise (its mean position 0.83 times the coin's mean daily return) and only 14.1 bps is timing, consistent with step 5's unusual move of +0.20 % per 10-day case (t 0.18) against a total move of +1.83 %.
- **F2:** The gain sits in one period and a few coins and trades: 2020 carries 2.65 of the 3.70 summed position-days of gain and windows w14 and w15 carry 2.73, while 2017 lost 0.53 and 2021 lost 0.07; ZEC's timing is 82 bps a day on only 57 days against 5 to 9 bps for BTC, ETH and XMR; and the top 10 of 259 trades make 1159 of the 2493 net % summed, with 49.8 % of trades winning.
- **F3:** The swing-scaled 5-day rise does grade the following 10 days, but only at its top: on the non-overlapping 10-day grid in rising calm, the top quartile of z5 (mean 1.48 swings) is followed by an unusual move of +10.0 % (total +12.9 %, 20 cases), while the three lower quartiles give +0.1 %, +1.6 % and -3.1 %; the linear slope is 4.9 % per swing with day-clustered t 1.55 (78 cases, 45 days).
- **F4:** The same 5-day rise scaled by a 60-day swing instead of the 20-day one grades more cleanly on rising weeks: slope 15.9 % per swing over the next 10 days, day-clustered t 3.40 (30 cases on 18 days), against t 1.85 with the 20-day swing (40 cases, 27 days); over 5 days it gives t 2.17 (66 cases, 39 days).
- **F5:** A one-day rise scaled by its 20-day swing grades the next 5 days in rising calm (slope 2.76 % per swing, day-clustered t 1.85, 157 cases on 91 days; top quartile unusual +5.3 % against -0.3 % to +0.5 % for the others), but not outside the regime (slope 0.17, t 0.30, 774 cases); the 5-day rise outside the regime over 10 days gives t 1.55.
- **F6:** The grading is carried by the smaller coins: the 10-day slope on z5 is 27.6 % per swing for XRP and 6.5 % for XMR, against 0.8 % for BTC and -0.1 % for ETH; by year it is 6.6 % in 2020 and -0.8 % in 2016, -0.9 % in 2019 and -3.2 % in 2021.

## Ideas
- `063-01.d2.e1.e1.e1.e1.e1.e1_calm-rise-slow-swing-week` (from F3, F4, F6): In a rising, calm market, the larger a coin's rise over the last 5 days measured in its usual 5-day swing of the past 60 days, the more the coin rises over the next 10 days beyond its normal drift, with the largest rises followed by much larger gains than moderate ones.
- `063-01.d2.e1.e1.e1.e1.e1.e2_calm-rise-big-day-continues` (from F5, F3): In a rising, calm market, the larger a coin's one-day rise measured in its usual daily swing of the past 20 days, the more the coin rises over the next 5 days beyond its normal drift.

Explorations: `exploration/` (each round's function and its result). Ideas: `ideas/`.
