# Delay: how fast each gain goes (direction 13; started 2026-12-24, 01:38 Paris)
**State (2026-12-24, 02:00 Paris): the three parts are measured.** The bot loses almost nothing by its delay. Of the 68 shared ideas that show a gain to 2021, 51 can be held by an hourly bot. Waiting never pays enough to use.
Rules in each script's header, committed before its result. A measure: 0 variant. Days to 2024-12-31 for the bot (known already); to 2021 for the ideas. Prices: `fetch.py`, one-minute.

## The bot itself (`bot.py`, `bot.json`): its delay costs it almost nothing
92 strategies the replay held, their recorded positions, Binance's one-minute prices; bps a dollar traded, before costs. Lost = what an order sent d minutes after the bar's close gives up (t over days).
| | Orders | Gain at once | 1 min | 2 | 5 | 15 | 30 | 60 | 240 |
|---|---|---|---|---|---|---|---|---|---|
| What the bot sends, to 2021 | 196,054 | 66.8 | 1.7 (3.5) | 1.3 (1.8) | -0.3 | -0.1 | 0.9 | 0.8 (0.4) | 5.5 (1.5) |
| the same, 2022 to 2024 | 289,526 | 41.7 | 0.4 (1.9) | 0.7 (2.0) | 0.3 | 0.2 | 1.7 (1.5) | 2.2 (1.4) | 2.0 (0.7) |
| Daily, to 2021 | 12,476 | 121.1 | 2.8 (2.4) | 1.5 | -2.9 | -0.1 | 0.5 | 0.8 | 12.0 (1.5) |
| Daily, 2022 to 2024 | 22,455 | 66.9 | 0.3 (0.6) | 0.6 | 0.1 | 0.9 | 3.2 (1.6) | 1.9 | -0.6 |
| **4 hours, to 2021** | 28,456 | 62.5 | **4.8 (6.7)** | 5.2 (4.5) | 4.2 (2.6) | 3.3 | 5.4 (2.0) | 5.9 (1.9) | 4.3 |
| **4 hours, 2022 to 2024** | 37,617 | 29.3 | **1.9 (5.8)** | 2.7 (5.3) | 1.6 (2.3) | 1.1 | 0.5 | -1.0 | -5.3 (-1.1) |
| Hourly, to 2021 | 183,975 | 27.2 | 0.2 (0.4) | 0.2 | 0.5 | -0.8 | 0.1 | -0.4 | 1.1 (0.3) |
| Hourly, 2022 to 2024 | 267,000 | 18.3 | 0.2 (1.1) | 0.2 | 0.1 | -0.7 | 0.4 | 3.0 (2.2) | 5.7 (1.9) |

- By the rule written before (over 1 bps at 1 minute, t 2, in both periods) the bot as a whole does not lose by its delay. The strategies on 4 hours do: orders that open or add lose 8.6 bps (t 7.3) to 2021 and 4.2 (t 8.3)
  in 2022 to 2024 in the first minute; those that close nothing (0.9, -0.4). Every year from 2019: 4.0, 4.6, 6.2, 1.2, 1.8, 2.2.
- Even the hourly strategies keep their gain: 15 of 18 bps are left an hour late in 2022 to 2024, all of it to 2021.
- **Waiting never pays:** no delay gains with |t| 3 in any line. Orders that close gain 3 to 6 bps after an hour in four lines of eight (best t -2.3): not enough.
- Wrong in what I expected: I expected 6 bps lost in an hour by the daily ones and most of the hourly gain gone in 4 hours. Neither.
- **On Kraken's mark price, 2022-03 to 2024, the same:** the bot 41.5 at once, lost 0.4 (1.9) at 1 minute, 0.4 at 5, 2.6 (1.6) at 60; 4 hours 2.0 (6.0) at 1 minute, its openings 4.2 (8.4); hourly 0.0 at 1 minute, 3.4 (2.5) at 60.

