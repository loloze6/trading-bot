---
line: 7.b inconclusive
backtest: 132-02.g1.b1_heavy-rally-fade-more-coins_1d
idea tested: 132-02.g1.b1_heavy-rally-fade-more-coins
step 5: inconclusive
step 6: not profitable enough
mode: one call
explorations: 2
cost: 0.3840 USD
---
## Findings
- **F1:** In the explore half, the tested situation (a rise of at least 2 usual 20-day moves in a choppy agitated market) gives only 21 cases on 20 days. The next-day short-signed excess fade is +1.34 % with day-clustered t 1.27. It is gone by 2 days (-0.19 %, t -0.12) and 3 days (-0.44 %, t -0.20). Whatever fade there is lives in the one day the plan already measures, and adds nothing beyond it.
- **F2:** The test already uses every coin the data provides, on all four folds at 1d. Its 56 cases on 50 days are on the predicted side but short of the bar (+1.91 %, t 1.82), so no more daily data exists to repeat the test unchanged.
- **F3:** Heavier volume goes with a larger next-day fade, but the evidence is thin. The Spearman correlation of the volume ratio with the next-day fade is 0.33. By volume tercile the fade is -0.30 % (light), +1.22 % (mid) and +3.09 % (heavy, t 1.52, 7 cases). Within the rises of 2 usual moves or more, the heavier half fades +1.61 % (t 0.90, 11 cases) against +1.04 % for the lighter half (t 0.90, 10 cases). No group reaches t 2 except one of 7 cases.
- **F4:** The effect is mixed, not concentrated where the theory puts it. Rises of 1.5 to 2 usual moves on light volume fade the most (+2.20 %, t 4.21, 10 cases), the opposite of the volume reasoning. The rally-size terciles do not rank: +2.11 %, -1.13 %, +3.03 %. One year carries the explore half (2017: +5.82 %, t 2.27, 4 cases), while 2020 is -0.30 % (8 cases) and 2021 is +0.90 % (7 cases).
- **F5:** No coin carries the effect clearly. Next-day fades are +2.44 % on LTC (t 1.11, 7 cases), +0.32 % on ZEC (t 0.12, 6 cases) and +0.68 % on ETH (t 0.38, 4 cases). No part of the data shows the effect clearly while it is absent elsewhere.

## Ideas
- No ideas: The fade after a sharp rally in a choppy agitated market is on the predicted side at one day (F1, F2). But it is carried by a handful of cases, with no subset, coin, year, rally size or volume grade where it shows clearly (F3, F4, F5), and the test already used all the data the workflow provides, so no amendment or rerun would give a clearer answer.

Explorations: `exploration/` (each round's function and its result). Ideas: `ideas/`.
