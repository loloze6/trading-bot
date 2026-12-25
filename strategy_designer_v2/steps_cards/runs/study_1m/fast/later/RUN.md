# Dig 4: `later`, why the later coins stopped paying (started 2026-12-24, 11:20 Paris)
Observation (BRIEFS.md rules 19 to 21): 2022-01 to 2026-08, each year apart. **These years prove nothing alone.** Nothing after 2026-08-31 is read; the 4 final coins never. Known before (fade): from 2025 the 7 old coins +76 %, the 18 later ones -62 %; the bot earned 37 bps a dollar on the old, 5 on the later.

## Written before any figure
**Words.** *Old:* BTC, ETH, LTC, XRP, BCH, XMR, ZEC. *Later:* our 18 others. *Coins of the time:* the 60 most traded dollar perpetuals of Binance over the 90 days before each quarter, listed 90 days, dead ones in, no dollar, index, metal, share, wrapped or leveraged token.
*Age:* days since the coin's first day on Binance (spot or perpetual). *Average coin:* equal parts of the coins of the time. *Against the average:* the coin's gain less the average coin's.
**Order of the looks.**
1. **Is it "old against later", or one or two coins?** Each coin, each year; the groups without their best and worst coin; middle coin beside the average (an average of 7 can be made by one).
2. **When:** month by month, the later against BTC and against the old; for each coin the month from which it only lost ground on BTC. All at once, or one by one?
3. **Is it age, on all coins of the time?** By age, each year, dead ones in.
4. **New coins put on sale:** coins in circulation, from CoinMarketCap's weekly pages as published then (200 largest). Growth over 12 months; share already out. Price fall against fall of the whole coin's worth.
5. **Who buys:** on spot against on the perpetual (money traded, buyers' share of it), open contracts against the coin's worth, funding, hours of the day.
6. **What their moves follow:** BTC, the average coin, their own; each year.
7. **Seen beforehand?** At each quarter's start, coins of the time ranked by each sign known that day; link of the ranks with the gain of the next quarter against the average. Signs, 9 and no more: age; supply growth of 12 months; share already out; perpetual's part of the money traded; open contracts to worth;
   funding of 90 days; gain against BTC of 365 days; distance under the highest price of 365 days; money traded to worth. Each year apart, and the same table for shuffled coins (how many links that large would luck give?).
8. **The bot:** why 5 bps a dollar: fewer rises, shorter ones, or the same rises without the bot in them?
**Expected (guesses):** the old's +76 % is mostly ZEC (and XMR); the later coins fell with nearly every coin that is not BTC; new supply is a part of it; the change is general and starts at the end of 2024 or in early 2025, not coin by coin; age says little once supply and past fall are known.
**Why this can't leak:** a sign uses days before the quarter; the list of coins too; a page of CoinMarketCap is read from the day after its date. Gains by group over a year are descriptions, not signals.

## Second look at the signs, written before its figures (11:35 Paris)
Seen: ranks of age, new supply, open contracts to worth, money traded to worth, perpetual's part are linked with the next quarter in nearly every quarter (`tables/time_coins.json`). **The trap:** a coin that swings more falls more in falling quarters and, its few large wins apart, ranks low in the others: these signs may only say "swings much".
So, for each sign: (a) the link once the coin's swing and its answer to the average coin's moves (both over the 90 days before) are taken out of the ranks; (b) in money: the third of the coins the sign calls good, less the third it calls bad, equal parts bought at the quarter's start, each year and in rising and falling quarters;
(c) the same with 5 groups of like swing first (coins compared inside their group). A sign that dies in (a) and (c) is "swing" and nothing more. No cost, no funding, no trade: a description.

## Third look, written before its figures (11:37 Paris)
Seen: the later coins fall against BTC together, in a few quarters (2025-Q1, 2025-Q4), as in 2022.
- **All at once: seen beforehand?** Each month, 2022-01 to 2026-08 (56): the average of the coins of the time (this quarter's list) less BTC. Four things known the evening before, no more: average funding of the coins over 30 days; their gain less BTC's over 90 days; share of them above their own 200-day average; BTC's gain over 90 days.
  Link of ranks, years apart, t; months sorted in thirds. With 4 signs luck gives a t of 2.3 one time in 10.
- **Are there more coins for the same money?** Dollar perpetuals open each January and in 2026-08, money traded a day in all, by coin, part of BTC and ETH, part of our 18.
- **Large winners:** coin-quarters that doubled, by year.
- **The bot:** for its coin-quarters on our later 18, link of the swing, age, new supply, funding, gain on BTC of 365 days (known before the quarter) with what it earned a dollar traded; and with the coin's own gain of the quarter. Five signs.

# What was seen (11:45 Paris). Observed on 2022-01 to 2026-08: proves nothing alone; not rebuilt by a checker
## In five lines
1. **The old coins' +76 % in 2025 is one coin, ZEC (+814 %).** Without ZEC and XMR the old made +2 %, BTC -6 %.
2. **The later coins did not stop in 2025: the middle one has lost ground to BTC every year since 2022.** What made their average look good in 2023 and 2024 was a few coins that doubled or more. In 2025 there were almost none.
3. **It happens to nearly all of them in the same quarters**, not coin by coin: 17 of 18 behind BTC in 2025-Q1 and again in 2025-Q4; 11 of 11 in 2022-Q1.
4. **New coins put on sale explain about a tenth of the fall.** Who buys did not visibly change. The number of coins did: 134 perpetuals in 2022, 698 in 2026-08, for the same money.
5. **Beforehand: the coins that swing least did better, in 16 quarters of 19, 2022 included.** Age, new supply and open contracts mostly say the same thing. And this does not help the bot: it earned a little MORE on the restless ones.

## 1 and 2. Old or later? The middle coin
| % over the year | 2022 | 2023 | 2024 | 2025 | 2026 (8 months) |
|---|---|---|---|---|---|
| BTC | -64 | 156 | 121 | -6 | -10 |
| Our 7 old, equal parts each day; without ZEC and XMR | -60; -63 | 67; 108 | 109; 113 | **76; 2** | -8; -30 |
| Our later ones, equal parts each day; the middle one | -81; -83 | 167; 104 | 86; 35 | -62; -67 | -18; -23 |
| Our later ones above BTC | 3 of 14 | 5 of 16 | 5 of 18 | 1 of 18 | 6 of 18 |
| **The 59 most traded coins of 1 January, dead ones in: average** | -78 | 152 | 38 | -65 | -16 |
| **the middle one** | -84 | 56 | -11 | -74 | -27 |
| above BTC, of 100 | 14 | 19 | 10 | 7 | 25 |
| at least doubled | 0 | 18 | 7 | **0** | 3 |

By quarter, 9.7 and 8.9 of 100 coins doubled in 2023 and 2024, more than half of them inside one quarter of each year; 2.5 and 2.8 in 2025 and 2026. Without them the average quarter was 7.1, -4.3, -21.5 and -14.9 %.
Checked a second way (`check.py`: spot prices, own code, lists of 30, 60 and 100): the middle coin is behind BTC in every year on every list; 0, 0 and 1 doubled in 2025; ZEC +810 %.

## 3. When
- The middle later coin lost to BTC in 15 quarters of 19. Worst: 2022-Q2 (-50, logs x 100), 2025-Q1 (-50), 2025-Q4 (-46), 2024-Q2 (-41). It won only in 2022-Q3, 2023-Q4, 2024-Q4, 2025-Q3: short stretches.
- Highest price counted in BTC, since 2022: 12 of the 18 in 2022 or early 2023; INJ at the end of 2023; SUI, ONDO, TAO, PEPE between 2024-10 and 2025-01; only TRX in 2026. The others have lost 72 to 99 % against BTC since.
- **Month by month, seen beforehand? Hardly.** Four things tried on 56 months. Best: share of coins above their own 200-day average, link -0.27 (t -2.0; luck alone gives 2.3 one time in 10), the same sign in all five years: after months when few were above it, the average coin kept up with BTC (-0.3 % a month); after the others, about -6 %.

## 4. New coins on sale
| Later coins, middle, logs x 100 | 2022 | 2023 | 2024 | 2025 | 2026 |
|---|---|---|---|---|---|
| Price | -182 | 79 | 32 | -110 | -26 |
| New coins in circulation | 21 | 13 | 4 | 9 | 2 |

So about 11 % of the fall in 2022 and 9 % in 2025. Between our coins, more new supply went with a larger fall in 2022 (link of ranks -0.78, few coins) but not in 2025 (+0.08). CoinMarketCap's counts have jumps that are corrections, not sales (DOGE, TRX in 2025). A sale feared, or coins sold without being counted, is not seen here.

## 5. Who buys (Binance)
- Same on old and later, no break in 2025: perpetuals are 79 to 85 % of the later coins' money; takers sell a little more than they buy, every year (-0.7 to -1.4 % of the money on spot, -1.5 to -2.5 % on perpetuals).
- Funding, what longs pay for borrowed bets, fell from 13 % a year (2024) to 2.3 and 0.1 %; on ETH, LTC, XRP, BCH too (13.6 to 4.2 and 0.4). Fewer people bet on rises, everywhere.
- **More coins, same money:** perpetuals traded 134 (2022-01), 354 (2025-01), 698 (2026-08) for 42, 78, 45 $bn a day; the middle coin 54, 25, 3.7 $m a day; our 18 later ones 14, 10, 4 % of it. That this thins out the large winners is a **guess**.
- Hours: the later coins' loss of 2025 is in all three thirds of the day (-20, -41, -48); no hour carries it.

## 6. What their moves follow
In 2025 the later coins moved more as one, and harder with BTC: share of the daily move common with the other later ones 72 of 100 (54 in 2024, 64 in 2022), 1.7 % for 1 % of BTC (1.2 and 1.3). XMR and ZEC went their own way (18 of 100 shared).

## 7. Beforehand, coin by coin (next quarter, coins of the time, 19 quarters)
| Sign, the good end first | Link of ranks, t | 2022, 23, 24, 25, 26 | Same, swing and answer to the market taken out, t | Good third less bad third, % a quarter, t | Inside coins of like swing, % a quarter, t |
|---|---|---|---|---|---|
| Swings little | 0.26, 4.9 | 0.39, 0.13, 0.19, 0.30, 0.32 | | 9.9, 1.7 | |
| Old | 0.26, 5.0 | 0.33, 0.10, 0.22, 0.40, 0.26 | 0.14, 2.9 | 10.3, 2.0 | 1.4, 0.6 |
| Few new coins in 12 months | 0.20, 4.1 | 0.19, 0.09, 0.19, 0.26, 0.29 | 0.13, 2.9 | 8.6, 2.8 | 1.3, 0.4 |
| Few open contracts for its worth | 0.25, 4.4 | 0.34, 0.11, 0.21, 0.39, 0.19 | 0.10, 2.2 | 7.3, 1.3 | -0.5, -0.2 |
| Little traded for its worth | 0.25, 4.0 | 0.40, 0.11, 0.18, 0.41, 0.15 | 0.08, 1.6 | 7.5, 1.3 | -0.6, -0.2 |
| Small part on perpetuals | 0.15, 5.2 | 0.23, 0.10, 0.13, 0.12, 0.18 | 0.04, 1.7 | 6.0, 1.6 | 0.6, 0.3 |
| Share already out; funding; past gain on BTC; near its top | 0.10; 0.09; 0.00; 0.08 | | under 1.4 | under 1.6 | funding 9.5, 2.3; others under 0 |

- **The same signs spoke in 2022 as in 2025.** Weakest in 2023.
- **What can be trusted:** which coins rank low, more than how much money it makes. In money it rests on 19 quarters and a few winners (t 1.3 to 2.8; the largest of nine by luck reaches 3.1 one time in 20). No cost, no funding, and it takes selling coins short to have it. 45 yearly cells looked at in the first table, 24 beyond what shuffling gives 5 times in 100.
- **Two of the signs stand a little beyond swing** (age, new supply: 2.9), on ranks only; in money, among coins of like swing, nothing is left.

## 8. The bot on them
| Before costs a dollar traded, bps (error) | 2022 | 2023-24 | 2025 to 2026-08 |
|---|---|---|---|
| BTC, ETH, LTC, XRP, BCH | 29.8 (12.2) | 25.7 (8.7) | 17.2 (6.6) |
| XMR, ZEC | 26.6 (16.8) | 25.5 (7.6) | 45.1 (15.9) |
| Later 18 | 33.7 (11.1) | **39.7 (10.5)** | **8.8 (5.9)** |
| Later less the five old, 5 to 95 of 100 | -7.7 to 15.3 | 5.2 to 24.1 | -15.7 to -1.2 |

- To 2024 the later coins paid MORE than the old. Since, less: a gap of about 8 bps with the five old ones, not 32: the rest is XMR and ZEC.
- **Why:** the bot buys rises, and theirs did not last: the 10 days after a crossing above the 20-day average gave -5.9 % (0.8) in 2025, -4.3 (1.2) in 2022, about 0 in 2023, 2024 and 2026. Ten-day rises of over 20 % filled 6 days of 100 instead of 14. It did not trade more, nor hold the wrong side: 40 days of 100 long, as in 2023.
- Its gain on a coin goes with the coin's own quarter (link 0.32, t 4.0), not known before. Of five signs known before, only swing speaks (0.14, t 2.2): it earns MORE on the restless coins, those that lose for a holder. **So the signs of part 7 are no reason to drop coins from the bot.**

## Against what I expected
Right: ZEC; the fall is general and starts at the turn of 2025. Wrong: I expected new supply to weigh more; and it is not new in 2025. Not foreseen: the middle coin loses to BTC every year.

## Facts for the register (section B, and A)
| Fact | Size and error | Years, coins | Why | Where it stops | What it can serve | File |
|---|---|---|---|---|---|---|
| **B6 corrected: "old against later" is mostly ZEC and XMR** | old +76 % in 2025, +2 % without the two; the bot 17.2 (6.6) bps a dollar on the five other old, 45 (16) on the two, 8.8 (5.9) on the later | 2025 to 2026-08, 25 coins | measured | the gap of 8 bps left: -15.7 to -1.2 | do not choose coins by age from this | `later/` |
| The middle coin loses to BTC every year | -84/-64, 56/156, -11/121, -74/-6, -27/-10 % (coin/BTC); 7 to 25 of 100 beat it | 2022 to 2026-08, 59 most traded of each January, dead in; same on 30 and 100, and on spot | measured; why: guess (new supply is a tenth, ever more coins) | 4 quarters of 19 went the other way | hold BTC, not a basket, when the bot wants "the market"; a short leg | `later/` |
| A basket's gain is a few coins that double | 9.7 and 8.9 of 100 coin-quarters in 2023-24, over half of them in one quarter a year; 2.5 since 2025 | same | measured | not known before | what makes a quarter with many of them? | `later/` |
| The later coins fall behind together | 17 of 18 behind BTC in 2025-Q1 and in 2025-Q4; the daily move common for 72 of 100 in 2025 (54 in 2024) | 18 later coins | measured | not seen beforehand by month: best of 4 signs t -2.0 | one question on the market, not 18 | `later/` |
| Coins that swing little do better the next quarter | link of ranks 0.26 (t 4.9), above 0 in 16 of 19; 9.9 % a quarter between thirds (t 1.7) | 2022 to 2026-08, coins of the time | guess: the restless are those just fashionable | in money not proven; the bot earns more on the restless | a slow book apart from the bot; not a filter for it | `later/` |
| Age, new supply, open contracts say mostly "swings much" | t 4 to 5 alone; among coins of like swing 1.4 % a quarter or less (t under 0.7) | same | measured | age and new supply keep t 2.9 on ranks | one sign, not four | `later/` |
| Rises of the later coins do not last in weak years | 10 days after crossing the 20-day average: -5.9 % (0.8) in 2025, -4.3 (1.2) in 2022; about 0 in 2023, 2024, 2026 | 18 later coins | with A11: unknown | - | the bot's loss there is this | `later/` |

**The two factors (rule 21):** this dig ends in facts, not in a trade. The slow book would be about 9.9 % a quarter between thirds before all costs and, if half of its coins change each quarter (not measured), about 1/45 of the account traded a day: far from 2 % a day whatever its truth.

## Next question
**What makes the quarters in which many coins double** (2023-Q1, 2023-Q4, 2024-Q1), and is it the same thing as "rises last"? The bot, the basket and the later coins all live from those. Second: BTC held and the middle coin sold, month by month, at real costs and funding, on coins not used here.
Not looked at: what holders do on the chains; sales by funds or teams; other exchanges than Binance; hourly behaviour of the coins that doubled.

## Exchanges of tokens read as gains (2026-12-25, 17:40 Paris; asked by the study session after dig 19)
**The fault.** The daily tables (`/root/later/perp.pkl`, `spot.pkl`) kept a coin's old price before it was exchanged for another number of coins, and one name for two different coins. **Mended once, in `exchanges.py`,** now the only reader of the two tables for `held.py` (and all that uses it), `time_coins.py`, `signs.py`, `check.py`, `held/check.py`, `../failed_rise/look.py`, `../elsewhere/coin_months.py`, `../opposites/`.
| What | Coins |
|---|---|
| Exchanged, spot | COCOS 2021-01-23 x 1000; BTCST 2021-03-19 x 0.1; DREP 2021-04-02 x 100; SUN 2021-06-18 x 0.001; and four not known before: **VIDT 2022-11-09 x 0.1, BNX 2023-02-22 x 0.01, QUICK 2023-07-21 x 0.001, STRAX 2024-03-28 x 0.1** |
| Exchanged, perpetuals | BNX 2023-02-22 (started at 0.0165 of its last price after 21 days) |
| Name given to another coin | spot LUNA 2022-05-31; perpetuals PUMP 2025-07-10, LIT 2025-12-23 |
| Ended at a dust price | VEN 2018 |

**The rule that finds others:** a return after 2 days or more without a price, at a price over 1.25 times away, that is not in the lists, stops the reader. 22 such returns exist: the 13 above, and 9 coins that simply came back (TLM, MAVIA, AERGO, CTK, CVC, SLP, AIA, KEY, FTT). It cannot see an exchange made without a stop of 2 days; no daily step over 3 times up or 70 % down looked like one.
**A second hole, found by the checker in dig 19 (18:15 Paris): days without prices.** Binance's MONTHLY files miss 26 to 28 February and 1 and 2 April 2022 for 47 perpetuals (NEAR, WAVES, KNC, FIL ...), so these coins fell out of the lists of March 2022. Its daily files have them: 242 coin-days filled (`data.py holes`); no other day has more than one coin missing. The reader now also stops when more than 5 coins have no price on a day. The engine's price files had this mended from the start (`../moving/bot_moving.py`): F11, F15, F16 are not touched.
**Run again after both, compared figure by figure with the first tables: no conclusion changes.** Those quoted that move:
| Fact | First | Now |
|---|---|---|
| F5 (bitcoin held, the others sold) | Sharpe 0.95 (0.42), t 2.05; 41, 6, 39, 90, 28 %; 523 bps a dollar; bot 1.94 with a quarter | **0.92** (0.42), t **1.99**; **35, 4,** 39, **94, 26** %; 520 bps; 1.93 |
| F5's judge, places 101 to 160, versions 5 and 6 | 0.48 and 0.47; the others lose the account | **0.33 and 0.33**; the same |
| F8 (doublings alone) | 73 of 106, 87 % on 3 days; since 2025 37 of 38; places 101 to 160 77 of 105 | 73 of 106, 89 %; 36 of 37; 79 of 107 |
| F9 (its coins' rises of 50 to 100 %) | 74 | 75 |
| Signs: age, beyond the swing | t 2.9 | t 2.7 |
| Dig 19: rule less bot, all and since 2022 | A +0.08, +0.14; B -0.07, -0.05 | A +0.09, +0.15; B -0.08, -0.07 |
| Dig 19: plain pair less bot, all and since 2022 | A +0.14, +0.31; B -0.02, +0.11 | A +0.14, +0.30; B **-0.06, +0.06** |
| Dig 19: 200 coins sold, points a year | 30 as it was, 20 each day | **22, 13** |
| `elsewhere`, average coin of July 2022 | +24.3 % | +26.2 % (still "rising") |

F7 (-3.8 (2.3)) and F10 (-24 %, 30 of 100 above 0) are back at their first figures.
**Not touched:** F1 (a middle is safe, and **the +754 % of 2021 stands:** none of the exchanged coins was among the 59 of 1 January 2021), F2, F3, F4 (11 seasons of 11, 13 of 15), F12, F13, F6, F9 (the bot's own coins). F11, F15 and F16: their engine files had these coins started afresh, no step over 4 times between two hours; LIT stood among the alike coins of early 2026 with the old coin's age: without it the gap of 2025-26 is 5.3 for 5.1.

**The other programs, by reading (their hourly files are not on this machine; nothing run):**
| Programs | Does an exchanged coin and its day enter? |
|---|---|
| `failed_rise/` (look, large, low, plain, shorts, why, who) | No: perpetuals from 2021, only BNX; its signals need 20 closes in a row and its gains start on a day with a price, so none crosses the stop of 21 days. New LIT and PUMP carried their old birthday: they may enter a quarter early |
| `cells/`, `falls/scales`, `falls/forced`, `falling/hedge`, `falling/pool`, `scales`, `size`, `exits`, `recent` on "the 25 most traded" | No: before their stop the eight stood at places 82 to 177 of the 30 days' money, never in the 25; and most fill 3 to 6 hours only, less than a stop. LUNA of May 2022 in a month's average of 25 (`falling/`): old LUNA lost all, the new price reads -90 %: 0.4 point on that month |
| `cells/why`, `cells/together` on places 26 to 75 | No: gains fill 3 hours only, across a stop there is none |
| `rise/`, `crowd_long/`, all on our 25 coins or 15 named others | No such coin |
| **`twins/` "wide", 2022 to 2024 (`recent/`)** | **NOT SETTLED:** it holds pairs among the 50 most traded across stops, and BNX was 43rd on 1 January 2023. Its author can tell in a line whether BNX was in a pair in the first half of 2023. To 2021: none was in the 50 at a half-year's start |
