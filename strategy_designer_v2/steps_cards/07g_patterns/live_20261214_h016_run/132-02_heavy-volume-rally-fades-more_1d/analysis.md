---
line: 7.g patterns
backtest: 132-02_heavy-volume-rally-fades-more_1d
idea tested: 132-02_heavy-volume-rally-fades-more
step 5: inconclusive
step 6: not profitable enough
mode: one call
explorations: 2
cost: 0.5911 USD
---
## Findings
- **F1:** In choppy agitated bars, heavy volume marks the rallies that fade, but only over the next day. Among regime days with a rise of at least 1.5 of the 20-day swing, the heavy-volume half (volume at least 2.06 times its prior 20-day mean) is followed by a 1-day short-side unusual move of +2.67 % (t 2.12, 22 cases on 20 days, strength 0.45). The light half shows +0.10 % (t 0.12, 22 cases). By 3 days the heavy half's edge has faded to +1.78 % (t 0.78), so the 3-day horizon of the tested idea dilutes it. Its t of about 2 must be read against the roughly 30 groupings examined.
- **F2:** Over the tested 3-day horizon, the brief's two claims do not show. On a non-overlapping 3-day grid of all choppy agitated bars, short-side unusual moves by volume-ratio quartile range only from -1.06 % to -0.45 %, with every t between -0.75 and -0.37. The Spearman correlation of volume ratio with the move is 0.03 (201 cases). Step 5 found the heavy-minus-light difference at -0.46 %.
- **F3:** Choppy agitated coins tend to rise, which works against any short there. All regime grid cells give a 3-day short-side unusual move of -0.79 % (t -1.10, 201 cases) and a total of -1.56 %. After a moderately positive 20-day stretch (r20z 0.14 to 0.93), the next 3 days give -4.34 % (t -3.02, 108 cases on 99 days) and the next 10 days give -11.6 % (t -3.85, 103 cases). This is continuation, which a short cannot use.
- **F4:** A sharp rally that comes on top of an already stretched 20-day rise fades more than one that does not. For rallies of at least 1.5 swings with r20z above 0.99, the short-side unusual move is +2.44 % over 1 day (t 2.06, 22 cases) and +3.60 % over 3 days (t 1.92, 20 cases). Rallies with a lower r20z give +0.33 % (t 0.39) and -1.74 % (t -0.86). The t is again only about 2 among many angles.
- **F5:** Weekday groupings of the 3-day short-side move swing from -4.58 % (Saturday, t -3.27) to +3.75 % (Thursday, t 2.89) on 26 to 33 cases each. There is no reason for this on the brief's theme, and with seven groups it is likely chance, so no idea is drawn from it.
- **F6:** Cost is not the obstacle here; weak evidence is. The tested idea's unusual move is +1.16 % per case against a trade cost of 0.31 %, but its t is 1.05 (48 days). The book's Sharpe is -0.04, with 12 % of regime days in a position.

## Ideas
- `132-02.g1_heavy-volume-rally-next-day-fade` (from F1, F2, F6): In a choppy, agitated market, after a day whose rise is large against the coin's usual daily swing over the past 20 days, the price falls over the next day, and the fall is larger the heavier that day's volume against its 20-day average volume.

Explorations: `exploration/` (each round's function and its result). Ideas: `ideas/`.
