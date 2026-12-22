# The path to live: an independent review (2026-12-21/22)

**What:** a review of the proposal `../common/path_to_live.md` and of its test `PATH_TO_LIVE_TEST_RUN.md`, by the next designer
session, asked by the outgoing one. Reading and measuring only: neither the card nor any code was changed, no version was
built, no missing backtest was run. v27 was taken through the card from the files before the test's results were read.
Figures of stages 3 and 4: `path_to_live_review/measure.py` (reruns from the repository in about a minute).
**The operator decides.**

## Verdict
The five stages and their order are right: the path would have stopped v27's fault before the choice. **Four things to correct
before it is adopted** (1 to 4 below), the first a contradiction in the card's own promise, the second a wrong error rate.

## Stage by stage
| Stage | Question clear? | Answers clear and complete? | Rule usable without a person? | v27's answer (mine) |
|---|---|---|---|---|
| 1. Entry | two questions in one (worth money; tradable); each check is separate, so it works | yes | yes, once "the live coins" is defined (point 3) | 36 strategies ENTER, 022-04 STAYS OUT |
| 2. Build | yes | **no**: a changed list gives NEW VERSION even when nothing held changes (point 4) | yes | v27 cannot be built; a new version |
| 3. Choice | yes | yes, with "missing backtests first" | yes; its error rate is not written (point 5) | no answer: 200 of 888 pairs missing |
| 4. Final test | yes | yes | yes, **but it rejects sound versions twice as often as written** (point 2) | +0.64 % against a bar of -0.20 %: CONFIRMED |
| 5. Go-live | yes | READY / REPAIR; **rule 2 contradicts it** (point 1) | yes | not run; memory below |
| The switch | yes | yes | the operator's | - |

## What is wrong or weak, by weight
1. **Stage 5 can still reopen the version.** Rule 1 says stage 5 "never sends a version back"; rule 2 says a portfolio fault
   found after stage 4 adds a check to stage 1 "and a new version starts again from there". That is v27's story again, now
   allowed by the card. No wording can forbid it (a fault never seen before can always appear). What can be done: ask stage 5's
   question about the *file* before the choice: **the bot loads the version and warms up on every live coin, right after stage 2**
   (no result read; 24 minutes measured for v27 without 022-04). It would have caught 022-04 without anyone thinking of the check. And say in rule 2
   that this restart exists, instead of promising that it does not.
2. **Stage 4's "1 in 10" is not a measure.** The bar is the worst 10 % of the version's own past, then checked on that same past:
   10 % by construction. That past was also used to choose its strategies. On the walk-forward record (each period played by a portfolio
   built before it, at the same daily swing), at 110 days:
   | Bar from | v27: sound rejected (from 2022) | v27: edge gone, caught | v8: sound rejected (from 2022) | v8: caught |
   |---|---|---|---|---|
   | its own record (the card) | **19 % (24 %)** | 52 % | **19 % (22 %)** | 49 % |
   | the walk-forward record (proposed) | 10 % (12 %) | 36 % | 10 % (8 %) | 36 % |
   The second bar does what the card says, and shows its price: it sees a dead version 1 time in 3, not 1 in 2. The file exists for each
   version (`honest.daily.csv.gz`). v27 passes both (+0.64 % against -0.20 % and -0.71 %). "It sharpens with time" holds for what it catches
   (365 days: 73 to 80 %), not for sound versions rejected. Limit: the walk-forward record still uses ideas written after reading all the years.
3. **A question is missing: which coins, with how much money?** Stages 1, 3 and 5 all depend on the live coins and the accepted
   fall, and no stage sets them. The history check moves with them (the youngest live coin). To add as an input of the path, decided
   by the operator before stage 1, not changed between stages 1 and 5.
4. **NEW VERSION when nothing changed.** 6 of the last 10 versions (v19 to v23, v27) hold exactly the strategies and weights of the one
   before. Under the card each would go through stages 3 to 5. NEW VERSION should mean: the strategies held or their weights differ.
5. **Stage 3's error rate is not written:** two versions truly equal are answered BETTER 35 % of the time. Acceptable, since a
   wrong switch between equals costs little (about 0.08 USD of fees and some positions waiting for a new signal), but to be written. And it is
   not "the change judge's rule, already in force": that judge reads years *not used to choose* the change; here 2022 to 2026 were.
6. **"Unused days" are already used.** v8, v24 and v27 were compared on them on 2026-12-21, and stage 4's rule was written
   knowing v27's result (its 25th percentile). For the next version the test is therefore not blind: to be said in its answer. Also not written: when a new
   research window is opened (the next would end 2026-12-31), these days become research days, and every version is TOO EARLY for 60 days.
7. **The size ignores five live coins.** Sizing reads the common records only; XLM, SOL, UNI, LINK and SHIB have none there and take
   the median factor. Once stage 3's backtests exist, the size should read them, or "for the same risk" is not exact.
8. **Details.** The history check should say *unbroken* history: a hole on Kraken stopped FET on 2026-12-06. The test's scripts cannot be rerun from
   the repository (`stage4_calibration.py` reads `h2h.pkl`, absent; `stage1_entry.py` holds a fixed path).

**Asked twice?** No question is. **Missing:** point 3, and the one the card names itself (is the live version still earning as expected?).

## The points checked in particular
| Point | The test | Mine | Reading |
|---|---|---|---|
| Stage 1 on the 290 candidates | 283 in, 7 out | **283 in, 7 out** | the same 4 for history (1,880 days) and 3 for data (the number of trades). The next longest is 962 days |
| The youngest live coin | INJ, 1,342 days, 23 of 24 coins read | **SHIB, since 2023-05-31: 1,300 days** on 2026-12-21 | the coin not read is the youngest; no answer changes |
| Missing backtests of v27 | 200 | **200** (140 on the five coins, 60 on the others) | my "about 140" was wrong: I had counted the five coins only |
| Can they all be made? | not said | not 022-04's 4 on AVAX, INJ, LDO, NEAR (their price history is under 1,880 days at the last research window, 2026-08-31); it leaves at stage 1 | the hourly and 4-hour files of the five coins stop on 2025-12-31: to fill first |
| Stage 3 on 19 coins | +65.4 % against +43.8 %; from 2022 +39.2 % against +23.9 % | the same | would be BETTER, with 60 holes left in v27 |
| Stage 4, edge gone caught at 110 days | v8 46 %, v27 50 % | 49 %, 52 % | the same (blocks of 10 days against 20) |
| Stage 4, sound versions rejected | 10 % (17 to 18 % from 2022) | **19 % (22 to 24 %)** | point 2 |
| Stage 5, 3 GB | proposed, not measured | the bot **1.46 GB** at its highest (36 strategies x 24 coins, 864 instances, the repository's hourly files as candles, a cloud container); warm-up 24 min on one core; the 00:00 cycle 17 s without Kraken's own delay | |

**On the 3 GB:** reasonable. The bot's 1.46 GB and v8's nightly check (0.92 GB, stage 5's rehearsal) make about 2.4 GB of the
host's 4 GB. **Not measured:** the nightly check with v27 on 24 coins, the two at the same time, and anything on the host itself; the rehearsal
gives them. On 2 coins the check answered 74 of 74 records identical (four cycles, spot prices).

## Recommendation
**Adopt the path after corrections 1 to 4**, points 5 to 8 written in the card at the same time; then apply it to the next version.
None needs a new mechanism: one check moved earlier, one file read instead of another, one input named, one definition.
