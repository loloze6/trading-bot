---
line: 7.c no effect
backtest: 134-04_spread-fall-continues_1h
idea tested: 134-04_spread-fall-continues
step 5: no effect
step 6: not profitable enough
mode: one call
explorations: 2
cost: 0.4337 USD
---
## Findings
- **F1:** The market did the opposite of the tested idea. Among the largest third of 24-hour falls, measured as the fall over the coin's usual 24-hour swing, those made on the most evenly spread volume (the most even third, by the top-3-hour share) rebounded by an unusual +2.94 % over the next 48 hours (strength +0.29, t 2.73, 146 cases on 111 days). The same rebound shows over 24 hours (+2.97 %, t 2.84), 72 hours (+4.20 %, t 2.78) and 96 hours (+3.38 %, t 1.90).
- **F2:** The rebound is graded by how even the volume was. After large falls, the 48-hour unusual move is -0.01 % for the burst third (t -0.02, 257 cases), +1.72 % for the middle third (t 2.28, 202 cases) and +2.94 % for the even third (t 2.73). Over all falls, the top quintile of fall size × evenness rebounds +2.33 % (t 3.65, 363 cases on 226 days). The top quintile of fall size × burstiness gives only +0.83 % (t 1.28). A regression on falls finds that a deeper fall combined with more even volume predicts a higher return (interaction t -2.84, on a negative fall z).
- **F3:** The tested idea measured very few of these situations. The plan's condition (top-3 hours ≤ 25 % of the day's volume) held on only 3.2 % of the 48-hour grid bars. Its graded short over 865 cases lost the unusual move (-0.17 %, t -0.39), which is the short side of the rebound in F1.
- **F4:** The even-fall rebound is stable across periods and coins. Over 48 hours it is +3.36 % in w1–w14 (t 1.97, 74 cases) and +2.51 % in w15–w18 (t 1.93, 72 cases). It is positive on all 10 coins with cases, from DOGE +0.53 % to ATOM +4.57 % (ZEC +3.86 %, t 2.07, 37 cases).
- **F5:** The rebound sits in rising and choppy markets, not falling ones. The 48-hour unusual move after large even falls is +4.73 % in a rising trend (strength 0.46, t 2.99, 51 cases), +3.73 % in a choppy trend (t 2.07, 41 cases) and +0.05 % in a falling trend (t 0.03, 34 cases). By agitation it is +2.99 % agitated (t 2.08) against +0.54 % calm (t 0.43).
- **F6:** The mirror case does not show. Large rises on evenly spread volume do not continue: the top quintile of rise size × evenness moves -0.01 % over 48 hours (t -0.01, 367 cases), and no quintile differs from zero (all |t| < 0.9).
- **F7:** The rebound's size covers the cost. Its unusual move per case (+2.94 % over 48 hours, F1) is about 8.6 times the 0.34 % cost of one trade.

## Ideas
- `134-04.c1_even-volume-fall-rebounds` (from F1, F2, F3, F4, F7): When a coin's 24-hour fall is made on volume spread evenly across many of the day's hours, the price rebounds over the next two days, and it rebounds more the larger the fall and the more evenly the day's volume was spread across its hours.
- `134-04.c2_even-fall-rebounds-uptrend` (from F1, F2, F5, F7): In a rising market, when a coin's 24-hour fall is made on volume spread evenly across many of the day's hours, the price rebounds over the next two days, and it rebounds more the larger the fall and the more evenly the day's volume was spread across its hours.

Explorations: `exploration/` (each round's function and its result). Ideas: `ideas/`.
