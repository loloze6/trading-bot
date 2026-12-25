# Bitcoin held, the others sold (asked by the study session, 2026-12-24, 11:42 Paris)
From fact F1: the middle coin falls behind BTC every year. **The trap to show: one sells the AVERAGE coin, not the middle one, and a few coins that double eat the gain.**

## Written before any result of a book
**Known already, so 2022 to 2026 on the 60 most traded coins is the place it was FOUND, no proof:** the average coin less BTC, by month, no cost: -4.6, -2.0, -2.7, -7.5, -3.4 % a month in 2022 to 2026.
**The book.** Account 1. Held: BTC, 1. Sold: the other coins of the list, equal parts, 1 in all. At each renewal (first day of the month, or quarter) both sides go back to these sizes; between, quantities do not move. A coin that stops is closed at its last price. Prices: Binance's perpetuals, daily closes; the list and the sizes are decided and filled at the last close before the renewal; one day late shown beside.
**List:** the 60 most traded dollar perpetuals over the 90 days before, listed 90 days, dead ones in (as `time_coins.py`), the 4 final coins never.
**Cost, each side of each trade, bps:** BTC 5.2, ETH 5.5; the 12 most traded 9.5; places 13 to 60, 15; beyond, 25; all of it x 1.6 in 2022 and before, x 1.4 in 2023 (as `spread/` measured). **Funding:** Binance's own, each day, on both sides: a short receives a positive rate and pays a negative one.
**8 versions, no other:**
| | Held | Sold | Renewed |
|---|---|---|---|
| **1 (the plain one, read first)** | BTC, equal money | the 59 others | month |
| 2 | same | same | quarter |
| 3 | BTC, equal risk: its size = swing of the sold side over swing of BTC, 90 days before, at most 2 | the 59 | month |
| 4 | BTC, equal money | the third that swung most over the 90 days before | month |
| 5 | as 1 | each short closed at the close of the day its coin stands 50 % or more above its price at renewal, back at the next renewal | month |
| 6 | as 1 | each short that has grown past 1.5 times its starting size is cut back to its starting size | month |
| 7 | ETH, equal money | the others without ETH and BTC | month |
| 8 | as 4 | closed as in 5 | month |

**The judges, not used to find it:** (J1) coins in places 101 to 160 of the same ranking at each date (at least 15 of them): looked at only inside the yearly check of 100 (places to 100). Never "coins that were never in the 60": that would use the future. (J2) 2018 to 2021, spot closes, the 60 most traded on spot, at least 8; funding unknown then: BTC pays 0.0237 % a day, shorts receive nothing; many could not be sold short: a paper figure. (K) beside: only coins of the 60 whose Kraken contract was open that day (contracts Kraken removed since are missing).
**It stands only if** version 1 has t of 2.9 or more on 2022 to 2026-08 (8 versions), is above 0 in 4 years of 5, still earns one day late and at double cost, AND earns after costs on J1 and on J2. If only another version does, that is said, with "one of 8".
**Shown for each:** each year apart, Sharpe with error (30-day blocks), worst fall, months by what the average sold coin did (falls over 5 %, flat, rises over 5 %), link with the bot and a quarter of the risk beside it, what coins that doubled inside a period cost, funding and cost apart, gain a dollar traded and dollars traded a day (rule 21), the worst single coin.
**Expected (guesses):** version 1 Sharpe 0.7 to 1.2, weak in 2023, link with the bot near 0 or below; the coins that double cost about a third of the gain; closing them helps little because it also buys back at the top; the restless third earns more and swings more; J1 good but dearer; J2 weaker, 2021 bad.
**Why this can't leak:** list, swing and size use days before the renewal; stops act at a close on that close's price; funding is that day's own; nothing after 2026-08-31 is read.

# Results (11:55 Paris): IT DOES NOT STAND
**Version 1 has t 2.05 (2.9 asked) on the years where the idea was found, and fails both judges: on smaller coins the account is lost in April 2026, on 2018 to 2021 it loses 97 % at worst. None of the 8 versions passes.**
A rule was added when the first run showed accounts under zero, the same as in `elsewhere`: an account that lost everything stops there; what came before is told. No version, list or size was changed.

