---
line: 7.d confirmed, not profitable
backtest: 134-01.g1.b1.g1_falling-calm-weak-rebound-slide_1d
idea tested: 134-01.g1.b1.g1_falling-calm-weak-rebound-slide
step 5: confirmed
step 6: not profitable enough
mode: one call
explorations: 2
cost: 0.4522 USD
---
## Findings
- **F1:** The book failed only on Calmar (0.17 against 0.75): a yearly return of +5.5 % against a deepest fall of 7.7 %, with a position on only 12 % of the regime's days and 14 trade entries in the explore half.
- **F2:** The losses come from trades closed before the 10-day horizon. The 11 trades held under 10 days lost a mean of 3.49 % after fees (sum −38.4 points), while the 17 trades held the full 10 days or more made a mean of +8.92 % (sum +151.6 points).
- **F3:** In falling calm bars, after a sharp fall followed by a slide, the coin keeps falling well past ten days. The short-side unusual move is +8.6 % at 5 days (t 3.9), +10.9 % at 10 days (t 4.0) and +18.2 % at 20 days (t 3.9, 17 cases, 82 % positive). Days 10 to 20 alone add a short return of +6.1 %, positive in 71 % of cases.
- **F4:** The signal carries the effect, not the regime alone. All falling calm bars give a short-side unusual move of +2.7 % at 10 days and +7.1 % at 20 days, and two-day slides below −1 usual move with no sharp fall give +4.2 % and +7.9 %. Both are well under the slide cases' +10.9 % and +18.2 %. Sharp falls that rebounded give +0.03 % at 10 days (t 0.02), so staying flat on rebounds is right.
- **F5:** The book's gain is spread over its trades rather than resting on one coin or year. The 10-day short return on entries averaged +11.0 % in 2018 (10 entries, 80 % positive) and +5.5 % in 2019 (4 entries). By coin it was +11.5 % on LTC, +8.7 % on XMR and +5.6 % on XRP. The deepest fall (2018, w9, 10 days, −7.7 %) sits inside this short, trade-sparse history.
- **F6:** With 14 entries, the explore half gives no reliable gradient beyond the slide itself. By fall size, two falls of 3 usual moves or more returned +34.6 % at 10 days, against −0.8 % for 3 entries and +7.8 % for 7 entries in the smaller bins. By past 20-day move the means were +4.1 %, +16.2 % and +10.1 %, with no order.

## Ideas
- `134-01.g1.b1.g1.d1_calm-slide-falls-twenty-days` (from F1, F2, F3, F4): In a falling, calm market, after a one-day fall that is sharp against the coin's usual daily move, the lower the coin's close two days later sits against the fall day's close (measured in usual daily moves, from a firm rebound down to a further slide), the larger the coin's fall over the next twenty days.

Explorations: `exploration/` (each round's function and its result). Ideas: `ideas/`.
