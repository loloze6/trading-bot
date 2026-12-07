---
line: 7.c no effect
backtest: 107-02_climax-volume-quick-normalisation_1d
idea tested: 107-02_climax-volume-quick-normalisation
step 5: no effect
step 6: not profitable enough
mode: one call
explorations: 2
cost: 0.4895 USD
---
## Findings
- **F1:** The tested situation does have a positive move in the explore half, but it shows over 10 days, not over the plan's 5. In falling agitated markets, a climax of at least 2x the 20-day volume with the low held and volume back to normal is followed by an unusual move of +4.2 % over 5 days (t 1.55, 21 cases) and +6.4 % over 10 days (t 2.74, 15 cases, total move +9.1 %). The strategy's own active bars give +3.3 % over 5 days (t 1.38, 25 cases) and +3.6 % over 10 days (t 1.31, 19 cases). On all windows the test measured +0.44 % over 5 days (t 0.39, 112 cases).
- **F2:** The speed of the volume fade does not grade the rise. Split into slow, mid and fast terciles, the 5-day unusual move is +4.3 %, +3.6 % and +4.7 %, and the 10-day move is +6.8 %, +5.4 % and +7.3 %. In the full test the upper-minus-lower check could not even be computed (None).
- **F3:** What the market did instead is rise more when volume did not fade. After a held climax in falling agitated markets, the cases where volume had not yet returned to its 20-day average rose +7.4 % over 10 days (t 2.28, 9 cases) and +26.2 % over 20 days (t 3.07, 8 cases). The normalised cases rose +3.7 % (t 1.67, 8 cases) and -2.3 % (t -0.60, 6 cases).
- **F4:** The same holds for how high volume still stands. Over 10 days, the held climaxes whose current volume ratio is in the upper half rose +7.2 % (t 3.28, 8 cases), against +4.3 % (t 1.13, 9 cases) for the lower half.
- **F5:** The climax day's own direction separates the cases. Held climaxes whose climax day closed up were followed by +7.4 % over 10 days (t 3.72, 13 cases) and +19.1 % over 20 days (t 2.12, 10 cases). Those whose climax day closed down gave -0.2 % (4 cases) and +1.3 % (4 cases).
- **F6:** The edge needs agitation, which fits the brief's own falsification test. Over 5 days, the held-and-normalised situation gives +5.3 % in choppy agitated markets (t 1.98, 46 cases) and +4.3 % in falling agitated ones (t 1.51, 20 cases). It gives -2.4 % in choppy calm (t -2.03, 37 cases), -1.6 % in falling calm (t -1.16, 78 cases) and +0.5 % in rising agitated (73 cases).
- **F7:** The effect is thin and uneven. Every falling agitated bar alone rises +1.6 % unusual over 5 days (t 1.12, 103 cases) and +2.7 % over 10 days (t 0.73, 52 cases). By coin, BTC's held cases lose -1.7 % over 5 days while LTC, XRP and ZEC gain +3.5 % to +9.5 %. By year, the active cases lose -5.9 % over 10 days in 2020 and gain +9.7 % in 2019 and +8.9 % in 2021. The book's per-case total move over 5 days (+0.94 %) is only 3.2 times the 0.29 % cost of a trade.

## Ideas
- `107-02.c1_held-climax-heavy-volume` (from F3, F4, F1, F6): In a falling, agitated market, after a day whose volume stood far above its 20-day average, while the price has stayed above that day's low, a coin rises over the next 10 days. The higher its volume still stands above its 20-day average since the climax, the larger the rise.
- `107-02.c2_up-close-climax-absorption` (from F5, F1, F7): In a falling, agitated market, after a day whose volume stood far above its 20-day average and whose close ended above its open, while the price has stayed above that day's low, a coin rises over the next 10 days. The larger that climax day's rise from open to close, the larger the rise.

Explorations: `exploration/` (each round's function and its result). Ideas: `ideas/`.
