# Direction 22: `elsewhere`, the bot's own daily strategies on markets that are not coins (started 2026-12-24, 07:10 Paris)

Question: **do the bot's daily strategies, unchanged, earn on gold, oil, gas, stock indices, currencies?** The engine runs from the private copy (direction 1's method); not one line of shared code is changed. Days: 2005 to 2024; nothing later is fetched.

## Rules, committed before any price is fetched
- **Markets, by funds listed in New York** (open, high, low, close, volume, free, Yahoo). **The 11:** gold GLD, silver SLV, copper CPER, WTI USO, Brent BNO, gas UNG, S&P 500 SPY, Nasdaq 100 QQQ, euro FXE, pound FXB, Swiss franc FXF. **15 more, chosen by name:** US small companies IWM,
  Japan EWJ, Germany EWG, United Kingdom EWU, Brazil EWZ, China FXI, Korea EWY, Australia EWA; platinum PPLT, palladium PALL, corn CORN, wheat WEAT, soy SOYB, petrol UGA, base metals DBB. A market enters when its history allows; one that cannot be fetched is said, not replaced.
  All are funds alive today: funds that closed are missing. For an index or a raw material this matters little (the market did not die), unlike for coins.
- **Prices:** adjusted for dividends and splits (open, high, low by the same factor as the close; volume in shares). What is earned: the close to close move, less the 3-month US rate (long pays it, short receives it), as on borrowed money.
- **Missing days: a clock of trading days.** The engine wants a bar every day. Bar n of New York's calendar (the days SPY traded) is given the n-th day of a made-up calendar without holes. No price is invented, no flat bar is added; "20 days" means 20 trading days, and Friday's
  close to Monday's close is one move, earned once. A day a fund did not trade while SPY did: the last price is kept with no volume, and counted.
- **Tests before any figure:** every trading day after a market's start appears once and only once; the engine's own day-by-day return, its cost added back, equals position of the day before x price move; the moves multiplied together give last price / first price.
- **Strategies** (`tables/strategies.json`): the 75 daily ones the replay held from 2018-09 to 2024-12. **Left out: 17.** 16 need the day of the week (their signal or position is about Saturday, Sunday, or the Friday that leads to them), 1 reads the number of trades. **Run: 58, which carry 78 % of the
  daily weight.** None of them reads another coin or funding. Code and settings untouched, sizes in the market's own swing included (cap 2, as set).
- **The book.** Weights: the mean of the replay's own weights over its 19 windows of 2018-09 to 2024-12, one fixed book for all years. They were chosen on coins: no year of these markets had a say. Equal shares over the markets of the day. One run per market from its first allowed day (the engine's
  rule: 90 days and the plan's warm-up) to the end of 2024, not cut in 4-month windows.
- **Cost:** 9 bps of the money traded. Beside: 5 % a year of extra funding on longs. Also beside: orders filled at the next open instead of the close.
- **Two variants, no more.** (1) As is. (2) **Same swing as coins:** each bar's moves (open, high, low, close against the last close, in logarithm) are multiplied by S / (the market's daily swing over the 250 trading days before, at least 60; factor at most 20), S = the middle of our 25 coins' daily
  swing in 2022 to 2024. The strategies read those bars; the money is counted on the true price, with the position times the factor, and the cost on that larger position.
- **The mark, from the brief, read on variant 1 and the 11 markets:** true elsewhere if Sharpe is at least 0.4 over 2005 to 2024 and above 0 in 3 of the 4 stretches 2005-09, 10-14, 15-19, 20-24. Variant 2 and the 26 markets are shown beside; they do not pass it in its place.
  With 20 years the error of a Sharpe is about 0.22.
- **For the bot:** beside it, a quarter of the risk (swings of the 90 days before, as in `other_markets.py`), 2022 to 2024, with the replay's weights of each window: +0.1 of Sharpe or more.
- **Shown:** Sharpe by stretch; share of the 58 above 0; by market; days in the market and size (how many hardly ever trade: under 1 % of days with a position); link with the bot; months when our coins fall.
- **Not to be fooled by stocks that rose:** beside it, holding every market always, equal shares, and what is left of the book once its link with that is taken out (with t).
- **Expected:** Sharpe between 0 and 0.4, close to the plain trend rule (0.46 to 2021, -0.05 since); strategies that buy falls earn on the indices; the mark not met.
- **Limits:** a fund is not the perpetual (hours, roll, fee of the fund); trades at the close itself.

