---
line: 7.g patterns
backtest: 133-01.c2_laggard-rises-in-agitated-uptrend_1d
idea tested: 133-01.c2_laggard-rises-in-agitated-uptrend
step 5: mismatch
step 6: not profitable enough
mode: one call
explorations: 2
cost: 0.4904 USD
---
## Findings
- **F1:** In rising agitated markets, laggards of a 3-day market rise (market up, breadth above 0, coin below the market average) moved +11.2 % more than their coin's normal 10-day drift. That is a strength of 0.66, with an ordinary t of 4.03 over 49 cases. Taken day by day, without the breadth condition, it is +7.0 % with a t of only 1.80 over 59 cases on 38 days. Outside rising agitated the same situation shows nothing: rising calm +4.0 % (t 1.67, 23 cases), falling calm -1.0 % (46 cases).
- **F2:** Inside rising agitated, the gain does not come from the lag. The coin's lag against the market has a Spearman rho of -0.11 with the 10-day unusual move (t -1.46, 163 cases). The market's own move ranks the cases much better: the run's 3-day average move has rho 0.25 (t 3.33), the 20-day average move 0.26, and breadth 0.24.
- **F3:** In rising agitated, the run's 3-day average move is graded by quartile. From the lowest quartile to the highest, the 10-day unusual move is -1.7 %, -10.0 %, +7.9 % (t 2.00, 21 days) and +8.4 % (t 2.11, 23 days). Split by the market's direction, it is +5.5 % after a market rise (88 cases, 49 days) against -4.9 % after a market fall (75 cases, 42 days).
- **F4:** Across every regime, ranking all cases by the run's 3-day average move points the same way. The 10-day unusual move is +3.6 % (t 2.53, 151 cases) in the top quintile and -3.5 % (t -2.62, 155 cases) in the second-lowest.
- **F5:** The rising agitated effect rests on few periods. By year it is 2016 -4.7 % (10 cases), 2017 +5.0 % (45), 2018 -9.0 % (10), 2019 -3.1 % (15), 2020 +2.0 % (19), 2021 +0.6 % (64 cases on 17 days).
- **F6:** The book's gain is concentrated. Over 937 active days its 10 best days give 56 % of the summed daily returns, and its 10 worst days remove 50 %. That fits the Calmar of 0.55 that failed the check.
- **F7:** The next day's return is higher on Fridays and Saturdays, in rising (+0.67 %, t 2.91; +0.83 %, t 3.45) and falling (+0.78 %, t 3.08; +0.40 %, t 2.61) trends. These t's are not clustered by day across coins and come from 21 weekday-by-trend cells. The rising part is already held (045-01), so I do not count the weekday pattern as a discovery.

## Ideas
- `133-01.c2.g1_breadth-graded-laggard-catch-up` (from F1, F2, F3): In a rising, agitated market, a coin that rose less than the run's coins' average over the last 3 days rises over the next 10 days. The rise is larger the larger the share of the run's coins that rose over those 3 days.

## Discoveries (off the brief's theme: each becomes a brief, `discoveries/`)
- `133-01.c2.g2_basket-momentum-lifts-every-coin` (from F2, F3, F4, F5): In a rising, agitated market, a coin rises over the next 10 days more the larger the run's coins' average 20-day rise is against their usual 20-day swing.

Explorations: `exploration/` (each round's function and its result). Ideas: `ideas/`.
