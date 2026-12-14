---
line: 7.b inconclusive
backtest: 039-02.d3.b1_choppy-high-close-giveback-more-coins_1d
idea tested: 039-02.d3.b1_choppy-high-close-giveback-more-coins
step 5: inconclusive
step 6: not profitable enough
mode: one call
explorations: 2
cost: 0.4043 USD
---
## Findings
- **F1:** On the explore half, the next-day excess return falls as the close moves up the range, the direction the idea predicts, but only just clears 2 (slope -0.0102 per unit of close location, t -2.15, 600 regime bars on 416 days); this matches step 5's t of +1.71 on its sign-flipped forecast, so the effect is on the idea's side but small.
- **F2:** The effect sits almost entirely in the highest closes. The top fifth of close locations (mean +0.85) is followed by a next-day excess of -1.02 % (t -2.25, 120 cases). The middle three fifths are flat at +0.57 % to +0.59 %, and the bottom fifth gives +1.15 % (t 2.27). The line is not a steady slope; the short side lives at the very top.
- **F3:** The giveback after high closes shows on wide days only. High-close days in the wider half of ranges give -1.24 % next day (107 cases), while high closes on narrow days give +0.42 % (93 cases). By range tercile, the slope is t -2.05 on wide days against t -0.81 and -1.04 on narrow and mid days.
- **F4:** A version of close location that grows with the day's width, the close's distance above mid-range as a share of price, is clearer than the plain location. Its slope has t -2.82 (correlation -0.117) against t -2.15 for the plain location. In the upper half it has t -2.62 against -1.66, and its top fifth (+4.4 % above mid-range) gives -1.07 % next day.
- **F5:** This distance version holds the same sign on every coin with enough cases: BTC t -1.95 (109), ETH t -1.01 (85), LTC t -1.87 (191), ZEC t -2.71 (181).
- **F6:** Close location adds nothing beyond the day's own return in this regime. Fitted together, close location's coefficient falls to -0.000134 (t -0.02) while the day's return keeps t -1.98; the distance version also drops to t -0.07 beside the day's return (t -1.35). Most of what reads as a close-location effect here is the reversal of the day's rise, which contradicts the brief's "beyond the day's net change".
- **F7:** The effect is a one-day one. On non-overlapping grids the slope is t -2.15 over 1 day, -0.70 over 2 days, -0.39 over 3 days and -1.41 over 5 days, so a longer horizon does not sharpen it.
- **F8:** The per-case move barely pays for a trade. The total move per case is +0.38 % against a trade cost of 0.31 % (1.2 times), and the book loses (Sharpe -0.06, yearly -13.8 %). Only the strongest cases in F2 to F4, with about 1 % per case, are large enough to cover the cost.
- **F9:** The tested idea already used every coin and fold available on daily bars, so the same idea cannot be given more data; the clearer test is a narrower measure of the situation.

## Ideas
- `039-02.d3.b1.b1_wide-day-high-close-next-day-giveback` (from F2, F3, F4, F5, F7, F8, F9): In a choppy, agitated market, the farther a coin closes above the middle of its day's high-low range, measured as a share of its price, the larger its fall over the next day.

Explorations: `exploration/` (each round's function and its result). Ideas: `ideas/`.