Why this can't leak: strategies and weights were chosen on coins; a bar holds that day's prices only; the scale of variant 2 uses the days before; nothing after 2024-12-31 is fetched.
**On the record:** a first test request to Yahoo (2026-12-24, before these rules) printed the header of its answer, with the gold fund's price of today and its range over the last year. No result and no choice uses it. The fetch reads the header no more.

## Prices checked, and one rule added, before any figure (2026-12-24, 07:15 Paris)
- 26 funds of 26 fetched, no day missing against SPY's calendar.
- **False prices on days without a trade:** copper CPER shows 13.05 on 2014-12-04, volume 0, between days near 19.5 (-33 %, then +50 %), and again on 2015-02-02. General rule, every market: **a day with no volume has no price of its own; the last close is kept**, as for a missing day.
- Other moves of over 6 % half undone the next day (21 cases) fall in real shocks (autumn 2008, 2011-08, 2015-08, 2020-03, gas 2018-11) or thin days of SOYB, CPER, DBB; left as they are.

## Months when coins fall: definition added before any figure of the book is read (2026-12-24, 07:40 Paris; asked by the design session, Direction 25)
- **The average coin of a month:** the 25 most traded over the 30 days before the month (Binance spot against USDT, dead ones in, listed 90 days, no dollar, currency, gold, wrapped or leveraged token, the 4 final coins never read), equal shares, bought at the last close before the month, held
  to its last close. A coin that stops keeps its last price; a ticker used again after a stop of 3 days or more is another coin. One source and one rule, 2018 to 2024 (84 months). `coin_months.py`.
- **Falling:** the average ends below -5 %; **flat:** within 5 % either way; **rising:** above +5 %. Shown beside, as Direction 25 also words it: all months that end under their start.
- **Shown for the book** (as is, the 11 markets; and the 26): months, mean gain a month with its error (standard error over the months), how many above 0; the same for the bot (from 2018-09) and for holding every market always. The gain is in % at a book scaled to a 10 % yearly swing over
  2018 to 2024 (one number, for reading only), so that books of different sizes compare.
- It decides nothing about the mark. It replaces the simpler split first written in `judge.py` (mean of our own 25 coins).
- Counted before any figure: 84 months: 38 falling, 15 flat, 31 rising; 46 end under their start, 20 of them in 2022 to 2024 (as Direction 25 says). Few coins at the beginning: 2 to 8 until 2018-08, 12 to 21 until 2019-05, 25 after.

