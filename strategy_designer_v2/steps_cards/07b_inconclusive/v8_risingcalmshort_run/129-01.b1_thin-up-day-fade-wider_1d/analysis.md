---
line: 7.b inconclusive
backtest: 129-01.b1_thin-up-day-fade-wider_1d
idea tested: 129-01.b1_thin-up-day-fade-wider
step 5: inconclusive
step 6: not profitable enough
mode: one call
explorations: 2
cost: 0.3875 USD
---
## Findings
- **F1:** Step 5's result points the way the idea predicts but falls short of the bar: +0.75 % drift-adjusted short return per case over 5 days (t 1.65, 441 cases on 299 days), and the test already used every coin and every fold available, so there is no more data to add.
- **F2:** On the explore half the effect is absent on thin up days taken together: +0.0 % ... specifically −0.46 % (t −0.42, 103 cases on 80 days) at 5 days, against −1.72 % (t −0.88, 63 cases on 54 days) for heavy up days, so the average is drowned by most thin days carrying nothing.
- **F3:** The effect lives at the lightest volumes only. The lightest fifth of up days (log volume ratio about −0.96) gives +2.34 % at 5 days (t 2.14, 44 cases; day-clustered +2.14 %, t 1.38) and +2.01 % at 3 days. The next four fifths give −1.29 %, −0.42 %, +0.11 % and −2.38 %. The OLS slope of the short return on lightness among thin days is still positive at 0.055 (t 2.67, 134 cases).
- **F4:** Among thin days the fade is carried by small rises. The lighter half with the smaller half of rises gives +2.54 % at 5 days (t 1.99, 22 cases on 20 days). The lighter half with larger rises gives +0.14 % (t 0.07). The less-light half with larger rises gives −4.73 % (t −1.48). By size terciles, the smallest rises (+0.38 % average) give +1.19 % (t 1.28) and the largest (+4.0 %) give −1.48 %.
- **F5:** Thin up days that close a weak 5-day stretch fade more (+0.98 %, t 0.60, 53 cases) than those closing a strong one (−1.98 %, t −1.62, 50 cases). A light-volume rise after an already strong week keeps going instead of being given back.
- **F6:** The effect is mixed across coins and windows, so it is weak rather than broad:
- **F7:** Size against cost: the total move per case is +0.04 % against a 0.30 % trade, because the coin's normal drift of −0.71 % in the short's direction eats the +0.75 % unusual move. Only the strongest cases (about +2.3 % to +2.5 % in F3 and F4) are large enough to pay.

## Ideas
- `129-01.b1.b1_thin-small-up-day-fades` (from F2, F3, F4, F7): In a rising calm market, an up day traded on lighter volume than the coin's own 30-day average volume is followed by a fall over the next 5 days, and the lighter that day's volume against the average and the smaller that day's rise, the larger the fall.

Explorations: `exploration/` (each round's function and its result). Ideas: `ideas/`.
