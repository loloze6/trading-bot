# Check of finding 80: do 86 of 206 confirmed books miss t 2 when a day counts once? (2026-12-25)
Plan written first: `STEP5_DAYS_PLAN.md`. Own code: `step5_days.py`; every book: `step5_days.csv`. `rule.py` was opened after my first figures. Read only; nothing changed.

**In short: the COUNT holds (theirs 88 of 208; mine 75 to 111, by reading). Its DESCRIPTION is wrong: `rule.py` does not measure new bets. And the LIST of which books miss 2 cannot be used: the fixed grid decides too many of them.**

## 1. What rule.py measures
Not "new bets", but **every bar 0, h, 2h... of a window where the forecast is not 0**, one start of the grid only. With that definition my code gives their t back (largest gap 0.20, 208 books). I count 208 books, not 206 (one name per group; they also split by horizon): 120 reach 2 in both, 88 do not.

## 2. How many are under 2
| Question, the days always pooled | 208 confirmed | the 40 drawn | v8 (15) | v28 (36) |
|---|---|---|---|---|
| theirs | 88 | 16 | 2 of 13 | 12 of 32 |
| every bar with a forecast, no grid (A) | 75 | 12 | 4 | 11 |
| new bets, no grid (B) | 111 | 18 | 5 | 10 |
| new bets, simple errors by day of entry (my planned MAIN) | 80 | 12 | 3 | 9 |
| the position held, day by day, no horizon (C) | 96 | 13 | 2 | 9 |
| days NOT pooled (same cases as MAIN) | 27 | 3 | 0 | 4 |

A and B were added after the first print: each day's gain of all bets still open, so nothing is dropped and nothing overlaps. MAIN's errors ignore that bets of neighbouring days share days: its t is too high above one day of horizon (middle 0.26 to 0.58). For one-day horizons MAIN and B agree (1.29 and 1.29, middle).
- **By the words of the claim (new bets), it is B: 111 of 208, more than they say.**
- Under 2 in all four of mine: 58 books (52 of their 88). At 2 or more in all four: 77 (12 of their 88). **The other 73 depend on the reading.**
- Same side of 2 as theirs, reading A: 32 of the 40 drawn, 12 of 13 in v8, 24 of 32 in v28.
- Under 2 in all four: 1 of v8 (026-04 heavy weekend falls, also in v28) and 5 of v28 (that one, 058-03 calm rise, 122-02, 023-03.d1, 034-01.d1). They are not refuted: "not sure", and a portfolio does not need each book sure alone.
- **Not pooling multiplies t by 1.55** (middle; half the books between 1.34 and 2.22): their "1.5 to 2" holds.

## 3. What could make their t too low
| Doubt | Found |
|---|---|
| **the fixed grid** | **Yes, the one that matters.** Of 159 books with a horizon over one bar, **97 change side of 2 with the start of the grid alone.** For a 24-hour horizon it reads only 00:00: the late-evening book 016-03.g1.d2 has 51 cases of 6,189 bets, t 0.46 (mine 3.3 to 4.1); 018-02 has 63 of 4,550, t 0.30 (3.3 to 4.3). 20 books are 0.5 or more under all four of mine, 8 above |
| overlapping horizons | not in theirs (one grid); in MAIN yes, see above |
| drift taken out twice | no. The drift holds the bets' own moves: with the coin's other windows instead, 74 under 2 and not 80 |
| missing windows | no direction: 11 books made in full, t moves by -0.1 (A) and 0.0 (B) on average, up to 0.8 on one book |
| PEPE's rounded close | small: no t moves by more than 0.2, 3 books cross 2; without PEPE 82 and not 80 |

## 4. "139 plans do not pool the days" (read from words)
I read the program that computed the answer, for the 40 drawn.
| | the program pools | it does not |
|---|---|---|
| their words' reading: pools (18) | 15 | **3** (020-01.d2, 023-01...b2, 023-03...b1: the day is in the supporting check, the t is a plain slope's) |
| does not (22) | **1** (031-01.g1.g1.g1: "cases of one Friday summed") | 21 |

**True for 36 of 40.** 24 of the 40 do not pool, they say 22: 139 is about right, rather a little low (about 150 if the same errors hold everywhere).

## 5. Verdict and what it changes
- **HOLDS:** about 4 to 5 confirmed books in 10 miss t 2 once a day counts once. The rule written before (11 to 21 of the 40) is met by theirs, A, B, C and MAIN.
- **To correct in RUN.md and topic 88:** "new bets" (it is every bar with a forecast); and do not use `rule.csv` to say WHICH book fails.
- **The proposal's "once per cell of the horizon" should not be built:** it keeps the grid. A (or B) needs no grid: each day, the gain beyond the drift of the bets still open, all coins together, one figure per day.
- **A or B is a real choice for the operator:** 75 or 111 of 208 under 2. A asks whether the coin moves more than usual while the forecast stands; B whether it does after a new signal.

Limits: spot prices, no costs; records with holes for most; the 208 were chosen by being confirmed, so their t are flattered in every column; 11 full records only.
