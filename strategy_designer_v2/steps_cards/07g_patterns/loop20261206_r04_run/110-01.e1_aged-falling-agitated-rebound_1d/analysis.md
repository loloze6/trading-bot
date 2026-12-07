---
line: 7.g patterns
backtest: 110-01.e1_aged-falling-agitated-rebound_1d
idea tested: 110-01.e1_aged-falling-agitated-rebound
step 5: no effect
step 6: profitable enough
mode: one call
explorations: 2
cost: 0.3974 USD
---
## Findings
- **F1:** In falling agitated bars, the lower shadow (the distance from the lower of open and close down to the low, over the prior 20-day mean range) does not predict the next days' excess return: with every in-regime bar on its own grid and cases of one day taken together, the slope's t is -0.31 at 1 day (385 cases, 205 days), +0.37 at 2 days and +0.22 at 3 days. The t of -3.1 seen on the 5-bar grid alone (77 cases) does not survive the full sample, so the brief's own situation shows no graded rebound here.
- **F2:** The tested forecast, the age of the falling agitated stretch, does not grade the 5-day excess return in the explore half: t is 0.71 on 79 grid cases. Its quartile means are +2.38 %, +0.76 %, +3.57 % and +2.71 %, which do not rise with age. This matches step 5's t of 0.13 on 328 cases.
- **F3:** The book's profit comes from the regime's drift, not from timing. Falling agitated grid cases average +2.5 % excess over 5 days (76 cases), positive on BTC (+2.3 %, 32 cases) and LTC (+3.0 %, 33 cases) and flat on ZEC (-0.05 %, 10 cases). The top 5 % of the book's 415 nonzero days carry 87 % of its summed daily return.
- **F4:** In falling agitated bars, the size of the day's fall predicts the next day only weakly. The fall, scaled by 20-day volatility, has a next-day slope t of 0.99 (382 cases, 203 days). Its quintile means are +0.19 %, +0.31 %, -0.06 %, +0.67 % and +1.21 %, and the effect lives in one year: t is 2.76 in 2020, against -0.43 in 2019 and 0.21 in 2021.
- **F5:** A close near the day's low and the drop from the open to the low are also not significant in falling agitated bars over 1 to 3 days, with t between 0.49 and 1.37. The only t above 3 sit in the "unknown" agitation states (falling unknown: scaled fall t 3.96, drop t 3.25), which are outside the brief's regime and not a tradable regime.
- **F6:** The other angles tried in falling agitated bars show nothing that stands out once multiple testing over about 40 slopes is counted. These were upper shadow, range width, 5- and 20-day scaled returns, relative volume, the volatility level, weekday and year. No 5-day t exceeds 1.9 in absolute value, and the weekday means rest on 8 to 14 cases each.

## Ideas
- No ideas: In falling agitated bars on these coins, no pattern stands out from chance: the lower shadow, the day's fall, the close's location, the stretch's age, volume, volatility, weekday and year were all tried, and the book's gain is the regime's drift concentrated in a few days rather than a graded effect.

Explorations: `exploration/` (each round's function and its result). Ideas: `ideas/`.
