# Direction 12, fade: why the bot itself earns less each year (2026-12-24)
A measure on finished records: nothing is chosen, no strategy, no change to the bot. Late years shown because they are known. The bot = the 15 live strategies (v8) at the live weights, size 1, spot, 25 coins, 9.5 bps a side and funding. Definitions were committed before each result.
Known before and not redone: `../../../WHY_V8_STOPPED_EARNING_RUN.md`.

## The answer
**The bot fell from 24.9 points a year (2018-21) to 1.6 (2025 to 2026-08). It trades as much and pays the same costs; each dollar traded earns 15 bps instead of 117.**
| Cause | Points a year, of -23.3 | How sure | What it asks of the next strategies |
|---|---|---|---|
| **The market**: coins rose less, and the bot earns only when they rise (with the usual shortfall of weak years, about 17: see the correction below) | **-11.2** (48 %) | fairly: a line fitted to 2021 only said 18.3 points for 2022-24 and 19.1 came | ideas that earn in months that do not rise; judge an idea by kind of month, not by its total |
| **The later coins stopped paying** (listed after 2018-05), beyond what their market says | **-4.7** (20 %) | good that it is below 0 (-15.7 to -5.3 on their own money, 90 draws of 100); not why | an idea must earn on the later coins too, in the last years, shown apart |
| **The old coins pay less too**, beyond their market | **-4.2** (18 %) | not sure: 0 is inside the error (-9.3 to 2.8) | - |
| **More money sits on the later coins**: 71 % of it from 2025 | **-2.8** (12 %) | arithmetic, given the lines above | equal money a coin is a choice: it follows the listings |
| Costs, funding, number of trades | about 0: +0.8 of cost, -2.2 of funding, more dollars traded | sure | no lever here |
| Not placed | -0.4 | | |

**The choice of strategies is not a cause of the fall INSIDE 2018-2025**: they were chosen on all those years together, 2025 included, and 2025 is already the worst. It makes every record too good, which is another matter: below.

## Corrected the same night: "something more came in 2025" was too strong (`weak.py`)
The market line above falls short in EVERY weak year, not only since 2025: in a weak year even the rising months pay little.
| | 2018 | 2022 | 2025 | 2026 | Good years (2019-21, 2023-24) |
|---|---|---|---|---|---|
| Bot, points in a rising month | 0.74 | 0.64 | 0.71 | 0.32 | 3.1 to 5.5 |
| Bot beyond the market line, points a year | -4.0 | -8.2 | -9.5 | -8.0 | -1.0 to 14.0 |
| Old coins; later coins, % | -85; (12: 1 or 2 coins) | -60; -81 | 76; -62 | -8; -18 | |

So of the 9 points "beyond the market" about 6 are what weak years always cost, and about 3 (+/- 6) are new: **three quarters of the fall is the kind of year, and what is left is inside the error.** Only two earlier weak years to compare with.

**Same kind of weak year, or another?** Mostly the same. Of 16 yardsticks, 2 are unlike every year since 2018 (1 or 2 by luck is expected):
| | 2018 | 2022 | 2024 | 2025 | 2026 |
|---|---|---|---|---|---|
| A day follows the day before, bps a day | -15 | -20 | 5 | 12 | 11 |
| An hour comes back on the hour before, bps a day (Kraken spot) | 85 | 50 | 42 | 14 | 27 |

Both moved slowly over the years and had already moved in 2024, when the bot did well: no proof that they wear it out, but the only things that do not come back so far. What is strange in 2025: the old coins rose 76 % while the later ones lost 62 %; the bot holds 71 % of its money on the later ones.

**Luck** (608 days drawn 20,000 times in blocks of 30 and 90 days from 2018-24; the Sharpe that came: 0.21):
| If the true Sharpe had stayed at | A result this low, of 100 |
|---|---|
| 2.0 | 0.9 to 1.2 |
| 1.45 (what the market line leaves for these months) | 6.6 to 7.5 |

The lowest Sharpe of any 608 days in 2018-24 is 0.72. Luck alone on a bot unchanged at 2.0: very unlikely. A true Sharpe of 2.0 was itself too high: it is the average of years the strategies were chosen on.

**Rising signals: met, and failed** (not rarer): the three rising-market strategies held 27 coin-days of 100 from 2025 against 34 (2018-21) and 32 (2022-24), with as many entries (17, 19, 18 a year for a coin); a day held gave -9 bps against 58 and 33. After the 25 coins crossed over their 20-day average, the next 10 days gave -3.9 and -2.4 % in 2025 and 2026, as in 2022 (-3.4).

**The later coins: size does not explain it.** From 2025 their more traded half earns 8.8 bps a dollar, the less traded half 0.6 (old coins 37 and 38). It is the group, not the small ones.

**"It comes back" or "worn out"? Cannot be told today** (`tell.py`): months that start in a six-month rise pay no more than the others (1.81 against 1.94 points, 2018-24), so there is no early sign to wait for. By results alone it takes about 22 months to tell an unchanged bot from one that earns nothing (under 10 errors in 100 each way).

## By year (`by_strategy.py`, `tables/by_strategy.md`: each strategy, each year)
| | 2016 | 17 | 18 | 19 | 20 | 21 | 22 | 23 | 24 | 25 | 26 (8 months) |
|---|---|---|---|---|---|---|---|---|---|---|---|
| Net, points a year | 22 | 48 | 9 | 16 | 40 | 36 | 4 | 25 | 29 | 1 | 3 |
| Sharpe | 2.1 | 3.4 | 1.2 | 1.4 | 2.8 | 3.3 | 0.4 | 2.6 | 2.7 | 0.1 | 0.4 |
| The 25 coins, % (equal parts) | 271 | 7168 | -85 | 14 | 220 | 424 | -75 | 134 | 96 | -41 | -15 |

