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

## 2025-26, the years the question was born from (read after the part above was committed)
| Held by v28's replay | Before being picked | Announced by the pull | Next 4 months, 2018 to 2026 (24 windows, error) | 2025-26 alone (5 windows) |
|---|---|---|---|---|
| Daily | 1.13 | 0.90 | 0.65 (0.19) | -0.02 (0.23) |
| 4-hour | 1.53 | 1.36 | 0.88 (0.35) | -0.19 (0.38) |
| Hourly | 1.05 | 0.91 | 0.34 (0.26) | -0.68 (0.51) |

Hourly less daily once picked: -0.14 (2018-21), -0.33 (2022-24), -0.66 (2025-26): under in the three periods, **-0.32 over all, 1.3 error: not shown.**

**The answer.** (1) The hourly ones did worse once picked in each period, but by less than the error: not proven. (2) The pull would not have foreseen it: it announced 0.91 for the hourly ones and 0.90 for the daily ones, the same. (3) Both kinds fell under what the pull announced (daily 0.65, hourly 0.34): their records before 2025 were good, and 2025-26 was poor for all three bars. A pull towards the kind's average corrects luck in one idea's record; it says nothing of a year that is poor for all.
**Why it cannot see it:** the average hourly idea is bad (-0.57) but the hourly ideas differ much (spread 2.3), so a good hourly record is believed almost whole.
**What today's rules would need, if this is to be mended (a proposal, untested):** not a pull on the entry. Entry asks only for more than 0, and all those let in pass by far. The place where an expected gain is absent is the weight.
Expected before reading: a past of 1.5 against 1.0 for the hourly ones (wrong: 1.05 and 1.13); hourly fall more (right in sign, not shown); the pull foresees a small part only (it foresees none).

## (a) The replay without hindsight on whole records (same strategies, same weights at each date)
Script `whole.py a`; the committed side equals `honest.daily.csv.gz` to 2e-10. "Own costs" = 9.5 bps x 0.82 and 2.37 bps a day held long (link with `bot_daily` 0.9998 to 2021; Sharpe 3.00 against its 2.95, the funding being flat here).
| | Engine's costs: committed, whole | Own costs: Sharpe | Own costs: bps a day |
|---|---|---|---|
| 2018-21 | 2.88, 2.84 | 3.00, 3.07 | 2.67, 2.88 |
| 2022-24 | 1.89, 1.76 | 2.25, 2.34 | 1.58, 1.79 |
| 2025-26 | **0.51, -0.09** | **0.94, 0.60** | 0.57, 0.41 |
| 2022-26 | 1.44, 1.15 | 1.82, **1.76** | 1.22, 1.30 |
| 2018-26 | 2.12, 1.94 | 2.37, 2.36 | 1.83, 1.96 |
| 2026 alone | 0.53, -0.73 | 0.99, 0.16 | 0.55, 0.10 |

Other years: `tables/whole_a.csv`. **The honest figure, for the same strategies and weights: 67.6 % a year at a 20 % worst fall becomes 36.5 %** (Sharpe 2.12 to 1.94). The size allowed falls from 9.2 to 5.6 because the worst fall is another one: April to October 2023 (2.4 % unscaled) becomes July 2025 to August 2026 (3.8 %), three quarters of it from the hourly strategies.
The change is all in the hourly part: the daily and 4-hour lines hardly move. The hourly ones trade 3.95 % of the account a day in 2025-26, not 1.91 %, and earn -1.5 bps a dollar, not +4.3.
A witness: the whole runs on the traded prices from 2022, made apart, give 1.76 too (`bot_daily`).
**An error of mine, mended before anything was sent:** the first own-cost lines read 3.79 to 2021; the coin's name was passed in the wrong form and the engine's cost added back was the dearest one.

### Which of our figures read the incomplete records (listed, not remade)
| Reads | Figures | How far off |
|---|---|---|
| The spot records in ALL periods | **B3** (117, 71, 15 bps a dollar traded, `fade/`) | B3 the most: on this replay, net a dollar, 2025-26 goes 9.6 to 5.1, 2018-21 47.4 to 45.3 |
| The replay to 2021 (`bot_positions_to_2021`, `bot_by_strategy_to_2021`, `bot_daily` before 2022) | the "to 2021" side of B5, B11, B12, B14, B15, B27, B29, B31, B32, B33 and of the C-facts that read the bot | small: Sharpe about +0.07, link 0.99; the hourly line 0.60 to 0.76 bps a day |
| The joined runs from 2022 | the "since 2022" side of the same | not touched |
| Each idea's own research record, on its own coins | D1, the ideas of B13 | not these holes; whether research records have holes of their own was not checked |
| Prices only | B16's price counts, B20 to B26 | not touched |

