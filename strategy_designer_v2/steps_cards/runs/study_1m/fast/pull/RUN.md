# Dig 18, pull: a standard remedy for a best-of-many record (asked by the design session, 25 December 05:20 Paris)
**Written before any figure.**
**Where an expected gain enters today's rules: only in who ENTERS, at one bar.** The weights are equal risk and read no return; the choice among those let in is the largest set of different bets and reads none either. Of the bars a strategy must pass at a date, one is put on its expected gain itself: step 6's "own yearly Sharpe above 0" (`06_profitability/helper/rule.yaml`, `sharpe_min`). The pull replaces the raw Sharpe by the pulled one there; the bar stays 0; nothing else changes.
Not used: "above holding" (a comparison on the same days), "above 0 with any window out" (steadiness), the box rule (t above -2: throws out what is shown to lose), step 5's yes (read on the whole record: the judge does not cut it).
**What follows from it:** the pull can only refuse. An hourly strategy is refused when its own record is too short or too noisy to stand against its kind's average. So the kind's average, failures in, decides.
Terms, mark, reading of the reason, and what is expected: head of `pull.py`.

## Names only (06:00 Paris): the pull refuses nobody, at any date
229 books, 24 dates; today's rule found again exactly what v28's replay without hindsight held, 24 dates of 24. With the pull: **the same strategies let in, the same held, the same weights, 24 dates of 24.** So there is no race: both portfolios are one.
| Kind | Ideas ever tried | Average Sharpe of the kind at the first and last dates | Spread between ideas |
|---|---|---|---|
| Hourly | 104 | -0.73, -0.57 | 1.2 rising to 2.3 |
| 4-hour | 42 | +0.73, +0.97 | 1.2 falling to 0.4 |
| Daily | 541 to 602 | +0.68, +0.77 | 0.8 falling to 0.2 |

**Why:** the hourly kind is bad on average, but its ideas differ so much from one another that a good record is believed: the usual formula hardly pulls. The lowest pulled Sharpe let in is +0.18 (from 1.19, September 2018). Three books in all, over the 24 dates, go from above 0 to under it; none was let in by the other rules.

## The completeness check found holes in the common records, before any gain was read
3,757 of 80,325 coin-windows asked for have no row and no reason that holds today ("the dates were not fetched", or a longer warm-up of that time). They sit in the hourly strategies. Of what v28's replay HELD:
| Missing, of 100 coin-windows | Hourly | 4-hour | Daily |
|---|---|---|---|
| 2018-21 | 28 | 8 | 3 |
| From 2022 | **43** | 14 | 2 |

The runs on the joined prices from 2022 (`joined/`) are whole: 10,725 asked, 1,357 without a row, all with a reason. The holes are in the spot records: what the choice of v28 and its honest figure read.
`fill.py` runs them now (proof: windows of a record run again, gap 0 in returns and positions, daily, 4-hour and hourly). No gain is read before `complete.py spot` passes.

## Why the common records have holes (06:15 Paris)
Over the 291 books that were v28's candidates or its judge's: 10,101 coin-windows missing of 127,882 (hourly 33 of 100, 4-hour 27, daily 4), all in records made on or before 2026-12-05; the 52 made since 2026-12-06 have none.
1. 9 coins (ALGO, ATOM, BCH, CRV, DOT, FIL, GRT, LDO, PEPE) got their hourly and 4-hour files on 2026-12-05 (`../../../DATA_HOURLY_9_COINS_RUN.md`); only v8's 4 short-bar records were made again then.
2. The short-bar files of most other coins stopped at 2025-12-31 then: their 2026 windows were never run.
3. Before 2026-12-04 a longer warm-up was asked (topic 62): young coins lost their first window (the daily holes).

New records are whole. **What is not mended: nothing makes an old record again, nor tells it is incomplete, when data are added or the rule changes.**

## The reason, years to 2024 alone (read 08:30 Paris, before 2025-26 was opened)
Holes filled (3,757 of 3,757, none failed); `complete.py spot`: 80,325 asked, 0 holes. One vote a window, 19 windows.
| Held by v28's replay, to 2024 | Sharpe before being picked | What the pull announces | Sharpe in the next 4 months (error) | Less the daily ones |
|---|---|---|---|---|
| Daily | 1.19 | 0.92 | 0.83 (0.22) | |
| 4-hour | 1.61 | 1.44 | 1.16 (0.41) | +0.33 (1.0 error) |
| Hourly | 1.10 | 0.92 | 0.60 (0.28) | -0.23 (0.9 error) |

To 2024 nothing shows that the hourly ones fall more: they lose 0.50 of their record, the daily 0.36, and the gap is under its error. All those let in, held or not: the same (-0.23, 0.7 error). Their record before being picked was no better than the daily ones' (expected: 1.5 against 1.0; wrong).
