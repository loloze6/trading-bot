# Direction 16, filter: state

**2026-12-24, about 02:00 Paris. Six variants run, none passes. No result from 2025 on was loaded.** Rules, variants and the mark: `filter.py`'s header, committed before the first result.

## The question and the rows
Can a model say which of the bot's OWN bets pay, and give them more or less money? 68,937 bets, a bet = one strategy on one coin from nothing to nothing (`bets.py`; summed, they give the bot's published daily gain back, largest gap 0.0000000005). 45,753 of them in 2022 to 2024.
A bet's size is set once, when it opens: 0 to 2 times its own, by its rank among the last year's, 1 on average.

## Result, 2022 to 2024 (the bot: Sharpe 2.32, one bar late 1.53)
| Variant | More Sharpe (+0.2 asked) | 2022 / 2023 / 2024 (none worse) | One bar late (+0.1 asked) | Average gain / daily swing against the bot |
|---|---|---|---|---|
| table of 3 things known | +0.02 | -0.15 / -0.08 / +0.25 | -0.12 | +43 % / +42 % |
| linear, 24 things | -0.01 | +0.10 / +0.02 / -0.15 | 0.00 | +49 % / +50 % |
| trees, 24 things | -0.08 | -0.55 / +0.11 / +0.14 | -0.23 | +30 % / +35 % |
| trees, worst third dropped | -0.01 | -0.44 / +0.24 / +0.15 | -0.09 | +24 % / +25 % |
| table taught from 2022 only | +0.19 | -0.14 / -0.13 / +0.31 | +0.23 | +10 % / +1 % |
| trees taught from 2022 only | 0.00 | -0.56 / -0.15 / +0.28 | -0.08 | +11 % / +11 % |

`table 22` misses two conditions: +0.2, and no year worse. The shuffled gains (10 draws) gave the table -0.48 to +0.13, the trees -0.43 to +0.08.
Its models start in mid-2022 (they need bets already over): before that every bet keeps its size.

## Would a useful filter have passed? (`power.py`)
Made-up sayings with a known skill, spread evenly over the bets: a link of 0.05 with the gain brings about +0.44 and passes the whole mark 93 times in 100; no skill passes 3 in 100. The mark is not too hard.

## Why ours bring nothing though their link is 0.02 to 0.07 (`where.py`)
- The two reasons I had written beforehand are both wrong: the link is not on bets that move little money, nor only between strategies.
- The link nearly vanishes among the bets of one day (0.005 to 0.026). The models know which days the bets move more, not which bet is better than its neighbour.
- So the average gain and the daily swing rise together, by the same share: at equal worst fall nothing is won. Same finding as directions 1 and 8, who found that the bot earns most in agitation and that conditions on it bring nothing.

## Limits
- One bar late: daily strategies only; the hourly and 4-hour ones (38 % of the money) stay on time on both sides, their records being by day.
- Hourly and 4-hour bets are sized at the midnight before; those that go both ways without knowing their way.
- Our 25 coins only (rule 17's list has no bets of the bot). The replay's strategies were confirmed on all years.

**Closed by the study session (2026-12-24, 01:55 Paris).**

## Variants: 6 of 8
The other two are not used: written now, they would be written after the results.

## Not looked at
- Choosing AMONG the bets open on the same day, at a fixed total size and swing a day: the one place where a gain could not come from days alone. The link there is small (0.02 at best).
- Things known by the hour for the hourly strategies.
