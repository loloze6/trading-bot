---
line: 7.g patterns
backtest: 130-02_aged-calm-uptrend-gives-back_1d
idea tested: 130-02_aged-calm-uptrend-gives-back
step 5: no effect
step 6: not profitable enough
mode: one call
explorations: 2
cost: 0.4036 USD
---
## Findings
- **F1:** In rising calm markets the coins drifted up, not down. The next-day return averaged +0.49 % (t 2.37, about 502 coin-days). The 5-day return on the non-overlapping grid averaged +3.29 % (median +1.32 %, 60 % of 100 cases above 0). The short book lost accordingly: its mean daily return per coin-day was -0.10 % while the coins gained +0.36 %, with a Sharpe of -1.515 and a total move per case of -0.86 %, which is -2.9 times the 0.30 % trade cost.
- **F2:** The age of the calm uptrend did not grade the move down; the weak sign it showed points up. The age's rank correlation with the excess return was +0.096 at 5 days (p 0.34, 100 cases) and +0.224 at 10 days (p 0.12, 50 cases). The verdict's own slope t was -0.46, and its oldest third earned +3.31 % over 20 days.
- **F3:** The best candidates for the short side were the bottom terciles of the 20-day range position and of the 10-day return. Low range position gave -1.04 % excess over 5 days (t -1.02, about 27 cases). Low 10-day return gave -4.95 % excess over 10 days (t -1.65, 15 cases). Neither stands out from about 40 feature-and-horizon tests. The low range position does not hold across coins either: BTC -1.6 %, XRP -2.3 %, XMR +1.6 %, ZEC +2.7 %.
- **F4:** In rising calm, strength was followed by more strength, on the long side. The top tercile of the 20-day range position gave +6.56 % excess over 5 days (t 1.89), and a day above 1.5 of its 20-day swing gave +6.8 % (43 days). Both are continuation patterns, which the map already holds with 27 long strategies in rising calm.
- **F5:** Fridays in rising calm returned +1.88 % the next day (71 days), against -0.12 % to +0.77 % on the other weekdays. This is on the long side, off this research's short box, and it is one cut among many.
- **F6:** The sample is thin and concentrated. There were 507 rising-calm coin-days in 7 of the 18 explore windows, 368 of them in w14 and w15, and only 100 independent 5-day cases on 4 coins. A short-side pattern would need a large effect to show, and none did.

## Ideas
- No ideas: I looked at the regime's age, 1-, 5-, 10- and 20-day returns raw and scaled by swing, the 20-day range position, the 60-day drawdown, the gaps to the 50- and 200-day means, wicks, close location, the share of down days, volume, the swing ratio, the size of the day's move, weekday, coin and window; no pattern gives a short position in a rising calm market a move that can be told from chance, since the regime drifted up (F1) and every short-side split was under t 1.7 and changed sign between coins (F3).

Explorations: `exploration/` (each round's function and its result). Ideas: `ideas/`.
