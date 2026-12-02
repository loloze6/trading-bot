# The replay's paying books that step 5 did not confirm, on the common data

Date: night of 2026-12-01 to 12-02 (operator's go, 2026-12-01). Mechanical: backtests on the 25 portfolio coins, step 5
by each idea's own measure.py (`--measure`, no model call), step 6. Seven sessions, one shard each
(`runs/replay_followup/common_shard.py --shard i/7 --python VENV --keys common_keys_unconfirmed.json`); each record
packed in `runs/replay_followup/common_records/`, pushed on the session's branch. Nothing merged, nothing published.

## Purpose
The follow-up took only the 25 confirmed books of the replay to the common data. 49 other books pay on the days of
their regime and were not confirmed on their own run's coins: 35 inconclusive, 14 no effect. The operator's point:
inconclusive often means too few cases, not false. The common record (25 coins, 32 windows) about doubles the cases:
it is the fair test. Question: **how many of the 49 are confirmed and paying on the common data?**

## Expected outcomes (written before any record)
| # | Outcome | Shown by | What it would mean |
|---|---|---|---|
| U1 | Many hold | a third or more of the 35 inconclusive are confirmed and paying on the 25 coins | the verdict on few coins hid real strategies; more candidates of the regime in force |
| U2 | Few hold | under a tenth | the 25 were the right set |
| U3 | The control moves | several of the 14 "no effect" become confirmed | step 5's answer depends on the coins more than on the idea: to look at before trusting either |
Also read: by regime (the falling books failed step 6 on the 25 coins in the follow-up: do these too?).

## Reading
(2026-12-02; read on the branch `replay-unc-all`, all seven shards merged, from each book's
`orchestration/common_record/replay_<run>/<id>.json`, the own-coins verdict in `05_verification/replay_<run>/verdicts/<id>/result.json`
and the regime in `topics/57_review/regime_retest/order.json`)

**49 of 49 records exist, 0 failed** (49 packed records in `runs/replay_followup/common_records`). Shard 5 (7 books) ran
in a later session; the 7 change no count above: none of them is confirmed. No model call (step 5 by each idea's own measure.py).

**Outcome: U2 (few hold); not U3.**
| Own coins (fresh step 5) | Books | Step 5 on the 25 coins | Step 6 on the 25 coins | Confirmed and paying |
|---|---|---|---|---|
| inconclusive | 35 | 4 confirmed, 21 inconclusive, 10 no effect | 13 pay, 22 do not | **4** (11 %) |
| no effect (the control) | 14 | 0 confirmed, 3 inconclusive, 11 no effect | 3 pay, 11 do not | **0** |

| Ideas naming | Books | Confirmed | Paying | Both |
|---|---|---|---|---|
| choppy calm | 22 | 2 | 6 | 2 |
| falling agitated | 8 | 0 | 1 | 0 |
| calm | 6 | 0 | 4 | 0 |
| rising | 3 | 2 | 3 | 2 |
| choppy; choppy agitated; falling; falling calm; rising agitated; rising calm | 10 | 0 | 2 | 0 |

**Confirmed and paying on the 25 coins (4):**
| Book | Regime | Sharpe | Calmar |
|---|---|---|---|
| night7_panic 038-01_rising-market-scaled-rally-continuation_1d | rising | 1.59 | 1.73 |
| night7_rangefail 033-03.b2_rising-market-range-top-continuation_1d | rising | 1.66 | 2.19 |
| night9_chopstretch 077-01.b1.b2.b1_choppy-calm-large-rises-carry_1d | choppy calm | 0.78 | 0.83 |
| night9_chopstretch 077-01.b1_swing-rise-carry-more-coins_1d | choppy calm | 0.78 | 0.83 |

The last two have identical figures: the same book twice, so 3 distinct books. 038-01 and 033-03.b2 are the two rising
ideas whose t stayed above 3 and read "inconclusive" on their own coins.

## Step back
- More coins did not turn the inconclusive into confirmed: 4 of 35 (11 %), and 10 of 35 became "no effect". Under a tenth
  was U2's line, a third U1's: the result is U2 by a little. The 25 were close to the right set; "too few cases" was not
  the main reason.
- The control behaves: none of the 14 "no effect" became confirmed. Step 5's answer follows the idea, not the coins.
- Most books do not pay on the 25 coins (33 of 49): as for the 25, paying on the days of a regime on the run's own
  coins does not carry to the common data, choppy calm first (6 of 22).
- The rising ideas hold again (3 of 3 pay, 2 confirmed): with the follow-up, 11 of 14 rising or rising calm books.
- The last 7 books (shard 5) added nothing: the four holders were all in the first 42.
- Not done: whether the 3 distinct new books enter the portfolio.