## The 8 versions, 2022-01 to 2026-08, the 60 most traded, after costs and funding (the place it was found)
| | Sharpe (error) | t | 2022, 23, 24, 25, 26, % | Worst fall % | One day late; double cost | Months the average falls; flat; rises, % | Link with the bot | Bot 1.59 with a quarter of it |
|---|---|---|---|---|---|---|---|---|
| **1 BTC / the 59, month** | **0.95 (0.42)** | **2.05** | 41, 6, 39, 90, 28 | 42 | 0.86; 0.92 | 9.4; 6.9; -9.2 | -0.41 | 1.94 |
| 2 renewed by quarter | 0.92 (0.40) | 2.00 | 38, 15, 68, 72, 18 | 46 | 0.89; 0.91 | - | -0.39 | 1.87 |
| 3 equal risk | 1.08 (0.45) | 2.34 | -9, 78, 130, 69, 9 | 49 | 1.04; 1.05 | 4.7; 8.6; 1.0 | -0.12 | 1.86 |
| 4 most restless third | 0.99 (0.40) | 2.14 | 97, -3, 74, 34, 75 | 56 | 0.91; 0.96 | 12.7; 3.8; -9.3 | -0.24 | 1.86 |
| 5 closed after +50 % | 1.07 (0.40) | 2.32 | 38, 33, 76, 70, 5 | 34 | 1.06; 1.04 | 8.4; 4.8; -5.8 | -0.34 | 1.96 |
| 6 cut back at 1.5 times | 0.97 (0.41) | 2.10 | 40, 15, 52, 78, 13 | 37 | 0.92; 0.94 | 8.9; 5.9; -8.1 | -0.39 | 1.94 |
| 7 ETH held | 0.79 (0.49) | 1.72 | 71, -28, 2, 109, 23 | 47 | 0.71; 0.76 | 4.9; 8.9; -5.6 | -0.22 | 1.78 |
| 8 = 4 and 5 | 1.02 (0.40) | 2.21 | 75, 39, 75, 42, 10 | 47 | 0.94; 0.97 | 10.0; 4.6; -7.3 | -0.24 | 1.89 |

## The judges
| Sharpe | J1: places 101 to 160, 2022 to 2026 | J2: 2018-09 to 2021, spot (paper) | 2021 alone, % |
|---|---|---|---|
| 1 | **account lost 2026-04-14** (0.67 to a month before) | **-0.71** | -96 |
| 2 | lost 2026-04-14 | lost 2021-02-05 | lost |
| 3 | lost 2026-04-14 | -0.33 | -93 |
| 4 | lost 2026-04-12 | -0.82 | -100 |
| 5 | 0.48 (t 1.0), worst fall 69 % | -0.17 | -75 |
| 6 | 0.47 (t 1.0), worst fall 64 % | -0.58 | -90 |
| 7 | lost 2026-04-14 | -0.14 | -80 |
| 8 | 0.24 (t 0.4), worst fall 67 % | 0.01 | -79 |

K, only contracts open on Kraken at the time (40 coins in the middle): version 1 0.60 (t 1.25), years 12, -9, 0, 90, 11 %; version 4 0.52. **Almost all of it is 2025.**

## The trap, in figures (version 1)
- Coins that at least doubled inside a month: 106 cases of 3,304. They cost **41 points a year; the 3,198 others bring 68**: they eat six tenths. Renewed by quarter: 140 of 1,121 cost 50 of 67.
- **One coin is enough.** RAVE went from 0.26 to 10.9 dollars in two weeks of April 2026, billions traded: sold as one part in 60, it took 41 points of the account; as one in 20, 123 points. A short's loss has no limit; its gain stops at 100 %.
- **Can it be limited? In part.** Closing after +50 % takes the doublers' cost from 41 to 28 points, but the others then bring 56 instead of 68: nothing gained on the year, a smaller worst fall (34 % for 42), and no account lost on J1. A jump inside a day goes through it: UNFI, one day, 18 points.
- **2021:** the middle coin made 183 % and BTC 60 %; 76 coins of 100 beat it. That is the year which ends the book.

