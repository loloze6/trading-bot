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
(to be written when the 49 records exist)
