# A18_BUILD (2026-11-30): step 6 judges a strategy on the days of its regime, and its proofs (written before the proofs)

**The operator (2026-11-30):** option A of topic 58 ("Rest is ok"; the number of a regime's periods always shown, no
"few" case). The designer's brief: build it on branch `a18-step6-regime-days`, the proofs below. No model call: the
proofs rerun step 4 (the engine) and read step 6; no loop, no night run; the final coins are not used.

## Purpose
One question: **does step 6 now read a strategy on the days of the regime its idea names, exactly, and leave unchanged
what it computed for an idea that names no regime?**

Why: the regime retest (`REGIME_RETEST_RUN.md`): 21 of the 28 books lost under the new rule fail Calmar alone, trading
half as often; a specialist idle outside its regime by design was marked down for it (topic 58).

## Method
Scripts in `runs/a18_build/`. Step 6 before the change: the helper as it was at `fda9ac7f091` (kept aside for the proof,
not committed); after: the helper on this branch.
1. **No regime named:** idea `night_013_run/013-05_longer-stall-bigger-breakout_1d` (6 coins, no final coin, 1d; its
   stored step 6 failed the 5 bps bar alone), step 4 rerun on its plan (fixed inputs), step 6 before and after on that
   one record (`read_books.py`), and the two `check.md`/`result.json` compared.
2. **The removed bar:** the stored step 6 results in git (`06_profitability/*/checks/*/result.json`), counted from their
   stored values: those that fail the 5 bps bar alone.
3. **A regime named:** the 15 books of `topics/57_review/regime_retest/element_check.json` (falling agitated), step 4
   rerun with the new regime built into their stored plan and config (`retest.py`'s `new_config`, called by
   `rerun_books.py`), step 6 before and after on each record (`read_books.py`).
4. **By hand:** on one of the 15 records, the coin-days in "falling agitated" recomputed from the record's bars and the
   coins' daily price files with `regime.coin_regime` directly (`hand_check.py`), against step 6's count.
Why this cannot leak: step 6 reads a finished record; each day's regime uses closes up to that day's close, from the
coin's own daily file with the history before the window; it only selects which finished daily returns are read.

## Expected outcomes
| # | Outcome | Shown by | What it would mean |
|---|---|---|---|
| N1 | No regime: nothing moves but what A18 names | the five measures' values and the informative ones identical; the differences: the mean daily return moved from the rule to the information, the two new lines (days of the regime 100 %, periods = coin-windows), the regime line, and the status where the 5 bps bar alone decided | additive for an idea with no regime |
| N2 | The removed bar | a count of stored results failing the 5 bps bar alone | how many stored statuses the rule of five would change |
| R1 | A regime named: the measures move toward the idea's quality | per book, Sharpe and Calmar on the regime's days against the calendar; the count of books that pay in each | a specialist is judged where its idea acts |
| H1 | The days are exact | 0 difference between step 6's coin-days and `regime.py`'s "falling agitated" coin-days | the selection is the rule's |
| F | Any of these fails | the count of differences | stop, fix the general rule, rerun |

## During the run
- The leave-one-window-out Sharpe crashed on a record with one window (pre-existing; reachable now when a regime leaves
  one window with days): with no other window it now reads an empty series, Sharpe 0.
- The 15 reruns took about 3 h (3 in parallel), not 8 minutes a book.

## Reading
(2026-11-30, about 15:20 Paris; `a18_build/books_read.json`; the records and checks compared are outside git, in the
session's work folder)

**Outcome: N1, N2, R1 and H1 held; no F.**

| Proof | Counts |
|---|---|
| Cards' tests | 270 passed (266 before; 4 new in step 6: a named regime reads only its days, the book's day is the mean of the coins in the regime, no regime reads every day, the regime read from the plan) |
| N1 no regime (013-05, rerun: 6 coins, 138 coin-windows, the same windows run as the stored record) | the five measures and the four informative measures: identical, to the last digit. Differences in `check.md`: the line `regime: none named: every day`; the mean daily return (62.60 bps) moved from the rule to the information; "Days in a position" said "of the days of the regime"; two new lines (days of the regime 100 %, periods 138); the record's path (the old helper ran from another folder). Status: profitable enough before and after: the 5 bps bar decided nothing on this record. (Its stored result, from an older engine and the definition before 2026-11-22, failed the 5 bps bar alone: 2.3 bps stored, 62.6 now.) |
| N2 the removed bar | 1,501 stored results; 12 fail the 5 bps bar alone (9 runs; 3 of them on 1h or 4h bars). Not rewritten |
| H1 by hand | 035-01: 16,922 coin-days, 1,649 in falling agitated by hand and by step 6, difference 0; the book's days 831 and 831, 0 differing. 064-01: 31,178 coin-days, 3,200 and 3,200, difference 0; the book's days 987 and 987, 0 differing |