## The middle coin, longer back (`before.py`, spot, most traded of each 1 January)
| | 2019 (16 coins) | 2020 | **2021** | 2022 | 2023 | 2024 | 2025 | 2026 |
|---|---|---|---|---|---|---|---|---|
| BTC % | 94 | 302 | 60 | -64 | 156 | 121 | -6 | -10 |
| Middle coin % | -15 | 61 | **183** | -84 | 47 | -20 | -74 | -25 |
| Average coin % | -8 | 252 | **754** | -78 | 123 | 38 | -65 | -21 |

So the fact holds 7 years of 8, with one exception large enough to undo the seven.

## What it is
- It earns when coins fall (27 of 30 such months above 0) and loses when they rise (3 of 15 above 0). With BTC's own days taken out, about 50 % a year is left (t 2.3): it is not a bet against BTC, it is a bet that **no season of the small coins comes**.
- Beside the bot it looks useful (link -0.41, 1.59 to 1.94), because the bot earns in those seasons. But that is read where it was found, and in 2018 to 2021 it took from the bot (2.65 to 2.52).
- **Rule 21, version 1:** 523 bps net a dollar traded x 2.5 % of the account traded a day = 0.13 % a day, for a 42 % worst fall.
- Funding: 8 points a year PAID, not received: BTC's longs pay more than the sold coins give, and coins being squeezed charge their shorts. Costs: 1 point. Cost is not the problem.

## Against what I expected
Right: Sharpe 0.7 to 1.2, 2021 bad, closing helps little. Wrong: the doublers cost six tenths, not a third; J1 is not good but fatal.
**Checked:** tests on made-up prices (a doubling, a stop, a cut back, funding on each side, a dead coin); the plain book remade month by month by other code: the same to 0.1 point a year; RAVE's price and money read day by day.
**Not covered:** J1 has no depth check: such coins may not be sold short at size; limits on open positions; margin calls inside a day (daily closes only, so the true worst fall is deeper); 2018 to 2021 funding unknown.

## Facts for the register
| Fact | Size and error | Years, coins | Why | Where it stops | What it can serve | File |
|---|---|---|---|---|---|---|
| **F1 completed: the middle coin loses to BTC 7 years of 8, not in 2021** | 2019 -15/94, 2020 61/302, **2021 183/60**, 2022 to 2026 all behind | most traded of each January, dead in | the exception is the season of small coins | one such year loses the account of who sells them | not a book by itself | `later/held/` |
| BTC held and the others sold does not stand | Sharpe 0.95 (0.42), t 2.05 where found; account lost on smaller coins; -0.71 in 2018-21 | 8 versions, none passes | measured: 106 coin-months of 3,304 eat six tenths of the gain | - | what remains is a hedge for the bot's bad months, never proven outside 2022-26 | `later/held/` |
| One small coin can take 41 points of an account that sold it as one part in 60 | RAVE x 42 in two weeks, 2026-04 | places 101 to 160 | measured: a short's loss has no limit | closing after +50 % on the day's close: 4.7 points instead | never sell a small coin without a stop inside the day | `later/held/` |

## Are the lists clean of stocks, oil and metals? (2026-12-24, 16:50 Paris; asked by the study session)
`NOT` in `held.py` names 20; `failed_rise/look.py` names 178. By the longer list, SNDK, MU (stocks) and QQQ (a fund) were among the 60 sold in August 2026, the only month. Without them: Sharpe 0.95 and t 2.05, unchanged; 2026 27.9 % instead of 28.4.
Places 101 to 160: COIN, HOOD, META, AAPL, SPY, NATGAS, June to August 2026, after the account was lost (2026-04-14): nothing changes. "CAT" of the longer list is the machine maker; 1000CAT is a coin and stays in.

**2026-12-25: run again with the shared prices mended (`../RUN.md`, last part): version 1 Sharpe 0.92 (0.42), t 1.99; 35, 4, 39, 94, 26 %; on places 101 to 160 versions 5 and 6 0.33. Same verdict; the tables hold the new figures, the text above the first ones.**
