---
line: 7.a not observable
backtest: 133-02_close-pinned-near-fall-low_1d
idea tested: 133-02_close-pinned-near-fall-low
step 5: not observable
step 6: not profitable enough
mode: one call
explorations: 1
cost: 0.3540 USD
---
## Findings
- **F1:** The situation is rare. In the explore half, only 5 of 5,726 coin-days (0.09 %) met both conditions: a sharp fall (3-day return ending 3 bars ago at or below −2 usual moves) inside the rising, agitated regime. So the full record gave 19 cases on 16 days, against the plan's minimum of 30.
- **F2:** The rarity comes from the two conditions working against each other. Sharp falls occur on 1.41 % of all coin-days (81 of 5,726). Inside rising agitated they occur on only 0.40 % of its days (5 of 1,237), because a coin whose close has held above its 200-day mean for 20 days seldom drops two usual 3-day moves.
- **F3:** Few coins actually ran, so the cases come from a narrow base. Of the 12 coins in the brief, only 7 have bars in the explore half. LTC (2,190 bars), XMR (1,341) and XRP (1,096) carry most of them. ADA, DOGE, ALGO and TRX have 610, 245, 122 and 122 bars. CRV, GRT, FIL, AVAX and NEAR have none.
- **F4:** The rising, agitated regime covers 21.6 % of the coin-days (1,237 of 5,726). It is missing on many coin-days because the agitation is often "unknown": 985 coin-days, e.g. 350 of LTC's 2,190 and 142 of ADA's 610.
- **F5:** The situation clusters in a few periods:
- **F6:** Even with 19 cases, the effect measured is large and fairly sure:

## Ideas
- `133-02.a1_feeble-rebound-all-coins` (from F1, F2, F3, F6): In a rising, agitated market, after a sharp fall over the last three days, the closer the coin's close stays to the low of that fall over the following three days, the more it falls over the next five days.

Explorations: `exploration/` (each round's function and its result). Ideas: `ideas/`.
