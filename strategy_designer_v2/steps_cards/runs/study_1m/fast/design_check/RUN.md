# Falls shared by nearly all coins (A23), rebuilt by the design session (2026-12-24)
Own code, Kraken joined hourly closes, the 24 live coins, 2018-01 to 2026-08-31. No cost unless said. Scripts: `falls.py` (the fact), `falls2.py` (settings, holding time, splits).

**The sign:** at an hour's close, more than 67 % of the coins are agitated (24 h of hourly moves over their 30 days, above the 80th percentile of all coins in the 12 months before the month) AND down over 24 h. One entry a moment: the first such hour, bought one hour later, the average coin held 24 h, the next moment at least 72 h later.
**Why this can't leak:** the state uses closes up to the hour; the percentile ends the month before; the entry is one hour later.

| Year | 2018 | 2019 | 2020 | 2021 | 2022 | 2023 | 2024 | 2025 | 2026 to 08 |
|---|---|---|---|---|---|---|---|---|---|
| Moments | 24 | 19 | 24 | 19 | 23 | 20 | 20 | 30 | 16 |
| Next 24 h, % | +0.44 | +0.78 | +2.19 | +3.90 | +1.22 | +1.23 | +1.75 | +1.06 | +0.61 |
| Up | 14 | 12 | 17 | 14 | 11 | 16 | 15 | 20 | 10 |

- 2018-21: +1.77 % (error 0.77), 66 % up; an ordinary 24 h +0.23. 2022-26: **+1.19 % (error 0.48)**, 66 % up; ordinary +0.03.
- The study's +236 bps weighs every hour; one entry a moment gives half of it. The yearly split "none in 2022-23, 246 in 2026" is not mine: it hangs on the settings.
- 24 neighbouring settings: 24 above the ordinary day since 2022 (+0.60 to +2.11 %), and 24 of 24 above it in 2018-21.
- It takes time: +0.12 % after 4 h, +0.69 after 12, +1.19 after 24, +1.28 after 48 (2022-26); the same delay in 2018-21.
- Splits (4 read, so a difference of 2 errors is ordinary): market up over 30 days +1.96 against +0.60 since 2022, no difference in 2018-21; bitcoin ahead +1.37 against +0.91, and +2.71 against +0.95 in 2018-21; a repeated fall (another in the 10 days before) +2.06 against +0.12 since 2022, the other way in 2018-21; the fall's depth says nothing since 2022.
- Two factors since 2022, 0.19 % in and out: 23 times a year x +1.00 % net = +23 % of the account a year, 0.064 % a day, in the market 1 day in 16. Worst -18.6 %. Without its 5 best moments +0.38 %.
**Limits:** the 24 coins are today's; three years of nine under 0.8 % (2018, 2019, 2026); found on 2022-26 by the study, so only 2018-21 is a second look, and only days to come will prove it.

## Is it a market ALREADY shaken (B26)? (`falls3.py`, same moments, cut at the middle value of the moments before)
| Agitation read over | 2018-21 more / less, next 24 h % | errors | 2022-26 more / less | errors |
|---|---|---|---|---|
| the last 24 h, the fall included (the study's) | +2.72 / +0.81 | 1.2 | **+3.47 / -0.08** | **3.8** |
| the 24 h before the fall began | +1.93 / +1.50 | 0.3 | +1.71 / +0.55 | 1.2 |
| the 3 days before | +2.50 / +0.90 | 1.1 | +2.32 / +0.11 | 2.4 |
| the 7 days before | +2.14 / +1.25 | 0.6 | +2.24 / -0.05 | 2.4 |

- The study's figures are found again to the digit since 2022. Best of 27 readings by luck: 3.1 errors in 95 of 100; it is at 3.8.
- The more agitated half is above 0 in nine years of nine on these coins (alive today: to be redone with dead ones in): 2022 +4.77 (7 moments), 2025 +3.94 (7), 2026 +0.39 (2).
- **The name is half right.** Shaking BEFORE the fall says something since 2022 and nearly nothing to 2021; what holds in both periods is the violence of the last 24 h, the fall itself in it. Yet the fall's depth alone says nothing since 2022: it is how much prices swing, not how far they went.
