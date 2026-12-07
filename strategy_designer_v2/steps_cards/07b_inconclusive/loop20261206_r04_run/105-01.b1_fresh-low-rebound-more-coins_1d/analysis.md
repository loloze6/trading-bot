---
line: 7.b inconclusive
backtest: 105-01.b1_fresh-low-rebound-more-coins_1d
idea tested: 105-01.b1_fresh-low-rebound-more-coins
step 5: inconclusive
step 6: not profitable enough
mode: one call
explorations: 2
cost: 0.3791 USD
---
## Findings
- **F1:** Inside falling agitated markets, the freshness of the 30-day low grades the next 5-day excess return far more clearly when the age enters as its inverse, 1/(1+days), than as the linear count: day-clustered t 3.98 for the inverse, 2.46 for the log and 1.70 for the linear form, on 82 non-overlapping grid cases. The plan's forecast is close to linear in age (its correlation with minus the age is 0.93), and that is why step 5's slope t stopped at 1.32.
- **F2:** The rise is concentrated in the first days after the low and fades quickly as the low ages. With the low at most 5 days old, the mean 5-day excess return was +9.8 % (median +11.0 %, 77 % above zero, 13 cases), against +1.1 % with an older low (69 cases). At a 3-day horizon the same split gave +3.6 % against +1.0 %.
- **F3:** The grading is not spread evenly.
- **F4:** The effect is specific to the brief's regime, its 30-day lookback and its horizon of a few days.
- **F5:** The depth of the 30-day fall (t -0.13 at 5 days) and the bounce off the low (t -0.95) do not grade the rise, as the brief says.
- **F6:** The result is on the idea's side but short of the bar, and there is no more data to add. The test already used all 19 coins on folds A to D, but the explore half holds only 82 grid cases at 5 days in this regime. Step 5's size on its signal cases was -0.76 % unusual move (t -0.75, 124 days), against a 0.29 % cost per trade. A steep inverse grading is therefore the one form that could give a clear answer.

## Ideas
- `105-01.b1.b1_steep-fresh-low-rebound-decay` (from F1, F2, F3, F4, F5, F6): In a falling, agitated market, the fewer days since the coin set its lowest low of the past 30 days, the larger its rise over the next 5 days. The extra rise is concentrated in the first few days after the low and shrinks steeply, roughly in inverse proportion to the low's age, as the low gets older.

Explorations: `exploration/` (each round's function and its result). Ideas: `ideas/`.
