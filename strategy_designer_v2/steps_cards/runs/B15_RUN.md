# B15 (2026-11-28): can a run's test confirm an effect that is real? (written before the run)

**The operator (2026-11-28):** "Go for all" (the handover), then "Go" on the sample of 30 and 3 sessions. No model
call; no research budget.

## Purpose
One question: **when an effect is confirmed on the 25 portfolio coins, how often does a run's test, on its 8 drawn
coins, confirm it?** And on 12 or 16 drawn coins?

Why: in the new data use 61 ideas were tested, 1 confirmed, 0 profitable (`PILOT_A4_RUN.md`, `NIGHT10_RUN.md`); in the
old one, nights 7 to 9, 157 of 477. Either the old confirmations leaned on their 6 coins, or 8 drawn coins are too few
to confirm what is real. Searching more before knowing which would spend budget on a test that may not be able to say
yes.

## Method (`topics/57_review/b15/b15.py`)
- **The sample:** 30 of the 108 strategies whose common record (25 coins) step 5 confirmed, drawn once by a fixed seed
  (`sample.json`: 22 daily, 3 four-hour, 5 hourly).
- **For each:** step 4 rerun on the 25 portfolio coins (the common record's own code; the bars were not committed),
  then step 5 with the strategy's own stored `measure.py` on:
  1. the 25 coins as the common record did (no direction check): must give the stored verdict again, or the
     difference is explained (the proof that the rerun is the same record; known: records made before A12 hold about
     3 windows per early coin that the count now leaves out);
  2. the 25 coins as a run does (the direction check on the check half);
  3. 40 draws of 8 coins, 40 of 12, 40 of 16, by the research draw's rule among the 19 drawable coins (seeds
     `b15_draw_001` to `040`, the same draws for every strategy), each as a run does.
- **Read:** per strategy, the share of draws that confirm, at each size; over the sample, the mean share. Also why a
  draw fails: the t under 2, or the direction check.
- Three sessions (Sonnet), 10 strategies each, each on its own branch; results are one small file per strategy.

## Expected outcomes
| # | Outcome | Shown by | What it would mean |
|---|---|---|---|
| T1 | The test on 8 coins sees real effects | most strategies confirmed on most draws of 8 (mean share at or above 70 %) | 8 coins are enough: the new search found nothing because its ideas had no effect, not because of the test |
| T2 | The test on 8 coins misses real effects, more coins repair it | mean share on 8 clearly under 50 %, rising with 12 and 16 | a rule on the number of coins per run, proposed to the operator with its engine cost |
| T3 | The test misses them at every size | low shares at 8, 12 and 16 (the 19 drawable coins differ from the 25, or the direction check stops them) | the cause is not the number of coins: read which check fails |
| T4 | The measurement itself fails | the 25-coin rerun does not give the stored verdict for unexplained reasons | fix the tool before reading anything |
A limit known before the run: these 108 were confirmed on the 25 coins, of which a draw's coins are a part, and most
were first found on the old 6 research coins; the shares say what the test sees of effects already selected this way,
not of new ideas.

## During the run
- About 12:15 Paris: two defects of the tool, found by shard 1 on its second strategy and fixed (no result affected):
  17 of the 30 stored records have no `measure` field (made before it existed: their own run's `measure.py`, as
  `common_record` does); the result folder was named `results/`, which git ignores here (now `draws/`). The three
  shards stop, pull and resume (a finished step 4 is not run again).
- An hourly strategy runs on the coins that have an hourly file (19 of our coins): as in its stored record.

## Reading
(2026-11-28, about 14:50 Paris; `topics/57_review/b15/read.py` on the 30 files of `draws/`, its table in `reading.csv`)

**Outcome: T1, with a part of T2.** A test on 8 drawn coins confirms a real effect on 3 draws of 4; it is not what
explains "1 confirmed of 61".

The run: three sessions, 3 to 4 hours each (10:50 to about 14:40 Paris); 30 strategies, 3,600 draws, none without a
verdict. **29 of the 30 are confirmed again on the 25 coins** (and all 29 also as a run does, with the direction check);
1 is not (013-01 rising-month: stored t 2.25 on 462 coin-windows, rerun t 1.88 on 457, the windows the count now
leaves out): it is shown apart, not in the shares. No T4.

**Share of draws that confirm (29 strategies, 40 draws each):**
| Strategies | Number | 8 coins | 12 coins | 16 coins |
|---|---|---|---|---|
| All | 29 | 75 % | 90 % | 98 % |
| Strong on the 25 coins (t at least 4) | 13 | 90 % | 99 % | 100 % |
| Weaker on the 25 coins (t from 2 to 4) | 16 | 62 % | 82 % | 96 % |
| Daily | 21 | 73 % | 88 % | 97 % |
| Four-hour and hourly | 8 | 79 % | 93 % | 99 % |
| Profitable enough (step 6) | 21 | 75 % | 93 % | 100 % |
Strategies confirmed on at least 32 of their 40 draws: 16 of 29 with 8 coins, 23 with 12, 27 with 16.

