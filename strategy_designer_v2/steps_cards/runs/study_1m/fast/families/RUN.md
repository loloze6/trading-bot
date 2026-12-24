# Dig 15: does a family of strategies have a memory? (asked by the design session, 24 December 22:35 Paris)

## In short
**Not shown: a family's last 12 months say nothing we can read of its next year (link +0.13, error 0.32, to 2024). No variant is made; equal weights stay.** And the split that gave the idea is not there in money: on all daily ideas, in 2025-26, those that follow a move made more (Sharpe 0.76) than those that buy falls (0.17). It was only there once the trend had been taken out.
**What this can not say:** there are about 3 separate families and 6 years: only a link over about 0.6 could have been seen. "Not shown", not "none".

## 1. To 2024, the answer (read first and alone)
Net Sharpe of each family by year, one hour late, each coin's cost:
| Family | Ideas | 2018 | 2019 | 2020 | 2021 | 2022 | 2023 | 2024 |
|---|---|---|---|---|---|---|---|---|
| Follows a move | 284 | -0.50 | 0.82 | 2.26 | 1.64 | -1.11 | 0.54 | 1.82 |
| Buys a fall | 127 | 0.49 | 0.37 | 2.07 | 1.88 | -0.56 | 1.67 | 0.81 |
| Sells a rise | 62 | 2.32 | 0.40 | -0.27 | -0.15 | 0.76 | -2.02 | -0.58 |
| Weekday | 40 | 0.74 | 2.10 | 2.46 | 2.04 | -0.46 | -0.04 | 2.78 |
| Other | 36 | 0.46 | 0.87 | 2.04 | 1.81 | -0.94 | 1.15 | 2.29 |
| Against both ways | 24 | 1.68 | 1.05 | 1.68 | 1.01 | 0.19 | -0.72 | 0.28 |

| Link with the next year, less the year's average | Votes | Link | Error | Names dealt again do as well: same deal all years, each year |
|---|---|---|---|---|
| **Last 12 months (the one judged)** | 36 | **+0.13** | **0.32** | 12, 24 of 100 |
| Last 6 months | 36 | +0.19 | 0.28 | 8, 13 |
| Last 24 months | 30 | -0.03 | 0.32 | 68, 59 |
| 12 months, first ideas only | 36 | +0.20 | 0.30 | 7, 14 |
| 12 months, one voice a brief | 36 | +0.24 | 0.29 | 8, 10 |
| 12 months, without "other" | 30 | +0.13 | 0.29 | 17, 28 |

- **Mark (over 2 errors and over 95 of 100 deals): NO.** Not less the average: +0.14 (0.27), +0.15 (0.34), -0.14 (0.39). Nine links looked at, none passes.
- Families good or bad for ever, with no memory at all, would give +0.17 in the middle (-0.25 to +0.57): what is seen is that, or nothing.
- In money: the two best families of the last 12 months against the two worst, next year's Sharpe: -0.12, +1.17, +1.41, -0.99, -2.22, +1.71 (2019 to 2024): +0.16 on average, error 0.63.
- 3.2 separate families: buying falls, following and "other" go together (links 0.35 to 0.69); selling rises goes the other way (-0.45, -0.21).

## 2. With 2025 and 2026, the years that gave the idea (read after, not counted)
| Family | 2025 | 2026 | 2025-26 | The bot's own: number, bps of the account a day 2018-21, 2022-24, 2025-26 (errors) |
|---|---|---|---|---|
| Follows a move | 0.78 | 1.27 | **0.76** | 27: 0.20 (2.5), 0.16 (1.3), **0.22 (1.4)** |
| Buys a fall | 0.08 | 1.05 | **0.17** | 22: 0.53 (2.8), 0.27 (1.3), **0.16 (0.8)** |
| Weekday | 0.34 | none runs | 0.34 | 16: 0.54 (3.3), 0.54 (3.1), -0.01 (-0.1) |
| Other | 1.13 | -0.10 | 0.64 | 6: 0.05, 0.06, -0.01 |
| Sells a rise | -0.26 | -2.22 | -0.45 | 1: 0.29, 0.01, -0.16 |
| Against both ways | -0.66 | -0.90 | -0.63 | 1: about 0 |

- Link of 12 months with these years in: +0.24, error 0.23; 6 months +0.31, error 0.19: under 2 errors too.
- **The split is as wide by luck 70 times in 100:** widest less narrowest 1.39, weeks of 2018-24 drawn again give 1.79 in the middle; follows less buys a fall +0.59, the other way from what B12 led to expect.
- Only 158 of the 573 run into 2026. On those alone: follows 0.33, buys a fall 0.37 in 2025-26: no split either.

