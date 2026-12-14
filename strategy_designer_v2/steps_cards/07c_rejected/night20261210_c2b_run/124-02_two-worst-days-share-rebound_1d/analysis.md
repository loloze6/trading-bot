---
line: 7.c no effect
backtest: 124-02_two-worst-days-share-rebound_1d
idea tested: 124-02_two-worst-days-share-rebound
step 5: no effect
step 6: not profitable enough
mode: one call
explorations: 2
cost: 0.4195 USD
---
## Findings
- **F1:** Inside falling agitated bars, the share of the 10-day fall made by the two worst sessions predicts nothing over the plan's 5 days. The highest share quintile (median share 5.1) earned -0.15 % in excess over 5 days (n 11), against +3.8 % for the lowest quintile (median 0.81, n 8). The Spearman rho of share against the 5-day excess return was -0.020 (n 34), and step 5's pooled slope t was -1.05 on 279 cases.
- **F2:** Fallen cases did not beat ordinary days in the same market. Regime bars with no 10-day fall had a 5-day excess of +2.55 % (t 1.67, n 45). Fallen cases had per-coin 5-day means of -2.3 % (ETH, n 10), +1.6 % (LTC, n 13) and +1.1 % (XMR, n 9).
- **F3:** A rebound does exist in this market, but it follows the burst itself and fades fast. In falling agitated bars, the quintile with the sharpest 2-day fall against the coin's 60-day daily swing (z from -1.69 to -0.34) earned +3.9 % in excess over the next 2 days (t 2.89, n 37). Over 3 days it earned +3.1 % (t 1.47, n 22), and over 5 days only +1.5 % (t 0.48, n 14). The next quintile earned -2.3 % over 2 days (t -2.68, n 34).
- **F4:** The sharpest one-day falls show the same short rebound. Their quintile earned +3.5 % in excess over the next 2 days (t 2.31, n 33), against -0.3 % to +1.2 % for the other quintiles.
- **F5:** The rebound is gone once the burst is old. When the 10-day window's worst day was 0-1 days back, the 5-day excess was +4.9 % (t 1.29, n 9) and the 10-day excess +10.0 % (t 1.62, n 8). When it was 5-9 days back, the 5-day excess was -2.5 % (t -1.30, n 18) and the 10-day excess -11.1 % (t -3.62, n 6). The share measure mixes fresh and stale bursts.
- **F6:** The sharp 2-day-fall rebound over 3 days was positive in every year: 2019 +4.0 % (n 11), 2020 +4.7 % (n 5), 2021 +0.1 % (n 6). It was positive on LTC (+6.2 %), XMR (+2.8 %) and ETH (+1.6 %), but negative on ATOM (-3.2 %, n 3).
- **F7:** The rebound is not graded across the whole range. The Spearman rho of the 2-day z against the 2-day excess was -0.003 (n 168), and the one-day z against it was 0.001 (n 168). The effect sits in the most violent falls only, so a graded test must lean on their size.

## Ideas
- `124-02.c1_two-day-burst-quick-rebound` (from F3, F5, F6, F7): In a falling, agitated market, the larger a coin's fall over its last 2 days measured against its usual daily swing, the more the coin rises over the next 2 days.
- `124-02.c2_one-day-crash-quick-rebound` (from F4, F5, F7): In a falling, agitated market, the larger a coin's one-day fall measured against its usual daily swing, the more the coin rises over the next 2 days.

Explorations: `exploration/` (each round's function and its result). Ideas: `ideas/`.