## First table, variant 1 (as is) (2026-12-24, 09:20 Paris): the mark is NOT met
58 strategies, 26 markets, 2005 to 2024, after 9 bps a dollar traded. Variant 2 (coins' swing) is still running.

| | the 11 (the mark) | the 15 more | all 26 |
|---|---|---|---|
| **Sharpe** (error about 0.2) | **-0.70** | -0.16 | -0.40 |
| 2005-09 / 2010-14 / 2015-19 / 2020-24 | -0.47 / -0.77 / -0.71 / -0.90 | 0.72 / -0.27 / -0.82 / -0.54 | 0.29 / -0.49 / -0.87 / -0.73 |
| before costs | 0.21 | 0.49 | 0.42 |
| gain a dollar traded before costs, bps (cost: 9) | 2.1 | 6.8 | 4.6 |
| orders filled at the next open | -0.87 | -0.39 | -0.62 |
| with 5 % a year more on longs | -0.98 | -0.36 | -0.65 |
| strategies above 0, of 58 | 12 | 19 | 13 |
| holding every market always | 0.13 | 0.28 | 0.25 |
| left once the link with holding is out (t) | -4.9 | -2.2 | -3.9 |
| beside the bot 2022-24, a quarter of the risk (bot alone 2.12) | -0.62 | -0.69 | -0.73 |

- **By market, the 11:** above 0 only copper 0.27, Nasdaq 0.26, S&P 0.18; below: gas -0.29, gold -0.38, franc -0.43, WTI -0.50, silver -0.57, Brent -0.59, pound -1.02, euro -1.11.
- **Why:** a dollar traded earns 2.1 bps before costs and costs 9. Whether the smaller moves of these markets explain it is what variant 2 asks. Even at no cost at all the 11 stay under the mark (0.21 against 0.4).
- **Against what was expected** (0 to 0.4): worse. The two US indices are above 0, as expected; holding them was not compared one by one. Of the nine others only copper is above 0.

**Months by what the average coin did, 2018 to 2024** (gain a month in %, at a 10 % yearly swing; error; months above 0):

| average coin | book, the 11 | book, all 26 | holding the 11 | the bot (from 2018-09) |
|---|---|---|---|---|
| falls | -1.20 (0.53), 12 of 38 | -1.12 (0.49), 9 of 38 | -0.51 (0.48), 21 of 38 | +0.70 (0.42), 21 of 33 |
| within 5 % | -1.15 (0.67), 4 of 15 | -1.25 (0.81), 5 of 15 | +0.07 (0.68), 9 of 15 | +1.67 (0.46), 12 of 14 |
| rises | +0.15 (0.47), 15 of 31 | +0.43 (0.37), 19 of 31 | +1.28 (0.47), 20 of 31 | +4.19 (0.60), 28 of 29 |
| under its start | -1.23 (0.48), 14 of 46 | -1.22 (0.47), 12 of 46 | -0.60 (0.43), 24 of 46 | +0.91 (0.37), 27 of 40 |
| falls, 2022 to 2024 | -1.34 (0.82), 4 of 17 | -1.58 (0.73), 2 of 17 | -0.29 (0.59), 10 of 17 | +0.26 (0.35), 11 of 17 |

It does not help in the months when coins fall: it loses there too.

**Checks.** Every trading day once and only once. The engine's day against position x move less its cost: the test first stopped the judge, at 2.2e-06 for a limit of 2e-06, before any figure of the book was seen. Cause: the engine counts its cost on the
value after the move (oil fund, 2020-03-09, -25 %). The exact formula is now used on all days; what is left is the rounding of the files (largest 5.4e-05, on accounts almost emptied), so the limit is 1e-4 a day and 0.01 % of the costs in all.
The results do not use the engine's return, only its positions. `check_judge.py`, separate code from the engine's own returns: -0.70 and 0.21 before costs for the 11, -0.40 and 0.42 for the 26: the same.
**Not covered:** the 17 strategies left out, the bot's other bars than daily, settings made for these markets, the perpetuals themselves.

## Variant 2: a rule added before any of its figures is read (2026-12-24, 11:15 Paris)
The judge's test stopped it: on 2015-01-15 (Swiss franc set free, fund +17 %, times the largest factor, 20) 7 strategies short of FXF lost more than their whole account; the engine goes on with a negative account and its days mean nothing from there.
**Rule, every market, both variants: an account that loses everything counts that day's loss in full, then holds nothing to the end.** No account of variant 1 is in this case.

## Second table, variant 2 (prices stretched to the coins' daily swing) (2026-12-24, 11:25 Paris): worse
| | as is, the 11 | coins' swing, the 11 | as is, all 26 | coins' swing, all 26 |
|---|---|---|---|---|
| **Sharpe** (error about 0.2) | -0.70 | **-1.39** | -0.40 | -0.93 |
| stretches above 0, of 4 | 0 | 0 | 1 | 0 |
| before costs | 0.21 | 0.20 | 0.42 | 0.41 |
| gain a dollar traded before costs, bps (cost: 9) | 2.1 | 1.1 | 4.6 | 2.7 |
| strategies above 0, of 58 | 12 | 9 | 13 | 7 |
| beside the bot 2022-24, a quarter of the risk | -0.62 | -0.85 | -0.73 | -0.86 |
| months when the average coin falls, 2018-24, % (error) | -1.20 (0.53) | -2.31 (0.56) | -1.12 (0.49) | -1.94 (0.51) |

- Showing the strategies bars as wide as a coin's does not wake them up: the same small gain before costs, on more money traded, so more cost.
- So the smaller moves of these markets are not what stops the strategies from finding something there; they find little, at either size.
- The 7 accounts lost on the Swiss franc in 2015 are counted in full.
- Two variants were announced, two were run. `tables/judge.json` holds both.

## Reading
The daily strategies chosen on coins do not carry over to these markets: 0.2 to 0.4 before costs, under 0 after. This says nothing against them on coins, and nothing about strategies made for gold, oil or indices. **2025 and 2026 stay unread: there is no candidate.**
The 116 files of days (98 MB) are not in git; `run.py fetch`, `data`, `run` make them again in about 4 hours, the calendar of the prices being fixed to the end of 2024. `check_judge.py` covers variant 1 only; variant 2 rests on the judge's own tests.
