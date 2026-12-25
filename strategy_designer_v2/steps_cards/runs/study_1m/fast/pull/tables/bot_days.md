# `bot_days.csv.gz`: three books, a line a day, 2018 to 2026-08-31 (`../days_out.py`)
**Books.** `replay`: today's rules run without hindsight on whole records, chosen and weighted again at each of the 24 dates (finding 82), from 2018-09-02. `v28`, `v8`: their filed strategies and weights kept fixed all along, from 2018-01-02; both were chosen knowing these years, the replay was not.
**All three alike:** the 25 coins of the common records, spot prices, records without holes. The five live coins without a common record (LINK, SHIB, SOL, UNI, XLM) are not in it.
**Size 1:** the filed weights as they are, no coin, correlation or drawdown factor. Not the live size. A 20 % worst fall for the replay is size 6.487 (43.6 % a year). The books are not at the same size: bring them to equal swing before comparing.
**The first day of each four-month window has no line** (nothing is held before it): 1 January, May and September; put it back as 0 if you need every day.

| Column | What it is, as a share of the account |
|---|---|
| `gain_engine_cost` | the day's gain after the engine's own cost (finding 82's figure) |
| `gain_our_cost` | after our cost, coin by coin and year by year (`spread/by_coin.csv`; before 2022, the coin's of 2022 or the dearest coin's) |
| `gain_before_cost` | before any cost |
| `held_long`, `held_short` | held at the close before, strategies added up in each coin first (what one account would hold), averaged over the day's coins; both are positive numbers |
| `held_by_all_strategies` | the same without letting strategies cancel each other |
| `traded` | traded that day, **every strategy's trade counted**: the base of both costs. One order a coin would trade less |
| `coins` | coins of the day (the divisor) |

**Funding is in none of the gains.** To hold the opposite book: minus `gain_before_cost`, less the cost of `traded` again; do not turn round a gain that is already after cost.
Checks: the replay is finding 82's series to 2e-9; v28 on all windows from 2016 gives test 2's Sharpe, 2.378.
