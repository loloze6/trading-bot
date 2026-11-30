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

## Reading
