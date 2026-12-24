# Direction 19, outlook: what the bot will most likely have won on 2027-12-31 (2026-12-24)
Rules, worlds and test committed before the draws (`outlook.py`); no strategy, no choice. Every line: `tables/outlook.json`; the reverse: `tables/reverse.json`.

## In plain words
**As it runs today, with 538 USD, the bot will most likely have won 45 to 170 USD by the end of 2027. With 10,000 USD: 850 to 3,200. With 100,000: 5,600 to 28,000.** Which end depends on which years come back, and nobody can tell today. The million is out of reach: none of 20,000 draws reaches it from any of these starts, in any world, at a size with a bearable fall.

Three worlds, each possible, not averaged:
- **Like 2022 to 2026**: good and weak years together.
- **Half of that**: what a first unseen year usually leaves of a past result (finding 33).
- **Like 2025 and 2026**: the weak years go on.

## 1. Won by 2027-12-31, USD (one order at a time, as the bot does)
In each cell: **the middle result** (1 in 10 worst; 1 in 10 best).
| Start | Like 2022-26 | Half of it | Like 2025-26 |
|---|---|---|---|
| **At today's size** | | | |
| 538 | **171** (31; 378) | **72** (-49; 249) | **46** (-33; 158) |
| 10,000 | **3,185** (575; 7,019) | **1,336** (-909; 4,635) | **849** (-609; 2,928) |
| 50,000 | **14,711** (1,980; 33,376) | **5,697** (-5,265; 21,769) | **3,322** (-3,794; 13,479) |
| 100,000 | **28,126** (2,918; 65,049) | **10,278** (-11,427; 42,100) | **5,576** (-8,515; 25,686) |
| 538, then 500 a month (6,538 put in) | **1,141** (152; 2,594) | **486** (-403; 1,789) | **305** (-276; 1,159) |
| 538, then 2,000 a month (24,538 put in) | **3,981** (436; 9,208) | **1,669** (-1,533; 6,386) | **1,037** (-1,060; 4,145) |
| Ends with less than put in, of 100 (from 538; from 100,000) | 5; 7 | 24; 29 | 25; 33 |
| Worst fall on the way: middle; 1 in 10 worst | 9; 14 % | 13; 19 % | 10; 14 % |

5,000 USD: half of the 10,000 line. Money added is not a gain: it is not in these figures.

## 2. What a larger size does (10,000 USD)
| Size, times today's | Like 2022-26 | Half of it | Like 2025-26 | Worst fall, middle | Loses half on the way, of 100 |
|---|---|---|---|---|---|
| today's (1) | 3,185 | 1,336 | 849 | 9 to 13 % | 0 |
| a 20 % worst fall (1.6) | 5,291 | 2,035 | 1,250 | 15 to 20 % | 0 |
| half of the fastest (5.1) | 17,268 | 3,031 | 971 | 44 to 56 % | 7; 29; 15 |
| the fastest (10.2) | 18,576 | **-2,469** | **-3,694** | 75 to 87 % | 44; 73; 72 |

Up to 1.6 times today's size, more size is more gain for a deeper fall. Beyond, the gain hangs on the good world alone: in the two others the "fastest" size loses money. The live bot stops itself after a 40 % fall: at half of the fastest size that happens 62 to 89 times in 100.

## Which start wins 1,000,000 USD, 1 chance in 2?
| | Like 2022-26 | Half of it | Like 2025-26 |
|---|---|---|---|
| One order at a time | none | none | none |
| In 6 parts, the book refilling between them (assumed, never tried) | about 7 million (20 % fall), 8.6 million (today's size) | none | none |

"None" up to 100 million: a larger account pays more to trade than it gains. Under 100,000 USD the chance of the million is 0 in 20,000.

## Beside
- A mix by kind of year (4 weak years of 9): close to "like 2022-26": 175 USD from 538, 3,247 from 10,000, with a wider spread.
- Like 2018-21 (flattered: the strategies were chosen on those years): 426 from 538, 73,695 from 100,000. Even then the million is 0 in 20,000 at these sizes.
- Orders in 6 parts matter from 100,000 USD: at a 20 % fall, 52,549 against 43,435 (like 2022-26).

## Limits
- The days are v28's replay, brought to the live bot's swing (0.88 % a day, 2022 to 2026-08); the live bot is v8. Its strategies were confirmed on all these years, so "like 2022-26" is on the good side.
- "Half" halves the average gain, not the swings. Nobody knows which world comes; two of the last two years were the third one.
- Not counted: taxes, the dollar against the euro, falls inside a day, a stop at 40 %, orders too small to round at 538 USD, a change of the bot.
- The loss by size is finding 13's (15 samples of the books); above 3 million it is extended by finding 4's.
- Test: with no gain in the days, the average path ends at the start within its error and the middle one 3 to 6 % under it. A first version drew the record's ends too seldom (0.7 to 1.5 % too high): fixed, everything rerun; the figures moved by about 2 %.
