# Study: how much can the bot really earn by the end of 2027? (started 2026-12-23)

Branch `study-1m-20261223`. Scripts and outputs: `runs/study_1m/`. No live file, no order, nothing merged. Days after 2026-08-31 choose and tune nothing.

## State
| Lead | State |
|---|---|
| The arithmetic | done, below |
| 1. Capacity | records being made again (git-ignored); order books sampled |
| 2. One coin against another | rules written, measure next |
| 3 to 5 | not started |

## The arithmetic
Goal: 1,000,000 USD won between now and 2027-12-31.
| Start | Money multiplied by |
|---|---|
| 538 USD | 1,860 |
| 10,000 USD | 101 |

**What we measure.** Test 3's +63.6 % a year (v28, 20 % worst fall) is read on years its strategies were found on. The replay without hindsight (`combine/portfolios/v28/honest.daily.csv.gz`: each 4 months traded by a portfolio built on the results before them; research coins), at one size giving a 20 % worst fall:
| Days | A year | Sharpe (± its error) |
|---|---|---|
| 2018-09 to 2026-08 | +67.6 % | 2.12 ± 0.35 |
| 2018-09 to 2021 | +127 % | 2.88 ± 0.55 |
| 2022 to 2026-08 | +35 % | 1.44 ± 0.46 |
| 2025 to 2026-08 | +9 % | 0.51 ± 0.78 |

It is not free of hindsight: its rules and its pool of ideas were written by people and models who had seen these years. It charges the engine's costs (about 16 bps; paid: 9.5) and no funding.

**What the goal asks.** The fastest a bet can grow is fixed by its Sharpe S: at best e^(S²/2) a year, with a yearly swing of S x 100 %.
| | Sharpe needed, at the size that grows fastest | What that size does |
|---|---|---|
| x 1,860 | 3.9, every day of the year | a swing of 390 % a year: falls of 90 % and more are normal |
| x 101 | 3.0 | a swing of 300 % a year: the same |

On the replay's own days from 2022, the size that grows fastest gave x 2.9 a year, with an 80 % worst fall; over all days x 11, with a 93 % fall. **No size reaches x 101.**
**Capital that would win 1,000,000 USD in a year,** if the market could take it (lead 1): 1.6 M at +64 %, 2.9 M at +35 %, 11 M at +9 %.

## Child sessions
None.

## Variants tried (every one is counted)
| Lead | Variants | Looked at from 2022 |
|---|---|---|
