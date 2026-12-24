# Direction 25 (a), `falling/hedge`: the market taken out of the bot and of `all24` (2026-12-24)
**State: closed. 4 variants, no candidate. A hedge moves the gain from the rising months to the falling ones; it makes none.** Nothing from 2025 on was kept in memory or read.
Rule: `hedge.py`; attack on the variant that met its conditions: `attack.py`. Each committed before its first run. Days of every version: `tables/daily.csv.gz`.

## 2022 to 2024 (36 months: 20 falling, of which 17 by more than 5 %; 8 flat; 11 rose more than 5 %)
Average gain a month, % of the account, with its error; each book at the one size that gives it, bare, a swing of 20 % a year. All costs in, the hedge's too.
| | Falling (20) | Flat (8) | Rose over 5 % (11) | All (36) | Sharpe | Worst fall |
|---|---|---|---|---|---|---|
| The bot | +0.70 ± 0.67 | +1.84 ± 1.06 | +10.36 ± 2.42 | +3.84 | 2.32 | 14.6 % |
| less bitcoin | +1.47 ± 0.73 | +0.88 ± 1.17 | +6.57 ± 2.12 | +2.94 | 1.91 | 15.4 % |
| **less the 25 coins** | **+2.93 ± 0.78** | +2.05 ± 1.12 | +6.63 ± 1.91 | +3.93 | 2.70 | 10.0 % |
| `all24` | -0.47 ± 1.17 | -0.64 ± 1.92 | +4.94 ± 1.39 | +1.40 | 0.84 | 19.4 % |
| less bitcoin | -0.06 ± 1.29 | -1.31 ± 1.91 | +3.41 ± 1.22 | +1.03 | 0.61 | 23.5 % |
| less the 25 coins | +0.62 ± 1.27 | -0.76 ± 1.89 | +2.89 ± 1.22 | +1.32 | 0.80 | 18.2 % |

("Falling" is every month under its start, so 3 of the 20 are also in "flat".) The hedge is small, 0.13 to 0.17 of the account for the bot, and cheap: about 0.2 % a year to trade. What it costs is the market's rise: 12 % a year with bitcoin, 0 with the 25 coins, which did not rise on
average in these years.

## The bot less the 25 coins met its three written conditions. Then the attack
| Asked | Found | |
|---|---|---|
| The 18 days missing from the bot's file put back | falling +2.81 ± 0.77; against bare +2.10 ± 0.61; **all months +0.02 ± 0.62**; Sharpe 2.31 to 2.64 | holds |
| At an equal worst fall of 20 %, more gain a day in both periods | 2022-24: 0.166 to 0.245 %; **2018-11 to 2021: 0.293 to 0.209 %** | fails |
| A lead in Sharpe beyond luck | +0.33 ± 0.34 in 2022-24, no lead in 25 draws of 100; **-0.07 over all years** | fails |
| By year, the hedge alone, % of the account | 2019 -8, 2020 -14, 2021 -31, 2022 +15, 2023 -14, 2024 0 | one good year of six |
| Without its 3 best falling months | +1.16 ± 0.32 | still there |
| Can it be had | 42 % of its money is on the bot's 25 coins, 59 % on coins with a funding rate on file | not proven |

Doing better than bare when coins fall is half given: the hedge sells what falls. **It is a choice of when to be paid, not a gain**: worth it only for someone who wants smaller falls and accepts less in a rise.
The bot itself does not lose in falling months (+0.70 ± 0.67, 13 of 20 up): it earns little there and most of its money in the 11 rising ones. Its line is flattered: its ideas were confirmed on all years.

## My fault, and what it changed
The first run said "no pass". Its two accounts of the same hedge did not agree (26 % a year lost against 6): the bot's file has no line for the first day of each 4-month window (18 days), my rule asked for 60 full days, and the
hedged bot lost half its days. Repaired (55 days of 60 are enough; the run stops if the books do not have the same days), the verdict of one variant turned to "pass": hence the attack. No figure of the first run was sent. `all24` did not change.

## Not looked at
Other lengths than 60 days, a hedge only while the market falls (a bet on the market's way: other directions), the basket on Kraken's own coins and prices.
