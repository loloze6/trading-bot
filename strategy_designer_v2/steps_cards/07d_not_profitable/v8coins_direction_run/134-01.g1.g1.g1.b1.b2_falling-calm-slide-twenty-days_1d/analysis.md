---
line: 7.d confirmed, not profitable
backtest: 134-01.g1.g1.g1.b1.b2_falling-calm-slide-twenty-days_1d
idea tested: 134-01.g1.g1.g1.b1.b2_falling-calm-slide-twenty-days
step 5: confirmed
step 6: not profitable enough
mode: one call
explorations: 2
cost: 0.5017 USD
---
## Findings
- **F1:** The Calmar fails because of the book's falls, which come in two kinds. The deepest is a slow 10.2 % fall in w8 that takes 142 days to reach its low, with a mean short position of only -0.12 while the coins fell 36.9 %. The next five are short squeezes: falls of 3.1 % to 7.7 % that reach their low in 1 to 5 days, while the book held shorts of -0.42 to -0.66 and the coins rose 5.3 % to 19.2 %. Over the regime's days the book's mean is 5.4 bps a day with a deepest fall of 10.2 %.
- **F2:** The effect comes early in the twenty days. The 17 signal bars of the regime fall -6.1 % by day 3 (t -3.10), -9.6 % by day 10 (t -3.48) and -15.0 % by day 20 (t -3.40). Days 10 to 20 add only -6.1 % (t -1.64) and swing more: their standard deviation is 15.3 %, against 11.4 % for days 0 to 10. The second half of the hold carries more risk and less reliable gain.
- **F3:** The sharp fall is not an effect on its own. In the same regime, sharp falls that rebounded (slide ≥ 0) are followed by +0.5 % over 20 days (n 15, t 0.16), against -15.0 % after failed rebounds (n 17). Two-day slides with no sharp fall before them give -3.9 % (n 264), about the regime's own -3.2 % (n 820).
- **F4:** The sharper the original fall, the cleaner the decline. The sharpest third of falls (-3.83 to -2.65 usual moves) gives f20 -31.6 % with a mean rise against the short of only +1.6 %. The two milder thirds give f20 -1.2 % and -9.9 %, with rises against the short of +5.3 % and +6.7 %. By the same thirds, the trades' mean net pnl is 15.8 %, against 4.8 % and 4.7 %.
- **F5:** Sizing by slide depth puts the largest shorts on the cases that earned least. The deepest third of slides (-2.28 to -1.28 usual moves) made a mean trade pnl of 2.1 % with f20 -3.2 %. The shallower thirds made 13.1 % and 14.0 % with f20 -21.0 % and -18.6 %. In the regime's signal bars, the deepest third gives f20 -6.5 %, against -28.2 % and -12.5 % for the others.
- **F6:** The gain rests mostly on one window. w9 carries 0.231 of the 0.367 summed daily book return, and its 5 cases fall -36.4 % over 20 days. w8's 6 cases fall only -4.5 %, yet the book was held on 73 % of w8's regime days, the window where its deepest fall sits.

## Ideas
- `134-01.g1.g1.g1.b1.b2.d1_falling-calm-slide-ten-days` (from F1, F2, F3): In a falling calm market, after a one-day fall that is sharp against the coin's usual daily move, the further the coin's close two days later sits below the fall day's close (in usual daily moves), the larger its fall over the next ten days.
- `134-01.g1.g1.g1.b1.b2.d2_sharper-fall-failed-rebound` (from F1, F3, F4, F5): In a falling calm market, when the coin's close two days after a one-day fall still sits below the fall day's close, the sharper that fall was against the coin's usual daily move, the larger its fall over the next ten days.

Explorations: `exploration/` (each round's function and its result). Ideas: `ideas/`.
