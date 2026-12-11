---
line: 7.c no effect
backtest: 060-01.d1.b1_wide-day-upper-close-next-day-fade_1d
idea tested: 060-01.d1.b1_wide-day-upper-close-next-day-fade
step 5: no effect
step 6: not profitable enough
mode: one call
explorations: 2
cost: 0.4015 USD
---
## Findings
- **F1:** The tested fade is absent. The |forecast|-weighted next-day short excess was +0.116 % (t 0.19, 146 case days). The size check gives an unusual move of -0.02 % per case (t -0.03, 127 days), -0.002 of a usual 5.26 % move, against a trade cost of 0.31 %.
- **F2:** In falling agitated bars, the close's position in its range does not grade the next day. The Spearman correlation of location with the next-day return is -0.034 (p 0.52). Among upper-half closes, the short excess by location band is -0.06 % (0.5–0.7, t -0.13), -0.47 % (0.7–0.85, t -0.85), -0.04 % (0.85–0.95, t -0.06) and -0.29 % (0.95–1, t -0.44): it never turns positive near the high.
- **F3:** What the market did instead on the theme's wide days was rise. Falling agitated wide days had positive long-direction next-day excess in every location quarter: top quarter +0.55 % (26 cases, t 0.68), second quarter +2.25 % (t 1.90).
- **F4:** The strategy's own cases rose too. Their long-direction excess was positive on every coin: ATOM +4.96 % (5 cases, t 3.19), BTC +0.77 % (13), XMR +0.77 % (6), ZEC +0.96 % (5). In 2021, which holds 22 of the 29 cases, it was +2.02 % (t 3.02).
- **F5:** In falling agitated markets, strength carried on rather than faded. Over 3 days, the short excess by 5-day-return quartile falls steadily: -0.10 %, -1.03 %, -1.57 %, -2.50 % (top quartile t -1.89, 30 cases). Among upper-half closes over 5 days, the top quartile reaches -4.72 %.
- **F6:** The only pocket where the fade appears is a high close that comes as a bounce inside a falling week. Upper-half closes whose 5-day return was below about -1.6 % gave +0.88 % next-day short excess (49 cases, t 1.66) and +1.13 % over 2 days (24 cases, t 1.01). The next 5-day-return quartile gave -0.99 % (t -1.92).
- **F7:** A large down day in a falling agitated market rebounds the next day. The lowest day-return quintile gave +1.43 % long-direction excess (73 cases, t 2.74). This is the long side, outside the research's short-only box.

## Ideas
- `060-01.d1.b1.c1_bounce-in-falling-week-high-close-fade` (from F6, F2, F5): In a falling, agitated market, on a day that closes in the upper half of its high-low range after the coin has fallen over its last 5 days, the deeper that 5-day fall, the larger the coin's fall over the next day.

Explorations: `exploration/` (each round's function and its result). Ideas: `ideas/`.