Not a steady slope: the weak years are those where the coins fell.
| | 2018-21 | 2022-24 | 2025-26 |
|---|---|---|---|
| Before costs a dollar, bps | 117 | 71 | 15 |
| Dollars traded a year, x the money; costs, points | 26; 2.4 | 33; 3.1 | 34; 3.2 |
| Trades won, of 100; average move of a trade | 56; 8.3 % | 49; 7.1 % | 45; 5.8 % |
| Net points in a month the coins rose; fell | 3.5; 0.5 | 3.5; -0.1 | **0.5**; -0.4 |
| Longs, shorts: points a year | 21.3; 4.2 | 17.5; 2.6 | 0.9; 1.0 |
| Strategies above 0 | 15 | 15 | 9 |

All 15 bring less than in 2018-21. Three keep a Sharpe near 1 from 2025: 092-01 (1.10), 030-03 (1.10), 077-01 (0.89): 3 of 15 is what luck alone could leave (error 0.8): not a reason to prefer them.
**v28's 36 strategies show the same:** Sharpe 2.90, 2.62, 0.69; before costs a dollar 61, 38, 16 bps; above 0: 36, 35, 23.

## Did simple yardsticks fade alike? Yes (`causes.py market`; Sharpe, 25 coins)
| | 2016-17 | 2018-21 | 2022-24 | 2025-26 |
|---|---|---|---|---|
| The bot | 2.95 | 2.25 | 1.99 | 0.22 |
| Always long | 3.75 | 0.68 | 0.30 | -0.36 |
| Plain trend, 5; 20; 60 days | 1.66; 2.77; 2.45 | 0.62; 0.75; 0.49 | -0.01; 0.43; 0.25 | -0.69; 0.13; 0.39 |
| An hour against the hour before, before costs (Kraken spot) | 7.88 | 4.55 | 3.62 | 1.32 |

A coin's daily swing fell from 6.2 % on average (2018-21) to 4.4. Over 2022-24 together the bot did what the market line said (rest +0.8 +/- 4.4), but -8.2 in 2022; from 2025 10.6 points worse (+/- 5.9).

## Coins (`causes.py where`, `share.py`), each group on its own money
| | 2018-21 | 2022-24 | 2025-26 |
|---|---|---|---|
| 7 old coins (BTC, ETH, LTC, XRP, BCH, XMR, ZEC): points, Sharpe | 24.3, 2.03 | 15.4, 1.47 | **10.6, 1.37** |
| 18 later ones | 19.5, 1.96 | 20.7, 1.99 | **-2.1, -0.27** |

From 2025 the later coins fell 41 points a year and the old ones rose 46: part of the gap is their market. Beyond it, old minus later is 6.7 points (0.9 to 12.7). Best from 2025: ZEC, XMR, ETH; worst: FIL, ATOM, ALGO. **Trading only the old coins now would be a choice made after the fact.**
Weekday and hour: the fall is everywhere; no hour or day carries it (Tuesday alone kept its gain, 2.3 % a trade: one of 7, not a finding).

## What choice does (`causes.py choice`)
| | |
|---|---|
| Coins the 15 were chosen on against coins they never saw, 2018-25, bps a dollar | 76 against 73 (difference -22 to 29): **no flattery by the coins** |
| Dates never seen: Sharpe 2016-17; 2026 | 2.95; 0.35 (chosen years 1.95) |
| All 748 ideas ever tried with daily bars: those with t of 2 or more on the years before (6 tries, 2020 to 2025) | Sharpe **1.21 on the years that chose them, 0.50 on the first year unseen** |
| All ideas, failures included, same years | 0.75, then 0.59 |
| So the loss due to the choice | **0.55 of Sharpe, 45 % of what the record showed** |

**Choosing on a good past did not beat not choosing: 0.50 against 0.59 for the middle idea of all.** By year, chosen against all: 1.08/1.47, 0.90/1.05, -0.57/-0.33, 0.28/0.29, 1.00/0.83, 0.28/0.24. Which year it is matters far more than which idea. Limits: many ideas are cousins, and all were written by people and models who knew these years, so "all ideas" is itself a flattered pool.

## What it implies for the next strategies (to decide, nothing is changed)
1. **Expect about half of a record's Sharpe in the first year unseen**, before any change of market.
2. **Ask for the kind of month, not one more t:** the 15 are one bet, "coins rise". An idea that earns in falling or flat months is worth more to the bot than a better one of the same kind.
3. **Show old and later coins apart, and the last two years apart,** in every record.
4. No cost, speed or trade-count work brings the 117 bps back.

## Limits
Spot prices (v8 has no record on the traded ones). 2025-26 is 20 months: its Sharpe is known to +/- 0.8. The market line explains 60 % of the months' differences. The order of the causes matters little here because they were made to add up on separate coins, but "the rest" only says "not the market": ageing, crowding, or luck are not told apart. Hourly records miss 9 coins on some years (finding 14).

## Not looked at
The same split on v28 and on the traded prices from 2022; why the later coins no longer follow (listings, holders, unlocks); the bot's rest in weak years before 2018 (none exists in the records).