Sorted by which files the scripts name, not by remaking each: a figure may move less or more than the line says.

### From when, why, and does it still happen
Records made up to 2026-12-05 have the holes; the 52 made since have none. The causes are above. The workflow makes no new hole today, but **nothing remakes or flags an old record when price files are added or a rule changes.** That is the fault to mend in shared code, on the operator's word.

## How many common records are incomplete today (`stale.py`, 09:45 Paris)
**215 of the 291 common records of the register**: 180 of 246 daily, 12 of 18 four-hour, 23 of 27 hourly; 10,101 coin-windows of 127,882. All made up to 2026-12-05 13:00 UTC; of the 52 made since 2026-12-06, none.
| Cause | Coin-windows missing | Records touched |
|---|---|---|
| The hourly and 4-hour files of 9 coins came on 2026-12-05 | 5,267 | 35 |
| Short-bar files of other coins stopped at 2025-12-31 | 844 | 35 |
| The rest: longer warm-up asked before 2026-12-04, or a cause not named | 3,990 | 212 |

A record can have several causes. Price files or rules changed AFTER a record was made, giving other values in a window that is present, are not seen by this count.

## Test 3's joined records (v28 against v8): no hole of this kind, deduced (`test3_count.py`, 09:50 Paris)
The records are gone with the machine that made them on 22 and 23 December. On the price files of commit 913f56a4fdf (identical to those here), the engine's own rule for 42 strategies, 24 live coins, 32 windows:
| | Would run | Left out, valid reason | Refused for want of dates |
|---|---|---|---|
| 2016-21 | 5,306 | 12,838 (12,138: the coin's first 90 days) | **0** |
| 2022-26 | 13,540 | 572 | **0** |

**Test 3's records had no hole of this kind: deduced from the files, the records being gone.**
"Just before" that commit: the files added on 22 and 23 December only add rows from 2026 on, by their commit messages, so 2016-21 is the same. One thing cannot be excluded: the 2026 hours of XLM, UNI, LINK, SHIB and SOL came on 22 December between 13:10 and 13:52 Paris; a short-bar run on them made before that would lack 2026. A window the engine failed to run would not show here either.

**A deciding test's records, compact** (strategy, coin, day, return, position, share traded; the 42 strategies on 25 coins, spot, whole): 2.18 million rows, **13.7 MB** in gzip.
For the checker: `tables/held_filled.csv.gz` (19 held hourly and 4-hour strategies, windows held, 140,631 rows), names in `tables/held_names.csv`.

## v8's own final test (2-3 December, spot, 7 coins): its records are not whole either (`v8_final_count.py`, 10:40 Paris; no backtest, no gain read)
15 strategies, XLM, SOL, DASH, UNI, LINK, FET, SHIB, 32 windows. **163 of the 1,766 coin-windows today's rule asks for are absent (9 %), in 14 of the 15 strategies.**
| | Asked | Present | Absent, no reason that holds today |
|---|---|---|---|
| 2016-21 | 416 | 372 | 44 |
| 2022-26 | 1,350 | 1,231 | 119 |

| Cause, as its own `run.md` says | 2016-21 | 2022-26 |
|---|---|---|
| Longer warm-up asked then | 43 | 79 |
| "The dates were not fetched": hourly and 4-hour, 2026 (LINK, SHIB, SOL, UNI, XLM) | 0 | 40 |
| The engine stopped (XLM, 2018) | 1 | 0 |

By coin: LINK 33, SHIB 25, SOL 25, UNI 25, FET 23, XLM 17, DASH 15. So its hourly and 4-hour strategies had no 2026 on five of the seven coins. Whether the test's result moves is not known: running the missing ones is the design session's decision.

## (b) Today's rules on whole records, first part: who is chosen (25 December, 13:50 Paris; `whole.py b`, `tables/whole_b_who.csv`)
The same 283 candidates, the same rule to the date v28 was chosen; only the records change. Both choices solved to optimality.

| | Committed records | Whole records |
|---|---|---|
| Chosen | 36: v28 exactly, weights to 0.0000 (PASS) | **33: not v28** |
| Of these, in v28 | 36 | **24** (12 leave, 9 enter) |
| Daily / 4h / hourly, count | 25 / 3 / 8 | 24 / 2 / 7 |
| Daily / 4h / hourly, weight | 0.67 / 0.05 / 0.28 | 0.69 / 0.05 / 0.27 |
| Refused at the entry, of 283 | 57 | 61 |

- **Why 12 leave.** 10 are still admitted: they are the same bet as another candidate, and the largest set now holds that other one. 2 are no longer admitted, both hourly, shown to lose when the market falls calmly: `028-04 quiet-dip-in-uptrend-recovers` (t -3.3), `017-01 settlement-reversal-in-raised-volatility` (t -5.6).
- **Who enters:** 9, all admitted before too and left out as a duplicate. Several are near kin of one that leaves (weekend runs, falls concentrated in a day, Saturday moves).
- **What it says:** the choice among near copies turns on small differences in the records; the shape (number, bar, weight) hardly moves. The weights of the 24 kept move little (the largest: 0.038 to 0.047).
- None of the three candidates holding windows too many (`001-01`, `010-03`, `011-01 percent-weekend-fall-rebound`) is chosen.
- This other portfolio is not named and not proposed: it was chosen on these same years.
- **Limits:** step 5's "confirmed" and step 6 are those of the committed records.

**A fault of mine, mended:** the walk through the dates was started in the process that had just solved the choice; its three workers spun for an hour without finishing a date (easy ones: 51 candidates), and well past the solver's own limit of 900 s. Most likely the solver's threads do not survive the split into workers. Stopped, nothing read from it; the walk now runs in its own process (`whole.py walk`), where 12 dates took under two minutes. The choice above was finished before and is not touched.

## (b), second part: the honest figure of today's rules on whole records (25 December, 14:05 Paris; `whole.py walk`, `tables/whole_b.json`)
Every step of the walk made again on whole records: entry, choice, weights, on earlier windows only. **All 24 dates solved to optimality.** Engine's costs.

| At a 20 % worst fall | Committed | (a) same strategies and weights, whole records | (b) rules run again, whole records |
|---|---|---|---|
| **% a year, 2018-26** | **67.6** | 36.5 | **43.6** |
| Sharpe, 2018-26 | 2.12 | 1.94 | 1.96 |
| 2018-21 | 2.88 | 2.84 | 2.85 |
| 2022-24 | 1.89 | 1.76 | 1.71 |
| 2025-26 | 0.51 | -0.09 | -0.02 |
| Average day, bps, size 1 | 1.63 | 1.61 | 1.61 |
| Worst fall, % at size 1 | 2.36 | see (a) | 3.36 |

- **Choosing again on whole records gives back 7 of the 31 points lost, no more.** Sharpe less the committed: -0.16 (error 0.08) over all; -0.03 (0.11) to 2021, -0.18 (0.14) in 2022-24, -0.53 (0.22) in 2025-26.
- **Why 43.6 and not 67.6:** not the average day (1.61 against 1.63), but the worst fall, the same one in both (April to October 2023), 3.36 against 2.36 % at size 1; the size allowed falls from 9.2 to 6.5. A yearly figure "at a 20 % fall" hangs on one stretch of six months; Sharpe says it more calmly.
- The second deepest fall is the present one: from 22 July 2025, lowest 4 August 2026, not recovered on 31 August. The committed records do not have it among their three deepest.
- **What was held** changes little at each date: 18 of 19 to 23 of 31 strategies in common; 29.2 held on average (29.9).
- **By year, Sharpe, committed then whole:** 2018 2.70, 2.60; 2019 2.50, 2.68; 2020 3.35, 3.30; 2021 3.03, 2.79; 2022 1.40, 1.27; 2023 1.99, 1.28; 2024 2.47, 2.57; 2025 0.51, 0.20; 2026 0.53, -0.38.
- **Limits:** those of the first part (steps 5 and 6 not made again).

**To come (`third.py`, written before its figures):** the table of finding 74 for the 33, beside v8 and v28, on one footing.

## Test 2 of v28 on whole records: still CANDIDATE (25 December, 14:10 Paris; `tests.py t2`, `tables/test2_whole.json`)
Its own code, unchanged; the committed side gives the committed figures first (2.461, +1.397: PASS).

| | Committed | Whole | Passes |
|---|---|---|---|
| Sharpe | 2.46 | 2.38 | yes |
| Over holding | +1.40 | +1.31 | yes |
| Without its best window | 2.36 | 2.27 | yes |
| Yearly gain on worst fall | 2.91 | 2.08 | yes |
| % a year at a 20 % worst fall | 79 | 51 | (informative) |

The worst fall again: 3.53 against 2.41 % at size 1. Weights chosen on these same years: a level, not a promise. Not counted: the trades of the filled windows, so the count of trades a day (5.7) is a floor.

## The rule in force against the one before it, on whole records (25 December, 14:35 Paris; `whole.py rules`, `compare`, `tables/whole_rules.csv`)
Same 229 books, every date solved to optimality in the four walks. First check PASS: committed records give 67.6 % (2.12) and 39.4 % (1.57).

| | Committed: in force, before | Whole: in force, before | Difference of Sharpe, whole (error) |
|---|---|---|---|
| **% a year at a 20 % worst fall, engine's costs** | 67.6, 39.4 | **43.6, 29.3** | |
| the same, about our own costs | 100.9, 53.7 | 81.6, 48.7 | |
| **Sharpe, all years, engine's costs** | 2.12, 1.57 | **1.96, 1.46** | **+0.50 (0.17)** (committed +0.55 (0.15)) |
| 2018-21 | 2.88, 2.38 | 2.85, 2.38 | +0.47 (0.24) |
| 2022-24 | 1.89, 1.32 | 1.71, 1.20 | +0.51 (0.30) |
| 2025-26 | 0.51, -0.16 | -0.02, -0.61 | +0.59 (0.44) |
| Sharpe, all years, our own costs | 2.37, 1.75 | 2.35, 1.75 | +0.60 (0.17) |

- **The choice of the rule did not rest on the holes.** Its lead in Sharpe is nearly whole (+0.50 of +0.55), above 0 in the three periods, 2.9 errors over all. Both rules lose alike.
- By year (whole, engine's costs), 2018 to 2026: +2.03, +1.05, +0.27, -0.15, +0.84, +0.04, +0.59, +1.09, -0.13. A single year is 0.4 to 0.9 of error: none counts alone but 2018, 2019, 2025 at about 2 errors.
- In % a year the lead halves (28 points to 14): the worst fall again, not the days.
- **Against what I expected:** ahead to 2024 by less, right; perhaps behind in 2025-26, wrong; difference under 2 errors, wrong (2.9).
- **Limit:** both rules were written knowing these years. No rule is changed from this.

## Test 3 on whole records (v28 against v8): still BETTER, and all of the lead since 2022 is the year 2022 (25 December, 14:40 Paris; `tests.py days`, `t3`, `tables/test3_whole.json`)
The test's own steps, 24 coins, 42 strategies, 18,842 of the 18,846 coin-windows asked (4 missing: XLM, window 8).

| Lead of v28, points a year (logs) | Lead | What luck explains (one error) | Answer |
|---|---|---|---|
| Committed, 2016-26 | +9.5 | 3.2 | BETTER |
| **Whole, 2016-26** | **+7.4** | 3.1 | **BETTER** |
| of it 2016-21 | +8.6 | 4.2 | |
| of it 2022-26 (committed +7.1) | +5.9 | 4.6 | |
| **From 2022 only, sized again on those days** | **+5.3** | 4.8 | BETTER by a hair |
| 2023-26 | +0.7 | 5.3 | nothing |

By year since 2022: +24.8, -16.4, +9.0, +17.1, -10.8 (error 9 to 12 each). % a year: v28 59.5, v8 48.1; Sharpe 2.61, 2.15.
- **Does the lead hold without 2016-21?** The answer stays BETTER by the test's rule (above one error, and above 0 since 2022), at 1.1 errors. At two errors, what the checker asked in finding 74, it does not.
- At equal swing, euros a year on 1,000: 2022-26 +68 (47), 2023-26 +15 (54). Finding 74: +55 (52), +16 (61). **The two agree.**
- Test 3 and finding 74 do not contradict each other: the same lead, read with one error in one and two in the other.
- Expected "within a point a year": **wrong**, v28 lost 4 (63.6 to 59.5), v8 0.6. Cause not looked at: test 3's own runs are gone, only its totals are left.
- Known small faults: 242 coin-windows the rule does not ask for are inside (1 of them to 2021), of about 18,900.

## The 33 strategies chosen on whole records, beside v8 and v28 (`third.py`, `tables/third.csv`, `third.json`)
**Not named, not proposed: chosen on these same years, like the other two.** 19 of the bot's 24 coins, spot, each sized to a 20 % planned worst fall: a footing of its own, levels NOT to be set beside finding 74's. Euros a year on 1,000 (error).

| Every strategy's trade charged (too dear) | 2022-26 | 2022-24 | 2025-26 | 2022, 23, 24, 25, 26 | % a year, 2022-26 / 2025-26 | Worst fall |
|---|---|---|---|---|---|---|
| v8 | +268 (89) | +423 (121) | -12 (121) | 53, 603, 612, -23, 3 | +28.3 / -2.4 | 20.2 % |
| v28 | +318 (84) | +477 (110) | +30 (129) | 303, 417, 712, 113, -94 | +35.2 / +1.6 | 19.9 % |
| the 33 | +459 (119) | +673 (156) | +72 (178) | 432, 611, 975, 138, -27 | +53.1 / +4.8 | 19.7 % |

| One order a coin a day (too cheap) | 2022-26 | 2022-24 | 2025-26 | 2022, 23, 24, 25, 26 | % a year, 2022-26 / 2025-26 | Worst fall |
|---|---|---|---|---|---|---|
| v8 | +305 (95) | +474 (129) | +2 (129) | 73, 667, 680, -12, 23 | +32.9 / -1.1 | 20.6 % |
| v28 | +578 (123) | +804 (159) | +171 (189) | 536, 740, 1135, 289, -6 | +72.2 / +15.3 | 19.2 % |
| the 33 | +586 (132) | +820 (173) | +164 (197) | 535, 766, 1158, 222, 76 | +72.6 / +14.1 | 18.8 % |

- **The 33 are v28's twin:** link of the days 0.97; at equal swing +8 (22) with the dear costs, -25 (24) with the cheap ones. Which of the near copies is held does not matter.
- Its larger figure in the first table is size (1.40 against 1.00), given by one worst fall, not better days.
- On v8 at equal swing: +77 (53) to +117 (56), +24 (60) to +63 (64) without 2022: like v28's (+69 to +142; +15 to +87).
- The truth on costs is between the two tables: v28's hourly trips inside a day vanish in the second.
- As expected: link over 0.95, lead over v8 within an error of v28's.

# Close of dig 18: facts for the register
| Fact | Size and error | Years, coins | Why | Where it stops | What it can serve | File |
|---|---|---|---|---|---|---|
| **A pull towards the average of its kind would not have weighed the hourly strategies lower with reason** | refuses nobody at any date; hourly less daily, Sharpe of the next 4 months: -0.32, 1.3 errors; to 2024 alone -0.23, 0.9 | 2018-26, v28's replay | measured: the hourly promise breaks more (1.05 announced 0.91, then 0.34) but not beyond luck | if anywhere, in the weight, not the entry (untested) | no rule written | `pull/` |
| **215 of 291 common records had holes; the 52 made since 6 December none** | 10,101 of 127,882 windows | all | late price files, files stopped at 2025, a longer warm-up asked | remade since (finding 81) | an old record must be made again when data or a rule changes (topic 84) | `pull/tables/stale.csv` |
| **v28's honest figure on whole records: 36.5 % a year same choices, 43.6 % choosing again, against 67.6 %** | Sharpe 1.94 and 1.96 against 2.12; -0.16 (0.08); 2025-26 -0.53 (0.22) | 2018-26, engine's costs | measured: the average day is the same, the fall of 2023 is deeper by 4 tenths, so the size allowed is smaller | -0.03 (0.11) to 2021 | a level to expect; judge by Sharpe, a yearly figure at a 20 % fall hangs on one stretch | `pull/tables/whole_b.json` |
| **Which near copy is chosen turns on small differences in the records, and does not matter** | 24 of 36 kept, 9 new; link of the days 0.97, +8 (22) and -25 (24) euros a year on 1,000 | 2022-26, 19 coins | measured: 9 of the 12 that leave are out as copies of one that enters, 1 of one kept, 2 are refused | chosen on the same years | a new version that differs only by copies is not a new version | `pull/tables/third.csv` |
| **The rule in force beats the one before on whole records too** | Sharpe +0.50 (0.17), committed +0.55 (0.15) | 2018-26, 229 books | the why not looked at here | both written knowing the years; 2025-26 +0.59 (0.44) | the rule's choice did not rest on the holes | `pull/tables/whole_rules.csv` |
| **v28's lead over v8 since 2022 is the year 2022** | +5.9 points a year (4.6); 2023-26 +0.7 (5.3) | 24 coins | v28 made 31 % in 2022, v8 2 %; which strategies: not looked at | test 3 says BETTER at one error, not at two | a replacement of v8 has no proof since 2023 | `pull/tables/test3_whole.json` |

## Next question
**What did v28 hold in 2022 that v8 did not?** 2022 is a falling year and carries the whole lead. If a few strategies that earn when the market falls made it, v28 is an insurance and should be judged on falling months (2018 and 2022 together); if it is spread, it is luck of a year.
Not looked at: why test 3's v28 loses 4 points a year against its committed figure; steps 5 and 6 of the candidates on whole records; the pull applied to the weight.
