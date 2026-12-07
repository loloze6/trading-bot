---
line: 7.c no effect
backtest: 036-02.g2_rising-agitated-rally-continues_1d
idea tested: 036-02.g2_rising-agitated-rally-continues
step 5: no effect
step 6: not profitable enough
mode: one call
explorations: 2
cost: 0.4686 USD
---
## Findings
- **F1:** The largest scaled one-day rises are the ones that fail. In rising agitated bars, a 1-day return above 1 mean 30-day range was followed by -1.0 % unusual over 3 days (t -0.33, 23 cases), -6.3 % over 5 days (t -2.57, 14 cases) and -10.2 % over 10 days (t -4.18, 9 cases). Above 1.5 ranges it was -7.0 % over 3 days (6 cases). The plan only selected rises of at least 1 range, which is this failing zone.
- **F2:** Moderate scaled one-day rises (0.5 to 1 range) did continue over 3 days, by +4.2 % unusual (t 3.10, 56 cases). The gain rests on two years, 2017 (+5.7 %, t 2.48) and 2021 (+4.5 %, t 2.21); 2020 was -0.6 % and 2019 was -1.2 %. By coin it held on BCH (+10.3 %), BTC (+3.8 %), ETH (+6.1 %) and ZEC (+6.2 %), and went negative on ATOM (-1.1 %) and DOGE (-2.7 %).
- **F3:** The one-day scaled rise is not graded over 3 days. Spearman rho with the unusual move is 0.037 (448 cases). On the positive side the terciles run +1.0 % (low), -0.7 % (mid), +2.5 % (high, t 1.85), and the shape is an inverted U across the buckets (+4.2 % at 0.5–1, +1.1 % at 1–1.5, -7.0 % above 1.5).
- **F4:** A multi-day scaled rise, the brief's own "risen sharply over the last few days", is graded over a longer horizon. For the 5-day scaled rise over the next 10 days, rho is 0.20 (78 cases), with terciles -0.2 % (low), -1.1 % (mid), +7.7 % (high, t 1.94). For the 3-day scaled rise over 10 days, rho is 0.18 (73 cases), with the high tercile at +5.4 % (t 1.13). For the 10-day scaled rise over 10 days, rho is 0.19 (81 cases), with the high tercile at +5.6 % (t 1.09).
- **F5:** The 3-day scaled rise over the next 3 days leans the theme's way and is larger than the one-day measure. Rho is 0.088 (244 cases), the high tercile is +2.5 % (t 1.82) and the 0.5–1 bucket is +3.3 % (t 2.26).
- **F6:** Cost was not what sank the test. The tested cases' total move of +1.25 % per 3 days is 3.8 times the 0.33 % cost of a trade. The book fails because its unusual move cannot be told from 0 (t 0.88) and its Calmar is only 0.17.

## Ideas
- `036-02.g2.c1_multi-day-rally-continues-longer` (from F4, F1, F3): In a rising, agitated market, a coin whose 5-day return is large against its average daily high-to-low range over the past 30 days keeps rising over the next 10 days, and the larger that range-scaled 5-day rise, the larger the further gain.
- `036-02.g2.c2_three-day-scaled-rally-continues` (from F5, F3, F1): In a rising, agitated market, a coin whose 3-day return is large against its average daily high-to-low range over the past 30 days keeps rising over the next 3 days, and the larger that range-scaled 3-day rise, the larger the further gain.

Explorations: `exploration/` (each round's function and its result). Ideas: `ideas/`.
