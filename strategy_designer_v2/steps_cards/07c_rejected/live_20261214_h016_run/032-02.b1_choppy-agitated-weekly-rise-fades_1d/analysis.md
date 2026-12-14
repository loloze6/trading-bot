---
line: 7.c no effect
backtest: 032-02.b1_choppy-agitated-weekly-rise-fades_1d
idea tested: 032-02.b1_choppy-agitated-weekly-rise-fades
step 5: no effect
step 6: not profitable enough
mode: one call
explorations: 2
cost: 0.3984 USD
---
## Findings
- **F1:** In choppy agitated markets the 7-day rise did not fade over the next 7 days: on the 7-day grid, the slope of the coin's excess 7-day return on its past 7-day return was +0.013 (t 0.13, 82 cases), and the excess return was +1.97 % after a rise (40 cases) against +1.80 % after a fall (42 cases).
- **F2:** In these markets the coins rose more than usual whatever the week before had done: the mean 7-day return was +4.0 % and the excess over the coins' normal drift +1.9 % (82 cases), so a short lost on the regime's days.
- **F3:** The largest rises did not fall back either: the top fifth of 7-day rises (mean +26.1 %) was followed by an excess 7-day return of +2.8 % (t 0.85, 17 cases), about the same as the bottom fifth (falls averaging -20.3 %, then +3.1 %, t 1.01).
- **F4:** Graded, the rise in this regime pointed toward continuation over shorter horizons: across 25 combinations of past length (1 to 7 days, rises only, scaled by volatility) and horizon (1 to 7 days), the mean excess return in the short's direction was negative in 20 of 25 and never had a t above 0.6. The slope was positive (a larger rise, a larger next move up) with t 2.64 for a 3-day rise over 5 days (60 cases), 2.26 for a 5-day rise over 5 days (59 cases), and 1.90 for a 7-day rise over 3 days (95 cases).
- **F5:** After a 3-day rise in this regime the next day rose with the rise's size: the excess 1-day return went from -0.77 % in the smallest quarter of rises to +1.10 % in the largest (about 72 cases each). The correlation was positive for 5 of 6 coins (BTC +0.22, DOGE +0.36), and the excess return was within ±1 % in every coin (about 0 for ZEC) and in every year but 2017 (+2.2 %).
- **F6:** The fade of a rise belonged to another regime: the slope of the next day's excess return on a 3-day rise was t -2.90 in falling agitated markets (272 bars), against t +1.00 in choppy agitated ones (286 bars), so the giving back the brief describes was stronger outside its regime, not inside it.
- **F7:** Where a 7-day rise closed within its 7-day range gave no usable short signal in this regime: closes in the upper two quarters (location 0.80 and 0.93) were followed by excess 1-day returns of -0.69 % and -0.44 %, against +0.54 % and +1.73 % in the lower two (about 75 cases each). The ordering was not monotonic and no t reached 1.

## Ideas
- No ideas: In choppy agitated markets a coin's rise over the past days was followed by no fall at any horizon from 1 to 14 days (F1, F3, F4), and if anything by a further rise (F2, F4, F5); the giving back appears only in falling agitated markets (F6), which is off the theme. The theme's effect is not in the data, and no short-side pattern in this regime (F7) is strong enough to act on.

Explorations: `exploration/` (each round's function and its result). Ideas: `ideas/`.
