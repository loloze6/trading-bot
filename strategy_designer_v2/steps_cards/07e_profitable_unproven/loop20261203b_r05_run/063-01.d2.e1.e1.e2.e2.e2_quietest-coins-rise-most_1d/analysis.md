---
line: 7.e profitable but not proven
backtest: 063-01.d2.e1.e1.e2.e2.e2_quietest-coins-rise-most_1d
idea tested: 063-01.d2.e1.e1.e2.e2.e2_quietest-coins-rise-most
step 5: no effect
step 6: profitable enough
mode: one call
explorations: 2
cost: 0.4202 USD
---
## Findings
- **F1:** The book's gain is mostly the rising calm market's own rise, not timing: on its 547 regime days it earned 30.18 bps a day (t 3.23), of which 17.92 bps was the market's own rise (the position held × the coin's mean daily return) and only 12.26 bps was timing (t 1.33). Holding the same coins on the same coin-days earned 39.97 bps.
- **F2:** The book is a near-permanent long on rising calm coins: it held a long on 87.5 % of its regime coin-days, a short on 12.2 % and was flat on 0.2 %, with a mean allocation of 0.58. On the explore half, 10-day grid returns inside the regime averaged +4.31 % (t 2.39, 94 cases), against +2.92 % for the same coins over all their windows.
- **F3:** The gain is concentrated in a few periods and days. Coin-days in 2020 earned 51.5 bps a day (496 coin-days), mostly in w14 (73.4 bps, 249) and w15 (44.7 bps, 204), while 2021 lost 17.5 bps (214) and w18 lost 21.9 bps (209). The ten best days summed 0.845 of the 1.70 total, which leaves 16.1 bps a day across the other 531 days.
- **F4:** The tested reading, a swing low against the coin's prior year, is unstable across periods. On the explore half the forecast's slope on the 10-day excess return was positive (0.0055, t 2.11, 94 cases, 53 days), but it came only from 2020 onward (t 2.44, 32 days), not from up to 2019 (t 0.50, 21 days). On all windows the verdict's slope fell to t 0.30 (130 days), so the check half points the other way.
- **F5:** Inside the regime, what the book's long also caught is a recent rise carrying on. The past 10-day return's slope on the next 10-day excess return was 0.444 (t 2.29, 85 cases, 48 days); its top quartile (+19.9 % past) was followed by +11.5 %, against −1.7 % after its bottom quartile (−11.7 % past). The same 10-day rise scaled by the 30-day swing had slope t 2.10 (73 cases, 42 days), and position in the 20-day range had slope t 2.38 (78 cases).
- **F6:** The low-swing effect and the rise effect overlap only partly. The forecast correlates −0.86 with the swing relative to the coin's median but only 0.23 with the past 10-day return. The rise effect in F5 matches ideas the map already holds in rising calm: "calm ten day rise continuation", "calm rise stretch ten days" and "calm rising range position".

## Ideas
- `063-01.d2.e1.e1.e2.e2.e2.e1_calm-swing-scaled-rise-continues` (from F1, F4, F5, F6): In a rising, calm market, the larger a coin's rise over the last 10 days against its usual daily swing over the last 30 days, the larger its rise over the next 10 days.

Explorations: `exploration/` (each round's function and its result). Ideas: `ideas/`.
