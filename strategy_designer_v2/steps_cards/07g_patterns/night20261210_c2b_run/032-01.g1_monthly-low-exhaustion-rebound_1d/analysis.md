---
line: 7.g patterns
backtest: 032-01.g1_monthly-low-exhaustion-rebound_1d
idea tested: 032-01.g1_monthly-low-exhaustion-rebound
step 5: no effect
step 6: not profitable enough
mode: one call
explorations: 2
cost: 0.3608 USD
---
## Findings
- **F1:** In the falling agitated regime the coins' 3-day return on the non-overlapping grid averages +1.84 % (130 cases, sd 7.05 %, t about 3.0). This is positive in every year (2019 +1.24 % on 51 cases, 2020 +2.14 % on 31, 2021 +2.44 % on 44) and on every coin (ATOM +3.0 %, ETH +1.4 %, LTC +1.6 %, XMR +2.0 %). It is the regime's own drift, which the regime table already shows (+4.3 % over 20 days) and the map's five falling-agitated long strategies already hold.
- **F2:** The tested signal is rare in the explore half. Only 4 grid cases have a positive forecast; they average +3.40 % against +1.79 % for the other regime cases. The book is in a position on only 8 days (ETH 4 days, sum -0.71 %; LTC 4 days, sum +0.57 %). The idea's depth effect cannot be read here.
- **F3:** None of 11 bar features sorts the next 3 days inside the regime. Every Spearman |rho| is at most 0.12 with p at least 0.24. Every top-minus-bottom-quintile |t| is at most 1.18. The features were the 1-, 3-, 10- and 30-day return, the distance to the 30-day low and high, the close's place in its range, range width, volume ratio, 20-day volatility and candle body. Depth below the prior 30-day low (dlow) has rho -0.003.
- **F4:** The only reading past |t| 2 is the next 1-day return by distance below the 30-day high. It falls from +2.00 % in the deepest quintile to +0.07 % in the shallowest (t -2.20, about 60 cases each), but its quintiles do not fall steadily (+0.21 %, +1.37 %, +1.29 % in between). It was one of about 25 comparisons made. It is the same effect as the held 041-03 ("agitated fall drop vs range rebound"), so it is not a discovery.
- **F5:** The other angles show no pattern that stands out. By weekday, the 3-day means range from -2.77 % to +6.11 % on 17 to 20 cases each, with sds of 5 to 9 %. A low close against a high close, within thirds of the 10-day return, gives +1.0 % to +4.4 % on 14 to 22 cases. By 1-day return, range width and close placement, the next-day quintiles have |t| at most 1.51.

## Ideas
- No ideas: Across returns, depth below the 30-day low and high, range placement, width, volume, volatility, weekday, coin and year, nothing inside the falling agitated regime stands out from chance after this many comparisons. The one reading near |t| 2 repeats an already held rebound idea, and the regime's own drift is already held.

Explorations: `exploration/` (each round's function and its result). Ideas: `ideas/`.