## The first minute, second by second (`seconds.py`, `seconds.json`)
Every trade of Binance around the orders that open or add (700 of the 4-hour strategies, 400 of the daily ones, in each period, drawn by size). Move of the middle price (between the last buy and the last sell) since the close, bps (t):
| | 2 s | 5 s | 10 s | 20 s | 30 s | 60 s | From 2 to 20 s |
|---|---|---|---|---|---|---|---|
| 4 hours, to 2021 | 0.5 | 1.7 | 4.0 | 7.5 | 9.3 | 10.6 | **7.0 (9.8)** |
| 4 hours, 2022 to 2024 | 0.5 | 0.8 | 1.5 | 3.1 | 3.8 | 3.3 | **2.6 (4.8)** |
| Daily, to 2021 | -0.2 | 0.1 | 0.1 | 0.1 | 0.3 | 2.9 | 0.2 (0.3) |
| Daily, 2022 to 2024 | 0.2 | 0.5 | 0.1 | -0.4 | -0.3 | 0.3 | -0.6 (-0.9) |

After these orders are decided the price goes on their way for about 30 seconds; the live orders leave at 16 to 28 seconds, when most of it is gone. Over the bar written before (1.5 bps, t 3, both periods).
**What it is worth: little.** These openings are 6 % of the dollars the bot sends in 2022 to 2024: 2.6 bps x 0.06 = 0.15 bps a dollar, of the 42 it earns. Not a reason to rebuild the clock by itself.
Whether Kraken's own quotes move within these seconds was not measured (its mark price is known by the minute).

## What spreading an order costs (`spreading.py`, `spreading.json`; asked by the study session)
Equal parts, the first at the close, the last T minutes later; cost of the price's own move only, bps a dollar traded. What the bot sends, 2022-03 to 2024, Kraken's mark:
| Over | Parts, one every 5 minutes | Cost (t) | Could be up to (2 errors) | Binance, to 2021 | Swing of one order |
|---|---|---|---|---|---|
| 5 min | 2 | 0.2 (0.9) | 0.7 | -0.1 | 17 |
| 15 | 4 | 0.2 (0.6) | 1.1 | 0.0 | 31 |
| 30 | 7 | 0.8 (1.4) | 2.0 | 0.4 | 44 |
| 60 | 13 | 1.6 (1.8) | 3.4 | 0.6 | 61 |
| 120 | 25 | 2.0 (1.5) | 4.7 | 1.1 | 84 |
| 240 | 49 | 2.6 (1.6) | 5.9 | 2.4 | 115 |

