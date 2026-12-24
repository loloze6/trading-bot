# More coins for the same bot? (2026-12-24, 12:20 Paris; asked by the study session)
Fact it starts from: the bot gained in 33 of 33 doublings of its own coins, and its coins hardly doubled in 2025-26 while others did. Would it catch those of coins it does not hold, and what would those coins cost it the rest of the time?

## Part 1, on files that exist (`moving/`, 2022 to 2024), written before any of its figures
Known: list (a), the 25 most traded of each quarter: Sharpe 1.60; ours, fixed: 1.99; the others inside (a): 1.18, all three years above 0. So this is no fresh ground: a measure, no proof.
- **The bot:** the 70 strategies, their weights of each window, unchanged; the engine's own coin-days.
- **Coins added:** those of (a) that are not among our 25, in the quarters they are on the list (175 coin-quarters).
- **Costs, each coin its own, bps a side:** ours: `spread/by_coin.csv`, by year (the next year's figure where one is missing). Others: 9.5 for the 12 most traded, 15 beyond, x 1.6 in 2022 and x 1.4 in 2023; beside, 26 for every added coin. x 0.82 as everywhere (orders that cancel). Funding: Binance's.
- **1. Coin-months** of the added coins and of ours, on the same prices: doubled (highest close at twice the month's start or more), rose 50 to 100 %, all others. Number, how many the bot gained in, gain and costs in points a coin-year of a whole share, bps a dollar traded.
- **2. A coin added, in money:** for 1,000 euros that follow the bot on that coin alone for a year: from doublings, from rises of 50 to 100 %, from the rest, costs and funding inside. By year; error over coins; how many of the coins end above 0.
- **3. MORE coins at the same money:** ours alone; ours and the added (each day equal shares over all coins of the day). Sharpe by year, swing, worst fall, gain a dollar traded and dollars traded a day; difference with error (30-day blocks, both on the same). Beside: how alike the two parts are (link of weeks).
- **More coins help if** the difference of Sharpe is above 0 with 5 of 100 draws or fewer under 0, and in 2 years of 3 at least. Anything else: not shown.
**Expected (guesses):** it gains in 9 of 10 doublings of the added coins, a little less a dollar than on ours; the rest of the time they lose after their own costs; more coins lower the swing and the gain together: Sharpe about the same (-0.1 to +0.2).
**Why this can't leak:** a quarter's list uses the quarter before; strategies and weights were decided on the windows before; "doubled" is known only afterwards and chooses nothing in part 3. Caution: our 25 were picked alive in 2026, the added ones were not.

# Part 1: what was seen (12:20 Paris). Proves nothing alone; not rebuilt by a checker
**The bot catches the doublings of coins it does not hold as surely as its own: 12 of 12. But a coin added brought 23 euros a year for 1,000, against 61 for one of ours, and adding them LOWERED the result in each of the three years: Sharpe 1.70 against 2.06. More coins do not help, 2022 to 2024.**

| Coin-months, 2022 to 2024 | Ours: number, of 100; bot above 0 | Net a dollar traded, bps | Added: number, of 100; bot above 0 | Net a dollar traded, bps |
|---|---|---|---|---|
| Doubled | 30, 3.8; **30 of 30** | 215 | 12, 2.4; **12 of 12** | 157 |
| Rose 50 to 100 % | 45, 5.7; 45 of 45 | 102 | 26, 5.2; 21 | 74 |
| The rest | 717, 90.5; 376 | 8.0 | 463, 92.4; 227 | 2.5 |

| 1,000 euros on one coin for a year, net | Ours | Added | Added in 2022, 2023, 2024 |
|---|---|---|---|
| From its doublings | 24 | 8 | 7, 12, 6 |
| From its rises of 50 to 100 % | 18 | 10 | 5, 12, 11 |
| **From the rest of the time** | **20** | **5** | 18, **-14**, 12 |
| All (error over coins) | **61 (5)** | **23 (6)** | 29, 11, 30 |
| Paid in costs, inside the above | 29 | 31 | 32, 40, 20 |
| Coins above 0 | 25 of 25 | 38 of 59 | |

| Equal shares over the coins of the day | Sharpe | 2022, 23, 24 | % a year; swing | Net bps a dollar x traded a day | Coins a day |
|---|---|---|---|---|---|
| Ours | **2.06** | 1.35, 2.02, 2.97 | 5.9; 2.9 | 21.4 x 7.6 % | 22 |
| Ours and the added | **1.70** | 1.18, 1.55, 2.58 | 4.6; 2.7 | 17.8 x 7.0 % | 36 |
| The added alone | 0.89 | 0.89, 0.58, 1.22 | 2.3; 2.6 | 10.4 x 6.1 % | 14 |
| Ours and the added, those at 26 bps | 1.47 | 1.08, 1.17, 2.27 | 3.9; 2.7 | 15.3 x 7.0 % | 36 |

- Difference -0.38 (error 0.13; -0.58 to -0.15); under 0 in the three years. Asked: above 0. **Not met, the other way.**
- **Why more coins do not calm the book:** both parts live on the same weeks (link 0.76); the swing falls from 2.9 to 2.7 only, the gain from 5.9 to 4.6.
- **The rest of the time, a coin added does not lose, it earns almost nothing:** 5 euros after 31 of costs. Its doublings bring 8, not enough to matter.
- **Caution, and it is large:** ours were picked in 2026 among coins alive; PEPE, SUI, INJ, whose doublings make our 24 euros, are in the list for that reason. The added coins were chosen by what was known. So "61 against 23" is not what a new coin costs or brings; 23 is the fairer figure for ANY coin taken by rule, and the measure flatters ours by an amount it cannot tell.
- Same prices, strategies and weights as `moving/`; costs by coin instead of two rates (2.06 for 1.99 there).

**Against what I expected.** Right: all doublings caught, less a dollar. Wrong: the rest does not lose; and the Sharpe falls by more than I said.

## 2025-01 to 2026-08: what it would take (NOT run)
Nothing is on disk: the engine's days stop at 2024-12. Prices by the hour for 69, 165 or 277 coins, some minutes. The strategies the replay held in those five windows are known: 153 strategy-windows. Time from the speed measured in `moving/` (4 cores):
| Coins each quarter, beside our 25 | Coin-windows | Hours, all strategies | Daily ones only (71 % of the strategy-windows) |
|---|---|---|---|
| 25 | 6,800 | 2.4 | 1.2 |
| **60** | 12,900 | **4.6** | **2.2** |
| 100 | 20,800 | 7.5 | 3.6 |

What to expect, from the figures above: 38 doublings alone or not on the 60 in 20 months is 3.2 of 100 coin-months; at 29 euros each for a share of 1,000 (2022 to 2024), about 11 euros a coin-year, on top of a rest that may well lose in such years. For more coins to help, they must beat what ours bring since 2025.

| Fact for the register | Size and error | Years, coins | Why | Where it stops | What it can serve | File |
|---|---|---|---|---|---|---|
| The bot catches doublings on any coin | 12 of 12 on coins it does not hold, 30 of 30 on its own | 2022-24, 59 added coins | measured: it follows the coin's own rise, two to three weeks long | 157 bps a dollar against 215 | the strategies are not tied to our coins | `later/more/` |
| **More coins at the same money did not help** | Sharpe 1.70 against 2.06, difference -0.38 (0.13), under 0 in 3 years of 3 | 25 against 36 coins a day, 2022-24 | measured: same weeks (link 0.76), a third of the gain a coin | ours were picked alive in 2026 | do not widen the list on 2022-24; 2025-26 not known | `later/more/` |
| Outside large rises the bot earns next to nothing, on any coin | the rest: 8.0 bps a dollar on ours, 2.5 on the added | same | measured | - | trade less there? the months are known only afterwards | `later/more/` |

# Part 2: 2025-01 to 2026-08, 60 coins (written before the run; the study session's yes of 12:13 Paris)
**Question:** in the years when our coins hardly doubled and others did, would more coins have helped the same bot? Observation: nothing after 2026-08-31 is read, and it proves nothing alone.
- **The bot:** the strategies the replay held in its five windows of these months, their weights, unchanged. The daily ones first (108 of 153 strategy-windows).
- **Coins:** our 25; and for each quarter the 60 most traded dollar perpetuals of the quarter before, listed 90 days, dead ones in with their loss to the last price; no dollar, index, metal, share; the 4 final coins never. The first 25 of each list are read apart.
- **Prices, engine, treatment of coins that stop:** those of `moving/` (Binance perpetuals, spot before they exist), the same code, with other dates (`run_2025.py` lists what differs).
- **Costs, bps a side:** ours `spread/by_coin.csv`, by year. Added: 9.5 for the 12 most traded, 15 for places 13 to 25, 20 for 26 to 60; beside, 26 for all the added. x 0.82. Funding: Binance's.
- **Read as in part 1:** coin-months by kind; 1,000 euros on one coin for a year; books at equal shares; each year apart.
- **The answer changes ("more coins help since 2025") if either**
  - (A) a coin added brings more than one of ours for 1,000 euros a year, in 2025 AND in 2026; or
  - (B) ours and the added together do better than ours alone by 0.1 of Sharpe or more over the 20 months.
  Either would be a reason to look further, not to change the list: 20 months know a difference of Sharpe to about 0.2 or 0.3.
- **Stop after the daily strategies if** (A) fails in both years and the difference of (B) is -0.1 or less. Otherwise the 4-hour and hourly ones are run too (2.4 hours more).
**Expected (guesses):** nearly all doublings of the added coins caught; an added coin at 0 to 15 euros a year, ours at 0 to 20 with ZEC making much of it; together: a difference between -0.2 and +0.2, so probably no clear answer.
**Why this can't leak:** lists from the quarter before; strategies and weights decided on the windows before; no price after 2026-08-31 in the folder (asserted).
- **Prices, two repairs before the run:** Binance's spot files count in microseconds since 2025 (converted); a ticker silent for more than 7 days and back is another coin and starts again there, its first 90 days left out: LIT (326 days, 0.59 then 3.74), PUMP (27 days, 0.047 then 0.0052), AERGO (20 days).

# Part 2: what was seen (14:35 Paris). The daily strategies settle it by the rule above; the 4-hour and hourly ones are not run
**1,000 euros on one coin for a year brought 15 euros on ours and -3 on an added coin. Together: Sharpe 0.29 against 0.75 for ours alone. (A) fails in both years, (B) is -0.45: stop.** Daily strategies only (71 to 74 % of the bot's weight). 31 strategies, none failed; 7,502 of 9,162 coin-windows traded, 998 left out because the coin's history is shorter than the strategy asks, 662 for its first 90 days.

| 1,000 euros on one coin for a year, net | Ours | Ours without ZEC | Added, the 60 | of which places 1 to 25 |
|---|---|---|---|---|
| **2025** (error over coins) | **13 (7)** | 8 (5) | **-5 (4)** | -1 (8) |
| **2026, to August** | **18 (8)** | 17 (8) | **1 (6)** | 2 (13) |
| Both | 15 (6) | 11 (5) | -3 (4) | 0 (7) |
| from its doublings | 4 | 2 | 3 | 1 |
| from its rises of 50 to 100 % | 8 | 7 | 4 | 5 |
| from the rest of the time | 3 | 3 | **-9** | -6 |
| Paid in costs, inside the above | 9 | 9 | 12 | 9 |
| Coins above 0 | 19 of 25 | 18 of 24 | 58 of 135 | 13 of 43 |

| Equal shares over the coins of the day | Sharpe | 2025, 2026 | % a year; swing | Net bps a dollar x traded a day | Coins a day |
|---|---|---|---|---|---|
| Ours | **0.75** | 0.63, 0.94 | 1.5; 2.0 | 12.2 x 3.3 % | 25 |
| Ours and the first 25 | 0.58 | 0.47, 0.75 | 1.0; 1.7 | 9.1 x 3.0 % | 38 |
| **Ours and the 60** | **0.29** | 0.15, 0.56 | 0.5; 1.5 | 4.5 x 2.7 % | 62 |
| The added alone | -0.15 | -0.28, 0.11 | -0.2; 1.3 | -2.3 x 2.3 % | 38 |
| Ours and the 60, added at 26 bps | 0.06 | -0.07, 0.28 | 0.1; 1.5 | 0.9 x 2.7 % | 62 |

Difference, ours and the 60 less ours: -0.45 (error 0.25; 5 to 95 of 100: -0.94 to -0.11). With the first 25: -0.17 (0.18), not told from 0.

## Why (`why_2025.py`; looked for after the result, so observations only)
- **The doublings are there, and are not enough.** 25 on the added coins against 4 on ours; the bot gained in 18 of 25. They bring 3 euros a coin-year; the other 90 months of 100 take 9. On coins where only about half the strategies had enough history to trade: 13 of 19; on the others: 5 of 6 (DASH doubled and came back within the month). Too few to say that youth is the reason.
- **Two thirds of the gap is not costs.** Prices alone, before costs: 24 euros on ours, 9 on the added (19.8 and 10.8 bps a dollar; difference 9.0, error 6.4, so it is not certain a dollar). At OUR coins' costs an added coin would bring 4 instead of -3, and the two together 0.53: still under 0.75.
- **Selling short lost on both in 2025, and more on the added:** -23 euros a year of days sold, against -13 on ours. In 2026: -1 against +29. Bought: +8 and +4, against +28 and +11.
- **Young coins were worse in 2025, not in 2026.** Added coins on which 9 of 10 strategies or more could trade: 16.5 bps a dollar before costs, near ours (19.4); the younger: -1.8. The difference is 34.7 (error 11.2) in 2025 and 1.3 (14.4) in 2026. One year of two, and cut after seeing: no rule. Keeping only the added coins with that history gives 0.51 together, still under 0.75.
- **More coins do calm the book, by less than they take:** swing 2.0 to 1.5, gain 1.5 to 0.5; same weeks (link 0.84).

**Checks.** Our coins here against the bot's replay on its own prices, day by day: link 0.997. The euros, the Sharpe and the list of doublings made again by other code: the same to 0.2 euro and 0.01.
**Cautions.** Our 25 were picked in 2026 among coins alive: 15 is flattered by an amount this cannot tell, so "ours against added" is partly "picked afterwards against picked by rule"; -3 (error 4) is the fair figure for a coin taken by rule. The costs of the added are assumed by place, not measured. 20 months, daily strategies only.
**Against what I expected.** Wrong: doublings caught 18 of 25, not nearly all; an added coin under my 0 to 15; the difference under my -0.2. Right: ours at 0 to 20 (but ZEC makes only 4 of the 15, not much of it).

| Fact for the register | Size and error | Years, coins | Why | Where it stops | What it can serve | File |
|---|---|---|---|---|---|---|
| **More coins did not help since 2025 either** | Sharpe 0.29 against 0.75: -0.45 (0.25); 2022-24: -0.38 (0.13); under 0 in each of the 5 years | 135 added coins, 60 a quarter; daily strategies in 2025-26 | measured: outside large rises an added coin loses 9 euros per 1,000 a year, its doublings bring 3 | our coins were picked alive in 2026; the first 25 alone: -0.17 (0.18) | do not widen the list by amount traded | `later/more/` |
| A coin taken by rule brings about nothing to the daily strategies since 2025 | -3 euros per 1,000 a year (4); -5 in 2025, 1 in 2026 | same | measured: 9 from prices, 12 of costs | 4 at our coins' costs | what a new coin is worth before any reason to pick it | `later/more/` |
| The bot does not gain in every doubling of an added coin | 18 of 25 gained | added coins, 2025-26, daily strategies | not known: 13 of 19 on young coins, 5 of 6 on the others | too few to tell youth from chance | corrects "caught on any coin" (12 of 12, 2022-24) | `later/more/` |

**Next question:** since 2025 ours beat a coin taken by rule in both years, before costs too. How much of that is the choice made in 2026 among living coins, and how much something that was visible beforehand (long history, cheap to trade)? If it is the choice, the bot's own past figures are flattered by it.