- **Why a draw fails:** the measure's t falls under 2 with fewer coins (the median t of a strategy on 8 coins is about
  two thirds of its t on 25). The direction check stops almost nothing: 3 draws of 1,160 at 8 coins.
- **The two weakest** (t 2.07 and 2.10 on the 25 coins) confirm on about half of the draws at every size, 16 coins
  included: at the limit, more coins do not help.
- **Against the search's result:** nights 7 to 9 confirmed 1 idea in 3. If the new search's 61 ideas held real effects
  at even half that rate (10), a test that sees 62 to 75 % of them would have confirmed 6 or 7. It confirmed 1. So
  the ideas of the pilot and of night 10 mostly had no effect on these coins: the boxes (falling markets, shorts), not
  the number of coins.
- **The limit said before the run stands:** these 29 are mostly long strategies in rising markets, found on the old 6
  coins and kept because the 25 coins confirmed them. The measure says the test sees such effects; it does not say an
  effect exists in the falling boxes.

**Step back: what one change would a practitioner make?** The test is not blind, so the next search should change
where it looks, not only how many coins it uses. On the coins: 12 in place of 8 lifts the weaker effects, the kind a
new search finds first, from 62 % to 82 % of draws, for one and a half times the engine time and no model cost.
**Proposed to the operator: 12 coins per run** (`common/data_use.md`, 1.2; `coins.RESEARCH_SIZE`); 16 gains little
more (96 %) for twice the time. The operator decides.

## After the reading: could another change explain the low success? (the operator's question, 2026-11-28)
B15 clears the test. The records answer most of the rest: **the candidates of the recent nights are weak when measured
on the 25 coins, and they were each night's best.**

The 120 candidates with a common record and a box (`orchestration/combine/boxes.csv`, each in the box where it is most
present; t = step 5's statistic on the 25 coins):
| Night the candidate comes from | Candidates | Median t on 25 coins | Confirmed on 25 | In a falling or choppy box |
|---|---|---|---|---|
| 4 | 14 | 4.89 | 13 | 0 |
| 6 | 29 | 3.23 | 25 | 4 |
| 7 | 25 | 2.57 | 17 | 9 |
| 8 | 8 | 2.53 | 5 | 6 |
| 9 (its 11 records, all short in falling or choppy markets) | 11 | 1.6 to 2.2 by run | 5 | 11 |
| reruns and retests of earlier finds | 44 | 4.92 | 43 | 3 |

| Main box | Candidates | Median t | Confirmed on 25 | t of 4 or more | Pay on 25 coins |
|---|---|---|---|---|---|
| rising, long | 97 | 3.74 | 88 | 45 | 79 |
| falling, long | 16 | 2.39 | 9 | 4 | 1 |
| falling, short | 4 | 3.48 | 3 | 2 | 2 |
| choppy, long | 2 | 5.01 | 2 | 2 | 0 |
| rising, short | 1 | 4.76 | 1 | 1 | 0 |

- Nights 8 and 9 searched the same boxes as night 10 (falling calm, falling agitated, choppy) in the old data use and
  confirmed 1 idea in 3 there (night 9, falling calm short: 15 of 28). Measured on 25 coins, the best of those finds
  stand at a t of about 2: at the limit. B15 shows what the test does with such an effect: confirmed on about half of
  the draws, at 8, 12 or 16 coins.
- So the fall from 1 in 3 to 1 in 39 is mostly this: **the old test confirmed on the 6 coins the analysts had also
  explored; the new test asks the effect on coins and years the analysts did not see.** In the falling and choppy
  boxes the effects found so far are weak at best. In rising markets, long, they are strong (97 candidates, 79 pay).
- **Not separated by any record:** whether the new way of producing ideas (the analysts read only the years before
  2022, 9 coins) also lowers the yield. A run on rising-market ground in the new data use would say; it is not needed
  to decide the next step, since rising-long is where the portfolio is already full.

**Step back, the designer's recommendation:** stop the night searches of the falling and choppy boxes with single-coin
daily price and volume ideas (about 250 ideas over nights 8 to 10 and the pilot; best result a t of about 2 on 25
coins). The portfolio's gap is the falling years (2022, 2025, 2026: it protects, it does not earn). A different source
is needed there, and it is measured before anything is built: first, with no model call and no engine change, whether
an effect **between coins** exists in the falling years on the 25 coins' daily files (the stronger coins of the last
weeks against the weaker ones); it earns without needing the market to rise. Noted as next steps B16.