The number of parts does not matter (6 parts over the same time cost the same within 0.3 bps), the time does. **4 parts over 15 minutes are free; 7 over 30 cost under 1 bps; up to an hour about 1.5.** No line is told apart from 0 at t 2 for the bot
as a whole. By speed: the hourly strategies bear 30 minutes for nothing and pay 2.8 to 4.2 over 2 to 4 hours (t 2.3 to 2.4); the 4-hour ones pay 1 to 2 in the first 15 minutes; the daily ones 1 to 2 at any time.
At 33 dollars traded a year per dollar held (the study session's figure), 1.6 bps are about 0.5 % a year: small beside what finding 13 gives to orders in 6 parts at 1,000,000 USD (+42 % a year against +20 %).
Not measured: how fast Kraken's book refills. Finding 13 supposes it does between two parts; if it needs over 5 minutes, take fewer parts, not more time.

## Every shared idea, to 2021 (`ideas.py`, all 182 in `tables/ideas.csv`)
68 have t 2 or more at once, before costs (not corrected for 182 ideas: a gain here proves nothing, only how it fades is read). bps a dollar traded:
| Idea | Gain at once | t | Left 1 min | 5 | 15 | 60 | 240 | Half gone after | After a minute and 9.5 bps |
|---|---|---|---|---|---|---|---|---|---|
| learning, trees, next 4 h | 26.3 | 11.3 | 24.2 | 21.5 | 22.5 | 20.5 | 5.9 | 151 min | 14.7 |
| learning, trees, next 1 h | 23.6 | 7.7 | 18.3 | 16.1 | 17.6 | 16.1 | 3.0 | 118 | 8.8 |
| learning, simple model, next 1 h | 18.0 | 7.1 | 13.0 | 11.2 | 11.5 | 5.9 | -2.6 | 25 | 3.5 |
| twins, first hour, 50 most traded | 22.1 | 7.2 | 21.7 | 19.4 | 15.5 | 6.9 | 0.5 | 28 | 12.2 |
| crowd, panic, 15 minutes | 20.8 | 5.6 | 18.4 | 15.2 | 12.0 | 7.8 | 3.2 | 25 | 8.9 |
| crowd, panic, hourly | 32.2 | 5.5 | 30.0 | 26.4 | 26.9 | 15.4 | 16.0 | 57 | 20.5 |
| scales, volume breakout, 4 h | 50.2 | 5.3 | 44.9 | 45.9 | 49.1 | 49.4 | 45.9 | over 240 | 35.4 |
| scales, the coin's own 16 hours | 40.6 | 4.3 | 40.0 | 40.3 | 40.2 | 36.9 | 31.4 | over 240 | 30.5 |
| scales, after a rise, 4 h | 54.3 | 4.0 | 53.3 | 51.4 | 57.7 | 62.4 | 61.3 | over 240 | 43.8 |
| size, falls | 112.0 | 3.6 | 109.9 | 107.5 | 111.1 | 111.5 | 88.2 | over 240 | 100.4 |
| premium, US buyers | 59.3 | 3.5 | 58.9 | 59.7 | 61.1 | 52.6 | 45.4 | over 240 | 49.4 |
| crowd, excited | 110.3 | 3.3 | 113.0 | 116.9 | 116.3 | 107.0 | 81.4 | over 240 | 103.5 |
| events, Friday | 44.4 | 3.2 | 43.8 | 43.3 | 44.6 | 42.1 | 36.2 | over 240 | 34.2 |
| events, a listing announced | 5,284 | 3.4 | 33 | -375 | -475 | 149 | -53 | 0.5 | 24 (144 orders) |

- **Two kinds.** What follows a move (trends, breakouts, falls that go on) loses nothing in an hour, little in four. What bets on a return (panic, twins) loses half in 25 to 60 minutes. Learning is between: 8 to 28 % gone
  in the first minute, then steady for an hour (the simple 1-hour model goes on losing).
- **An hourly bot can hold 51 of the 68** (three quarters left at 5 minutes, half at 60); 61 earn over 9.5 bps after a minute; 48 do both.
- **Does waiting pay?** By the rule written before, for 2 of 182: two bets at 1 hour on Fibonacci levels, where a minute's wait adds 3 bps. Both are bets against the last move; neither passes its own bar (direction 4). Not usable.
- What bets against an extreme (Bollinger, RSI) loses 4 to 10 bps less when it waits one minute, and still loses.

**Does the last move simply go on for a minute?** (`first_minute.py`, all bars of the 25 coins, `first_minute.json`; I had written yes before measuring: wrong.) Move in the way of the bar just closed, first minute, bps (t):
| | On the hour, all bars | On the hour, the fifth that moved most | At half past, the same fifth |
|---|---|---|---|
| 1-hour bar, to 2021 | -0.5 (-2.3) | -1.3 | -2.2 (-5.3) |
| 1-hour bar, 2022 to 2024 | -0.7 (-9.1) | -1.6 (-5.0) | -2.2 (-10.3) |
| **4-hour bar, to 2021** | 2.1 (1.9) | **6.0 (11.6)** | -1.2 (0.2) |
| 4-hour bar, 2022 to 2024 | 0.2 (1.6) | 0.2 (2.6) | -0.9 (-1.3) |
| 4-hour bar, 2022 to 2024, Kraken's mark | 0.6 (4.5) | 1.2 (4.9) | -0.7 (-0.2) |

No: a move comes back a little in the next minute, except at the close of a 4-hour bar, where it goes on. At half past the hour it does not: so it is the clock, probably others who decide on 4-hour bars at the same second (not proven).
It was 6 bps after large bars to 2021 and is about 1 since: it has mostly faded. The bot's own 4-hour openings still lose 4 bps there: they are choicer than "a large bar".

Limits: strategies confirmed on all years; from 2022 the positions are those decided on spot prices.

## Not looked at
How fast Kraken's book refills after an order; seconds on Kraken itself; the ideas after 2021 (the brief stops them there); orders larger than the first trades; delays other than a fixed one.

## Answer for direction 13
Speed is not what holds the bot back, and an hourly clock is fast enough for what it holds. What an hourly bot cannot hold is a bet on a return: half is gone in 25 to 60 minutes. Nothing here is a rule to build.
