---
line: 7.g patterns
backtest: 103-01.b1_wide-day-lift-more-coins_1d
idea tested: 103-01.b1_wide-day-lift-more-coins
step 5: no effect
step 6: not profitable enough
mode: one call
explorations: 2
cost: 0.3925 USD
---
## Findings
- **F1:** In the explore half's choppy calm bars, the 5-day grid holds 108 in-regime cases. Their mean excess 5-day return is -1.0 % (t -0.84, cases of one day taken together), so the regime as a whole carries no rise for a long book.
- **F2:** The day's range against its 20-day mean does rank the next 5 days (Spearman 0.27, p 0.011, 88 cases on 57 days), but the gradient comes from the narrow side. The narrowest quarter has an excess of -4.4 % (t -2.16) and the widest quarter +2.1 % (t 1.70). Across horizons of 1, 2, 3 and 5 days, the widest tercile's excess is never sure (t 0.76, 1.38, 0.44 and 1.16).
- **F3:** What the widest tercile earns in total is mostly the coin's drift: +2.9 % over 5 days (t 2.26) against +1.5 % unusual (t 1.16), and +1.9 % over 2 days (t 1.98) against +1.35 % unusual (t 1.38). Step 5's verdict on all windows confirms this: an unusual move of -0.28 % per case (t -0.48, 335 days) and a total of +0.26 %, which is 0.7 times the 0.35 % cost of a trade.
- **F4:** The wide-day reading does not hold across coins or windows. On the 1-day horizon the widest tercile beats the narrowest on 3 of 5 coins (ETH, XRP, ZEC) and loses or matches on BCH and XMR. It is negative in w10, w12 and w18 (w18 holds 47 of the 108 five-day cases). Measured over 60 days instead of 20, the range reading loses its link to the next return (Spearman 0.07, p 0.29).
- **F5:** No other reading of the bar stands out in regime. Over 5 days the Spearman correlations with the next 5 days' excess are: the day's return -0.03, the 5-day return -0.03, the 20-day return 0.01, the close's place in the day's range 0.13 (p 0.16), the distance to the 20-day high 0.09 and to the 20-day low 0.01, volume against its 20-day mean 0.08, and the 20-day volatility -0.09. No weekday or year group holds more than 51 cases, and none shows a sure excess.
- **F6:** The book earned a mean of 0.013 % a day against the coins' 0.30 % over the same days. Its 203 trades netted +2.25 % on average, but the per-day measure shows the book captures none of the coin's rise as an excess.

## Ideas
- No ideas: The only graded pattern in choppy calm markets is that narrow days are followed by weakness (F2), and a long-only book cannot act on that. Wide days are not followed by a rise that can be told from the coin's drift (F2, F3), do not hold across coins or windows (F4), and no other bar reading, weekday or year stands out after the ten-odd angles examined (F5): the theme's long effect is not in the data.

Explorations: `exploration/` (each round's function and its result). Ideas: `ideas/`.
