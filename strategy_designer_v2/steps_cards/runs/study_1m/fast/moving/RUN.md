# Direction 21: `moving`, a list of coins that moves (started 2026-12-24, 02:20 Paris)

Question: **would the bot do better on the coins most traded at each date than on its fixed list?** A measure on 2022-01-01 to 2024-12-31; nothing from 2025 on is fetched or read; no portfolio is built.
Same session and branch as directions 6 and 14. The engine runs from a private copy, by direction 1's method (`scales/bot_at_the_time_howto.md`); not one line of shared code is changed.

## Rules, committed before any result
- **What is run:** the strategies the replay without hindsight held in 2022 to 2024 (56 daily, 4 of 4 hours, 10 hourly), their windows and weights unchanged. They read prices, volume and trades only (checked in their configs).
- **Prices, the same for every list:** Binance's dollar perpetual; before its first day, Binance spot of the same coin (needed for warm-up; kept only if the two prices agree within 5 % where they meet, and only after the last hole of 3 days or more, so that
  a ticker used again, such as LUNA, is not joined to another coin). Funding: Binance's own.
- **Lists** (`lists.py`). (a), the main one: the 25 most traded over the quarter before, renewed each quarter, dead ones in, listed 90 days. (b): the same among coins whose Kraken contract was open that day (from 2022-Q2; upper figure, removed contracts missing).
  Beside: **fixed**, the 25 research coins of the replay (the bot has 24 of its own; the replay was made on these).
- **A coin that dies while held stays in, with its loss.** The engine's own rule leaves out every window a coin does not finish: the dead would vanish without their loss. So after its last bar a coin is carried at its last price, and it counts until the
  day after its last bar, when its position is sold.
- **The account:** equal shares over the day's coins that could be run; entering or leaving the list is a trade of the position held. Costs on 82 % of the trades (as the bot sends): 9.5 bps for the 12 most traded of the quarter before, 15 for the others, in every list.
- **Worth a proposal only if** (a) has a Sharpe at least 0.2 above fixed over 2022 to 2024, and not lower in more than one of the 3 years. Shown: % a year at a 20 % worst fall, the error of the difference (30-day blocks drawn again, both books on the same
  blocks, 2,000 draws), ours and the others inside (a), and fixed on (b)'s days.
- **Partial:** daily and 4-hour strategies first; the table is named partial, and the hourly ones can change it.
- **Leans towards the fixed list:** the strategies were confirmed on these coins, and the coins were picked as alive in 2026. So a win of (a) says more than a loss.
- **Check:** fixed, on these prices, must look like the replay's own days of 2022 to 2024 (correlation 0.8 or more), else nothing is judged.
- **Expected:** (a) is worse or equal; its error is larger than 0.2, so the answer may be "cannot tell".

## Prices checked before any result (2026-12-24; 92 coins: the 81 of list (a), those of (b), and ours)
- **No change of unit.** Largest price jump across a stop of 3 hours or more, any date: 2.7 % (BNB, 2018-02); 158 stops looked at. Largest hours from 2021-10: LUNA x 4.8 (2022-05-11), UNFI x 3.9 (2022-06-07), TRB x 2.7 (2023-12-31), PEOPLE x 1.7, FTT x 1.6,
  each on hundreds of thousands of trades or more: real moves.
- **8 coins end before the file does**, sold at their last price: LUNA 0.008 (82 a week before), FTT 1.59 (22), UNFI 1.73 (2.89), BLZ 0.068 (0.148), and WAVES, MATIC, RNDR, TOMO within 17 % of the week before (the last three swapped for a new coin: a fair sale).
- LUNA stops on 2022-05-12; the new coin that took its ticker is another name here (LUNA2) and is not joined to it. FIL has no spot part before its perpetual (prices 23 % apart where they met).
- Whole days absent from the archive's monthly files (2022-02-26 to 28, 2022-04-01 and 02) were taken from its daily files; none is still absent.

## Corrections and additions made before any figure (2026-12-24, about 03:05 Paris; from the checker, `checker/CHECKS.md` part 10)
- **A dead coin took a seat.** (a) for 2023-Q1 held FTT, whose last trade was on 2022-11-14: the archive goes on with empty bars. General rule now, every quarter and both lists: a coin is alive only if money was traded in it the day before the quarter. CRV takes
  the seat; nothing else changes. The checker's own lists, made from the archive, differ then only by ENA in 2024-Q3, listed 90 days before to the day (mine wants 90 full days).
- **"Dead coins with their loss" rests on LUNA alone.** Only LUNA (2022-05-12) and TOMO (2023-11-14, a swap: no fall) end while on list (a), none on (b). FTT falls when it is on no list.
- **Young coins work less.** 64 of the 300 seats of (a) had under 475 days of history, too few for the strategies that look at a year of agitation. Shown beside each Sharpe: the part of (strategy, window, coin) that could not be run, by year, for (a) and fixed.
  A second line for both: each strategy's money spread only over the coins it could be run on. **The mark stays on the main line**, where those seats sit idle.

## PARTIAL table: the 60 daily and 4-hour strategies, 75 to 80 % of the weight (2026-12-24, 04:45 Paris)
**Partial answer: not worth a proposal. The moving list does worse than the fixed one, in each of the 3 years.** The 10 hourly strategies are still running and can change the figures. `tables/judge_partial.json`.

