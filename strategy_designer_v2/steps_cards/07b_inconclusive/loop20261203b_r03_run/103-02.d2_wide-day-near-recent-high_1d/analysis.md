---
line: 7.b inconclusive
backtest: 103-02.d2_wide-day-near-recent-high_1d
idea tested: 103-02.d2_wide-day-near-recent-high
step 5: inconclusive
step 6: not profitable enough
mode: one call
explorations: 2
cost: 0.3654 USD
---
## Findings
- **F1:** Step 5's main measure points the way the idea predicts but falls short of the bar: top third minus bottom third of the forecast gives +2.16 % excess over 5 days, Welch t 1.76. In the explore half the same split gives +3.0 % (t 0.83) on only 101 non-overlapping 5-day cases from 4 coins (ADA, ETH, XMR, XRP). The other tested coins had almost no rising agitated days, so the test is short of cases rather than showing a reversed effect.
- **F2:** The supporting check fails because the near-high part only works on up-closing days. At 5 days, cases in the top third of nearness to the 20-day high gain +8.6 % excess when the day closed up (22 cases) but lose -4.1 % when it closed down (13 cases). The forecast's top third shows the same pattern: +7.9 % on up closes (20) against +0.2 % on down closes (15). This matches step 5's -1.21 % on its 58 down-close top-third cases.
- **F3:** The range alone, the brief's own situation, is clearest over 3 days rather than 5. Over 3 days the widest third of days beats the narrowest by +4.5 % excess (Welch t 2.10, 170 cases), with a Spearman correlation of 0.21. Over 5 days the same split is only +0.4 % (t 0.16), and over 10 days +0.4 % (t 0.07).
- **F4:** The 3-day range effect holds whether the wide day closed up or down, as the brief claims. Widest-third days earn +3.8 % excess when they closed up (26 cases) and +2.8 % when they closed down (32), against -1.4 % (31) and -1.1 % (25) for the narrowest third. Nearness to the high adds nothing at 3 days (top minus bottom third -0.1 %, t -0.05).
- **F5:** The size check runs against the 5-day book. Its unusual move is -0.96 % per case (t -1.18, 322 days) and its total move -0.40 %, which is -1.3 times the 0.32 % cost of a trade. The 5-day near-high blend therefore does not capture a move large enough to pay, whereas the 3-day widest-third excess of about +3 % (F3) is roughly ten times the cost.

## Ideas
- `103-02.d2.b1_wide-day-near-high-more-coins` (from F1): In a rising, agitated market, the wider a day's high-to-low range is against the standard deviation of its daily returns over the past 20 days, and the closer the coin's close stands to its highest close of the past 20 days, the larger the coin's rise over the next 5 days.
- `103-02.d2.b2_wide-day-rises-three-days` (from F3, F4, F5): In a rising, agitated market, the wider a day's high-to-low range is against the standard deviation of the coin's daily returns over the past 20 days, the larger the coin's rise over the next 3 days, whether the day closed up or down.

Explorations: `exploration/` (each round's function and its result). Ideas: `ideas/`.