## 3. Why B11 and B12 saw one (`bot.py`, a description made after)
Choice of days only, before costs, yearly Sharpe 2025-26 (errors), split in two as B11 did: what ten plain things of the market explain ("trend part") and the rest.
| | Trend part, 573 ideas | Rest, 573 | Trend part, the bot's | Rest, the bot's |
|---|---|---|---|---|
| Follows a move | -1.17 (-1.6) | 1.12 (1.5) | -1.00 (-1.4) | 0.75 (1.4) |
| Buys a fall | 0.09 (0.1) | 1.68 (2.2) | 0.00 (0.0) | 1.54 (2.2) |
| Weekday | -1.45 (-1.6) | 0.93 (1.1) | -2.14 (-2.3) | 0.51 (0.6) |

B12's order (falls first) is found again in the rest. But a follower's trend part is most of what it is: money is made with both parts, with the coins chosen and with the average side held, and there the followers did not lose. So "the families that buy falls kept their gain while the trend lost it" describes a part of their gain, not strategies one could weigh.

## 4. How the ideas were written
| Family | First ideas | Briefs 1 to 31 | 32 to 63 | 64 to 98 | 99 on |
|---|---|---|---|---|---|
| Follows a move | 30 | 114 | 83 | 11 | 74 |
| Buys a fall | 43 | 47 | 40 | 7 | 33 |
| Sells a rise | 7 | 3 | 27 | 31 | 1 |
| Weekday | 1 | 39 | 1 | 0 | 0 |
| Other; against both | 4; 6 | 20; 14 | 7; 7 | 2; 2 | 7; 1 |

All were written in November and December 2026 (first run files: 2026-11-16) by writers who had read 2018 to 2025: no idea is older than the years it is judged on, so dates of writing separate nothing. 40 weekday ideas come from 4 briefs: one idea and its children. The best family to 2021, the weekday one (2.19), received no idea after brief 63: gains did not plainly draw more ideas.

Hourly and 4-hour ideas beside (104 and 42, own net, not late): 4 h -0.54, 0.73, 2.69, 2.06, -1.04, 1.31, 1.96, 0.48, 0.87 (2018 to 2026); 1 h -2.72, -1.84, 0.39, -0.20, -3.88, -3.78, -1.58, -3.57 (2018 to 2025): the hourly ones, failures in, lose 7 years of 8, not only since 2025.

## Facts for the register
| Fact, size and error | Years, coins | Why | Where it stops | What it can serve | File |
|---|---|---|---|---|---|
| **A family's past year does not tell its next**: link +0.13 (0.32), 6 months +0.19 (0.28), 24 months -0.03 (0.32); the two best less the two worst +0.16 of Sharpe (0.63) | next years 2019 to 2024, 573 daily ideas in 6 families | measured; as much as families good or bad for ever would give (+0.17) | 3.2 separate families, 6 years: a link under 0.6 can not be seen | equal weights stay; no weights by family | `link_first.csv`, `money_first.csv` |
| **In money the daily families did not split in 2025-26**: followers 0.76, buyers of falls 0.17; the bot's own 0.22 and 0.16 bps a day | 2025-26, 573 ideas and 73 of the bot's | measured: the split of B12 is in the part left once the trend is taken out (rest 1.12 and 1.68) | few ideas run into 2026 (158) | corrects the use of B11 and B12: no reason there to cut the daily followers | `split.json`, `bot_money.csv`, `bot_parts.csv` |

**Next question:** none for the weights: more years, not more digging, would tell. Selling rises and going against both ways were the two worst in 2023, 2025 and 2026 (62 and 24 ideas; the bot holds one of each): seen after the fact.

---
# Before any gain was opened

- **The list, strategy by strategy:** `families.csv` (573 daily ideas): family, the rule's situation and outcome. How read and the one mechanical rule: `assign.py`. Counts: follows a move 284, buys a fall 127, sells a rise 62, weekday 40, other 36, against both ways 24. Checked on past prices only: those that buy a fall hold against the coin's last day (-0.98 of 1 in the middle), those that follow with its last 20 days (+0.83).
- **Doubtful places:** 366 to 376 (short on a strong close after a 5-day fall) are read "sells a rise", they also follow the 5-day fall; 455, 456, 464, 478 to 482, 513, 514 (long in a fallen, agitated market, with no fall of the day asked) are read "buys a fall".
- **The test, its mark and what is expected:** head of `memory.py`. One main link: last 12 months with the next year, less the year's average, years 2019 to 2024. Expected: about +0.1, error 0.25, does not pass; about 3 separate families; the split of 2025-26 as wide by luck 1 time in 5.
- **Known already, so not blind:** B11 and B12 (the split of 2025-26, on the bot's own strategies), B13 (all daily ideas together, by year).
