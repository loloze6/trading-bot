# Who earns when the market falls? (asked by the study session, 25 December 2026, 14:33 Paris)
Folder `fall_months/` and not `falls/`: that one is the dig on falls of hours. Only months, known when over: it describes, it never trades.

# Written before any gain is read
**Known before.** v28's whole lead on v8 since 2022 is the year 2022 (`pull/RUN.md`). `falling/pool/` (748 ideas, months under -5 %): a gain in past falling months finds a side, "sell", not a skill; those shorts give it back in the other months. So each reading here is made twice: as it is, and with the market taken out.

**Words**
- *Average coin of a month:* the 25 most traded of the 30 days before, dead ones in (`falling/pool/tables/months.csv`, made on 24 December, unchanged). *Falling month:* it loses more than 10 %. *Falling stretch:* falling months that follow each other; **one stretch, one vote**. *Other months:* all the rest.
- *Gain:* after our costs, coin by coin and year by year (`spread/by_coin.csv` of the study branch; to 2021 the coin's figure of 2022, a coin without one takes the dearest of that year; every strategy's trade charged), 2.37 bps a day on what is held long. Averaged over the coins of the day.
- *Equal swing:* each series divided by its own daily swing over the years read, shown at 1 % a day.
- *Market out:* the day's gain less b times the day's move of the average of the records' coins, b read on the same period.

