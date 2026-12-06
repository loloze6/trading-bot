---
line: 7.c no effect
backtest: 103-01.b1_wide-range-day-more-coins_1d
idea tested: 103-01.b1_wide-range-day-more-coins
step 5: no effect
step 6: not profitable enough
mode: one call
explorations: 2
cost: 0.4045 USD
---
## Findings
- **F1:** Inside the rising agitated regime, a day's width alone does not grade the next 5 days. The slope of the 5-day excess return on the range ratio has t -0.50 (168 non-overlapping cases), and the quintiles of the ratio are not in order: +1.31 %, +5.13 %, +1.93 %, -0.60 %, +2.28 % (top quintile t 0.83).
- **F2:** Wide days that close down or low fall instead of rising, which meets the brief's own third falsifier. At 5 days, wide down days have a mean excess of -1.46 % (41 cases, t -0.80) and wide days closing in the low third -2.18 % (24 cases, t -1.01). At 10 days, wide down days have -4.02 % (23 cases, t -1.40), and the slope of the excess on width counted on down days only has t -2.09 (82 cases).
- **F3:** Wide days that close in the upper half of their range carry on over 3 days. Their mean excess is +4.13 % (61 cases on 43 days, t by day 2.18), against +0.61 % for wide days closing low (45 cases, t 0.22) and +0.33 % for days that are not wide (175 cases, t 0.32).
- **F4:** Width signed by the day's direction grades the longer move. The slope of the excess on width signed by direction has t +1.49 at 5 days (168 cases) and +2.04 at 10 days (82 cases). Width times close location has t +1.52 at 5 days. Among wide up days, the wider half rises more than the narrower half: +6.55 % against +0.66 % excess over 5 days (15 cases each), and +19.9 % against -3.6 % over 10 days (6 and 7 cases).
- **F5:** The tested idea's positive slope at 3 days is carried by wide down days, which bounce first and then fall. The 3-day slope on width alone has t +2.12 (281 cases), and on down-day width t +2.87. The down-day slope then turns to t -1.71 at 5 days and t -2.09 at 10 days, so the plan's 5-day horizon pooled a bounce that has already reversed with a continuation that is still building.
- **F6:** The close-location-weighted width effect points the same way on every coin but not in every year. Its 5-day slope is positive on LTC, XMR, XRP and ZEC (t 0.36 to 1.49). By year it is t 2.45 in 2017, +0.97 in 2021, -0.05 in 2019 and -0.22 in 2020.
- **F7:** The tested idea's unusual move does not cover the cost of a trade. It is +0.07 % per case over 5 days (t 0.09, strength 0.018), against a trade cost of 0.31 %; the total move of +0.87 % only covers it through the coin's drift.

## Ideas
- `103-01.b1.c1_wide-strong-close-day-continues` (from F3, F4, F2, F6): In a rising, agitated market, the wider a day's high-to-low range is against the coin's average daily range over the past 20 days, and the nearer the day closes to its high, the larger the coin's rise over the next 3 days.
- `103-01.b1.c2_wide-up-day-longer-rise` (from F4, F2, F5): In a rising, agitated market, the wider a day's high-to-low range is against the coin's average daily high-to-low range over the past 20 days, the larger the coin's rise over the next 10 days, only on days that close above the previous close.

Explorations: `exploration/` (each round's function and its result). Ideas: `ideas/`.
