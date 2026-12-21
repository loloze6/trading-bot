---
line: 7.c no effect
backtest: 133-03.c1.g1_calm-broad-fall-continues_1d
idea tested: 133-03.c1.g1_calm-broad-fall-continues
step 5: no effect
step 6: not profitable enough
mode: one call
explorations: 2
cost: 0.4320 USD
---
## Findings
- **F1:** Over all windows the tested idea shows nothing: the short-signed excess 5-day return is +0.12 % (t 0.18, 813 cases on 191 days), its size is +0.06 % per case (t 0.12, 400 days), or 0.004 of a usual 11.90 % move, and the book lost (Sharpe −0.20, yearly −12.9 %). In the explore half (w1–w18, 5 coins), however, calm broad falls on the 5-day grid were followed by a further fall beyond drift of −2.55 % (t −2.01, 145 cases, 65 days), so the later windows must have gone the other way, toward a rebound.
- **F2:** In the explore half the continuation depends on the grid's starting day. At 5 days the five grid offsets give −2.55, −2.46, −1.09, +0.93 and −1.38 % (t −2.01, −2.03, −0.84, +0.61, −1.16). At 10 days they give −6.20, −4.83, −3.20, −2.19 and −0.59 % (t −2.79 at offset 0, 32 days, falling to −0.21). This is a fragile effect resting on a few days, not a stable one.
- **F3:** The effect also depends on the year. Calm broad falls in the explore half were followed by −4.12 % in 2018 (44 cases), −4.38 % in 2019 (40), −2.22 % in 2020 (23) and +0.99 % in 2021 (38). The same pattern holds for shares of 0.9 or more (+1.49 % in 2021), so the continuation faded into a rebound as time went on, which matches the near-zero full-sample result in F1.
- **F4:** Inside calm falls, the size of the following move is graded by the share of other coins down only at the extreme. Shares of 0.9–1.0 give −3.25 % over 5 days (t −2.13, 115 cases, 55 days), while shares of 0.5–0.9 give +0.12 % (t 0.08, 30 cases). The 0.5–0.75 and 0.75–0.9 buckets read +0.56 % and −0.75 %.
- **F5:** The continuation sits in the falling trend. Calm broad falls in a falling trend give −3.58 % over 5 days (t −1.97, 79 cases) and −6.69 % over 10 days (t −2.14, 39 cases). With share ≥ 0.9 in a falling trend the readings are −3.99 % (t −1.97) and −7.67 % (t −2.18). In other trends they give −1.32 % (t −0.90) over 5 days, and in the choppy trend only −0.55 %.
- **F6:** In agitated markets the same broad falls (share ≥ 0.9) are followed by a small rebound of +0.87 % over 5 days (t 0.45, 83 cases) and +1.10 % over 10 days (t 0.27). Lone calm falls also rebound, by +2.13 % over 5 days (t 1.28), but on only 19 cases.
- **F7:** The brief's reversal of broad moves does not show anywhere. Calm broad rises (share down ≤ 0.1) are followed by −1.29 % over 5 days (t −0.98, 96 cases), and every broad-move cell in the explore half sits between t −2.8 and +1.3. Against a trade cost of 0.33 %, the full-sample total move of −0.43 % per case leaves no room. Only a 10-day move of the size seen in F5 (−6 % to −7 %) would cover the cost, if it holds outside the explore half.

## Ideas
- `133-03.c1.g1.c1_calm-bear-broad-fall-continues` (from F1, F2, F4, F5, F7): In a falling, calm market, a coin that has fallen over the last 3 days together with most of the run's other coins keeps falling over the next 10 days, and the further fall is larger the closer the share of other coins that fell over those 3 days comes to all of them.

Explorations: `exploration/` (each round's function and its result). Ideas: `ideas/`.