**Looks**
1. **2022, v28 less v8** (24 live coins, test 3's days, equal swing over 2022-26): by strategy (held by both, by v28 alone, by v8 alone), side, coin; how many strategies and coins make half of the gap.
2. **Every stretch from 2018 to 2026-08:** v28 less v8, points a stretch; how many above 0; mean and error over stretches; the same without 2022; and in the other months. *Insurance* if it is above 0 in two thirds of the stretches or more AND the mean is 2 errors above 0, also without 2022. *Luck of a year* if without 2022 it is under one error. Between: not told.
3. **The 291 whole records.** Each one's gain a day in the falling stretches, over its own daily swing, to end 2021 and from 2022. *The link:* of ranks, strategy by strategy, between the two. Error: stretches drawn again together, early and late, and families of ideas drawn again (2,000). Two variants: as it is; market out (**this one decides**). It speaks if it is 2 errors above 0. Beside: how far each half agrees with itself (odd stretches against even), hence the largest link that could be seen, and the smallest true link this data could tell from 0.
   *The group:* to end 2021 alone, above 0 by 2 errors (by stretch, market out) in the falls, and not under 0 in the other months. What it does from 2022, in falls and in others, beside all 291.
4. **If the group has 3 strategies or more:** v8 with a quarter of its risk given to the group (equal swing each, 2022-26), at v8's own swing: 2022, 2025, 2026, each apart. One variant. Information; no portfolio is made.

**Variants counted:** 2 readings of the link, 1 group, 1 mix.
**Expected.** (1) spread: 5 strategies or more for half of the gap, mostly shorts and hourly ones. (2) not an insurance: above 0 in 55 to 65 of 100 stretches, under 2 errors; without 2022 nothing. (3) as it is +0.4 to +0.6, a matter of side; market out 0.0 to +0.2, not told. (4) the group gives under one error, and pays in 2022 what it loses in 2023-24.
**Limits known before.** The 291 were kept because they earned on ALL these years: every level is flattered, and keeping on the sum of two periods pushes a link between them down. v8 and v28 were chosen on them too. Five live coins have no record in look 3.
**Why this can't leak:** finished records and finished months, nothing after 2026-08-31; the group is chosen on days to 2021-12-31 only.

# What came (25 December, 14:38 Paris; `who.py`, `tables/who.json`; the days are test 3's own, link 0.99)
**Nobody earns in the falls and keeps it in the other months: of 291 strategies, 0 since 2022 (2 errors in falls, others above 0). v28 is no insurance, and nothing chosen on the falls to 2021 earns in the falls since. What the long strategies do in a falling market is hold less, not earn.**
24 falling stretches from 2018 to August 2026, 40 months of 104.

## 1. 2022: v28 +20.2 points, v8 +1.8 (1 % a day of swing each); gap +18.4, error 10.8
| Gap, points | |
|---|---|
| By who holds it | strategies in both, weighted otherwise +9.8; v28's own +9.1; v8's own -0.5 |
| By side | shorts +10.9; longs +8.9 (v8's lost 8, v28's made 1); not held at the open -1.5 |
| By bar | daily +8.3, hourly +11.3, 4-hour -1.2 |
| By month | the 7 falling months +10.1, the 5 others +8.3 |

- **Two strategies of 42 make half of it:** `026-04 heavy-weekend-falls-continue` (hourly, +5.2) and `134-01 sharpest-unrecovered-fall-continues` (daily, +4.8). Then `018-05 plunge-in-uptrend-rebounds` (+4.5: v8 lost 5.4 on it, v28 holds little) and `031-01 deeper-wide-day-fall-rebounds-more` (+3.7).
- 22 strategies of 42 have a gap above 0; 5 coins of 24 make half, 18 above 0.
- **It is 1.7 errors, and only half of it fell in falling months:** no trace of a protection there.

## 2. Every falling stretch: v28 less v8, equal swing
| | Stretches, above 0 | Points a stretch (error) |
|---|---|---|
| All, 2018-26 | 24, 14 | +1.2 (1.0) |
| **Without 2022** | 20, 12 | +1.1 (1.1) |
| 2018-21 | 10, 6 | +2.8 (1.4) |
| **2023-26** | 10, 6 | **-0.6 (1.7)** |
| Other months, a month | 64, 39 | +0.4 (0.4) |

**Not an insurance** (asked: two thirds and 2 errors; came 58 in 100 and 1.2). Nor "luck of a year" by the letter: without 2022 it is 1.0 error; the lead in falls was in 2018-21. In them v28 itself makes +1.4 (1.5) a stretch, v8 +0.3 (1.0): **both stand still in falls.** In the present ones (October 2025 to February 2026; June 2026) v28 lost 10.6 and 8.0 points, v8 10.8 and 0.5.

## 3. Does earning in the falls to 2021 pick those that earn in the falls since? (290 records read, 124 families)
| Link of ranks | As it is | **Market out (decides)** |
|---|---|---|
| Falls to 2021 with falls from 2022 | +0.78 (0.15) | **+0.01 (0.20)** |
| Odd stretches with even, inside each period | 0.59, 0.71 | 0.00, 0.16 |
| Falls to 2021 with the OTHER months from 2022 | -0.71 | -0.28 |

- **As it is, the link is strong and is only "how long is it".** A strategy's gain in falls goes with how much it holds long then (-0.77 to 2021, -0.93 since); the ones good in falls are those bad in the other months, as in `falling/pool/`.
- **Market out, nothing, and with little power:** a true link under about 0.4 could not be told from 0. But the strategies do not even agree with themselves from one stretch to the next inside a period (0.00, 0.16): what is left after the market is chance, or changes with each fall.
- **The group, as written** (market out, to 2021): 59 strategies of 41 families, where luck gives about 10 for the first condition. **It loses in the falls since 2022: -3.0 points a stretch (1.1), 2 above 0 of 14**; all 291: -4.0 (1.0). Market out it shows +2.8 (1.2), all 291 +1.9 (1.2).
- **Why so many pass market out, and yet lose:** longs hold in falls 0.36 (to 2021) and 0.49 (since) of the money they hold in other months. A strategy that stands aside "earns" once an average market is taken out. That is the measure, not a gain.
- **Counted after, as it is** (`after.py`, not written before, decides nothing): 11 strategies earned by 2 errors in the falls to 2021 and were not under 0 in the others. Since 2022, 4 of them earn again in falls at 2 errors, all shorts that sell a falling coin (`074-01.b1.d2`, three of `134-01`), **and all 4 lose in the other months.** Of the 5 longs, none earns in the falls.

## 4. A quarter of v8's risk to that group (information, one variant)
Link with v8 0.79. Mix less v8, points a year: 2022 -3.2 (3.6), 2025 +1.4 (3.4), 2026 +1.0 (1.8); all -1.5 (6.6). Sharpe 1.36 to 1.34. **Nothing.**

## Against what I expected
Right: shorts and hourly ones in 2022; no insurance; link as it is a matter of side; market out nothing. Wrong: half of the gap is 2 strategies, not 5 or more; the link as it is stronger than guessed (0.78); I had not seen that taking the market out rewards standing aside.
**Variants read:** the 2 links, 1 group, 1 mix written before; 1 count after.
**Limits:** the 291 were kept knowing all these years, which flatters levels and lowers a link; 14 stretches since 2022; costs to 2021 are those of 2022; looks 3 and 4 on 25 coins at spot prices, five live coins not in them. The error of one strategy's 2 errors rests on 10 to 14 stretches.

## Facts for the register
| Fact | Size and error | Years, coins | Why | Where it stops | What it can serve | File |
|---|---|---|---|---|---|---|
| **v28 is no insurance against falls** | less v8, equal swing: +1.2 points a stretch (1.0), 14 of 24; 2023-26 -0.6 (1.7) | 2018-26, 24 live coins | measured: both stand still in falls | 2018-21 +2.8 (1.4) | do not replace v8 for protection | `fall_months/` |
| **v28's 2022 is two strategies out of 42 for half, and half outside the falling months** | gap 18.4 points (10.8) | 2022 | measured | 1.7 errors | nothing to copy | `fall_months/tables/gap_2022.csv` |
| **None of the 291 strategies earns in falls and keeps it in the others** | 0 since 2022; 4 shorts earn in falls both before and since, all 4 lose the rest of the time | 2018-26, 25 coins | measured | 14 stretches | the pool holds no protection: it must be a new idea, or less money at risk | `fall_months/` |
| **A past gain in falls tells how long a strategy is, nothing else** | link +0.78 (0.15); market out +0.01 (0.20) | 290 records | measured: goes with what is held long, -0.93 | a link under 0.4 not seen | never choose on it | `fall_months/` |
| **Longs protect themselves by standing aside** | they hold in falls 0.36 to 0.49 of what they hold elsewhere | 265 longs | measured: their conditions ask for a rise | they still lose 4 points a stretch | the protection the bot has is its absence | `fall_months/tables/after.json` |

## Next question
**If the protection is absence, can there be more of it, in time?** The longs still lose 4 points a stretch while holding half. On which days of a stretch: the first (before anyone knows), or the attempts to buy inside it? If the attempts, a sign known then ("the last attempts lost") might spare some; if the first days, nothing can. By stretch, 14 since 2022, 10 before.