| Book, 2022 to 2024 | Sharpe | 2022 | 2023 | 2024 | % a year at a 20 % worst fall | Before costs and funding, Sharpe | Earned a dollar traded, bps | Coins a day | Could not be run, %, by year |
|---|---|---|---|---|---|---|---|---|---|
| **(a) 25 most traded** | **1.22** | 0.85 | 1.41 | 1.75 | 30 | 1.76 | 35 | 24 | 11, 9, 15 |
| **Fixed, our 25** | **1.78** | 1.00 | 2.34 | 2.45 | 61 | 2.39 | 47 | 20 to 24 | 23, 16, 7 |
| Inside (a): ours only | 1.51 | 1.18 | 1.16 | 2.15 | 41 | 2.03 | 42 | 10 | |
| Inside (a): the others only | 0.85 | 0.55 | 1.43 | 1.01 | 17 | 1.35 | 29 | 14 | |
| (a), only the seats that could work | 1.17 | 0.84 | 1.38 | 1.61 | | | | | |
| Fixed, only the seats that could work | 1.76 | 0.98 | 2.35 | 2.39 | | | | | |
| (b) open on Kraken, from 2022-04 (upper figure) | 1.55 | 1.18 | 1.82 | 2.08 | 51 | 2.10 | 44 | 19 to 25 | |
| Fixed, from 2022-04 | 1.83 | 1.07 | 2.34 | 2.45 | 66 | 2.45 | 49 | 20 to 24 | |

| Difference of Sharpe | | Error (one standard deviation) | 5 to 95 of 100 draws |
|---|---|---|---|
| **(a) less fixed** (mark: +0.2) | **-0.56** | 0.22 | -0.97 to -0.24 |
| The same, only the seats that could work | -0.59 | 0.23 | -1.01 to -0.26 |
| (b) less fixed, from 2022-04 | -0.28 | 0.21 | -0.66 to 0.00 |

- **Neither costs nor young coins explain it:** the gap is as wide before costs and funding (1.76 against 2.39), and on the seats that could work.
- **LUNA explains little:** without it (a) gives 1.27 (a look taken after the result).
- **What it does not prove: that our coins are better coins.** The strategies were confirmed on these coins, over years that include 2022 to 2024, and the coins were picked as alive in 2026. Both help fixed, by an amount this test cannot measure. It says there is no case for
  changing the list; it does not say what the fixed list will earn. The strategies still earn on the coins they were not chosen on (0.85, positive in each year), at less than half the Sharpe of fixed.
- **Checks:** fixed looks like the replay on Kraken's prices (correlation 0.90; the replay, all 70 strategies, 2.31). The two main lines made again by other code (`check_judge.py`) agree to the second decimal, year by year. The treatment of coins that stop is the
  same as in direction 1's corrected judge (code read side by side). The judge stopped on an error at its first start, before any figure: FTT, on no list, added an empty column to the table of members; corrected, and the coin-windows asked for were right (none extra, none missing).
- `days/`: the coin-days of each strategy, for the checker; `days/names.json` says which file is which strategy.

## Ours against the others, inside list (a): rules written before any of these figures (2026-12-24, 05:00 Paris)
Asked by the study session after the partial table (known by then: inside (a), ours 1.51, the others 0.85, daily and 4-hour strategies). To 2021 direction 1 found the two equal. Script: `others.py`, all 70 strategies, 2022 to 2024.
- **Each line is a book of its own:** equal shares over its coins of the day, entering and leaving paid, costs and funding as in the main table. Beside it: **gain per dollar traded before costs**, all money added up (direction 1's formula), which does not depend on how many
  coins the book spreads over; it is the figure read below.
- **Errors:** 30-day blocks drawn again, both sides on the same blocks, 2,000 draws; 5 to 95 of 100.
- **1. Ours against the others:** by year; by bar (1 day, 4 hours, 1 hour).
- **2. Known at the time,** on the first day of each quarter. **Age:** days since the coin's first day on Binance, spot or perpetual, under its ticker, in the archive: under 2 years (730 days) or not. **Traded money:** the 12 most traded of the quarter before, or places 13 to 25.
  (The first 12 also pay the lower cost: read before costs.)
- **Youth, or not being picked?** The same two splits are made of OUR coins inside (a). Read on the old coins alone, gain per dollar, others against ours: at least three quarters: **youth**; less than half: **not being picked**; between: both. "Uncertain" is added if 0 is within the 5 to 95 of
  the difference. The same reading on places 1 to 12 alone, for size. A cell of fewer than 20 coin-quarters is shown, not read.
- **3. Our 25 themselves** (the fixed list): first day on Binance before 2020-01-01, or later.
- **What it cannot tell apart:** a coin picked because it was alive in 2026, and a strategy confirmed on that coin. Both are "being picked".
- **Expected:** the others below ours at every age and size, by less among the large; errors wide enough that most splits say "uncertain".

## (c) settled coins only: rule written before its figures (2026-12-24, 05:05 Paris)
**The idea comes from a second look at these same years** (the checker, `checker/CHECKS.md`, after the partial table: 1.61 against 1.54 on such coins inside (a), but 7 and 4 seats). It measures how far the bot's figure can be trusted; it is not a proposal.
- **Rule, given by the study session:** a coin is in if it was among the 25 of list (a) in each of the 4 quarters before, and is still alive when the quarter starts; for 2022 the lists of 2021 are made by the same rule. Every such coin, ours or not, whether or not it is
  among the 25 of the quarter itself; equal shares; the dead with their loss.
- **Shown:** seats a quarter, ours and the others; Sharpe by year; the others against ours with error, read as the other splits (gain per dollar traded; fewer than 20 coin-quarters on a side: shown, not read).
- Coins that fell out of the 25 are run by the same engine, on the same prices and windows.