**R1, the 15 books (falling agitated), calendar / days of the regime:**
| Book | Sharpe | Calmar | Trades per day | Days of the regime | Periods | Pays |
|---|---|---|---|---|---|---|
| 035-01 | 0.86 / 1.29 | 0.49 / 1.47 | 0.037 / 0.377 | 9.7 % | 55 | no / yes |
| 043-01 | 0.91 / 1.35 | 0.54 / 1.65 | 0.039 / 0.399 | 9.7 % | 55 | no / yes |
| 047-01 | 0.90 / 1.32 | 0.51 / 1.47 | 0.036 / 0.364 | 9.7 % | 55 | no / yes |
| 051-01 | 0.86 / 1.29 | 0.49 / 1.47 | 0.037 / 0.377 | 9.7 % | 55 | no / yes |
| 038-01 | 0.90 / 1.32 | 0.51 / 1.47 | 0.036 / 0.364 | 9.7 % | 55 | no / yes |
| 038-02 | 0.86 / 1.29 | 0.49 / 1.47 | 0.037 / 0.377 | 9.7 % | 55 | no / yes |
| 041-03 | 0.84 / 1.28 | 0.47 / 1.39 | 0.039 / 0.401 | 9.7 % | 55 | no / yes |
| 064-01 | 0.64 / 0.62 | 0.68 / 0.58 | 0.013 / 0.122 | 10.3 % | 112 | no / no |
| 058-02.b1.g1.b1.b1 | 0.35 / 0.38 | 0.21 / 0.20 | 0.089 / 0.871 | 10.3 % | 112 | no / no |
| 058-02.b1.g1.b1.b2.b2 | 0.74 / 0.93 | 0.46 / 0.82 | 0.040 / 0.389 | 10.3 % | 112 | no / no |
| 066-01 | 0.65 / 0.66 | 0.35 / 0.40 | 0.018 / 0.179 | 10.3 % | 112 | no / no |
| 066-02 | 0.76 / 1.15 | 0.39 / 1.09 | 0.033 / 0.321 | 10.3 % | 112 | no / yes |
| 058-01.g2.g1.d1.d2 | -0.99 / -1.71 | -0.13 / -0.49 | 0.011 / 0.115 | 9.7 % | 55 | no / no |
| 060-01.g1.d2.d1 | -0.15 / 0.38 | -0.05 / 0.30 | 0.014 / 0.146 | 9.7 % | 55 | no / no |
| 074-01.g1.d1 | -0.14 / 0.50 | -0.06 / 0.36 | 0.011 / 0.116 | 9.7 % | 55 | no / no |
**Pay: 0 of 15 on calendar days, 8 of 15 on the days of the regime.** The 8 failed Calmar alone on the calendar; they
pass every check on the regime's days. Of the 7 that still fail: 1 fails Sharpe minus holding's alone, 5 fail Sharpe
minus holding's and Calmar, 1 fails four checks (the book loses).

**Seen, not asked:**
- "Sharpe minus holding's" is not easy to pass in falling agitated (topic 58 expected it would be): it is lower on the
  regime's days than on the calendar for 13 of the 15 (holding's Sharpe on the days after a falling agitated close is
  less negative than over the calendar). 3 books fail it only on the regime's days (064-01, 058-02.b1.g1.b1.b2.b2, 066-01).
- Five books give the same numbers in pairs or triples (035-01 = 051-01 = 038-02; 047-01 = 038-01) with different
  configs: their trades are the same on these coins. Not investigated.
- Trades per day are about 10 times higher on the regime's days (the regime holds 10 % of the coin-days): the 0.01 bar
  is now far from deciding for a specialist.

**Untested:** a regime on other bar sizes (the step reads the daily regime; no 1h or 4h record with a regime was
read); ideas that name a trend alone or an agitation alone (only "falling agitated" was rerun; the unit tests cover
the selection, which is `regime.in_regime`); records whose plan is missing (they are read as naming no regime: the
check says "none named"); the portfolio was not rebuilt (topic 58's proof 3); the 466 ideas of the retest were not
rerun (topic 58's proof 2).

**Step back.** Step 6 now answers the specialist's question; on these 15 books the Calmar bar no longer decides alone.
What it changes elsewhere: more books pass step 6, so the portfolio does more of the sorting (topic 58, option A's
risk); stored step 6 results are not comparable with new ones without a rerun.
