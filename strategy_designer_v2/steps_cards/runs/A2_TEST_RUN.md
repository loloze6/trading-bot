# A2's test (2026-11-29): the portfolio with the real effects that fail Calmar alone, on the common records (written before the run)

**The operator (2026-11-29):** "Go" on the proper test after the first picture (`A2_PICTURE_RUN.md`); "split it more
if you can". No model call; engine time only.

## Purpose
One question: **on the 25 portfolio coins, is the portfolio better when confirmed strategies that fail step 6 on Calmar
alone may enter it?** Better means: more return at the risk the operator accepts (a worst fall of 20 %), without
losing in the falling years.

Why: the first picture, on each strategy's own research coins, gave Sharpe 2.10 for 1.92 and a worst fall of 6.1 % for
8.1 % (+60 % a year for +43 % at a 20 % fall). B15 showed effects look stronger on their own coins than on the 25: the
gain may shrink or vanish on the common records, the data the portfolio is really built on.

## Method
- **The books:** the 143 register books of kind `confirmed` whose step 6 check failed on `calmar_min` alone
  (`topics/57_review/a2/books.json`: 128 daily, 1 four-hour, 14 hourly).
- **Their common records** (step 9, `orchestration/common_record`, unchanged but for the new `--keys-file` option that
  names the books): each plan, config unchanged, on the 25 portfolio coins and the 32 research windows, with its step 5
  and step 6. Ten sessions, one list each (`books_1.json` to `books_10.json`, balanced by expected time).
- **The comparison** (written before the records exist): the portfolio built by the combine card's rules 1 to 5 on the
  common records (`update.py`'s `select` and `measure`, unchanged), twice: today's rule (the paying books: version
  v6's list), and A2's rule (the paying books and these 143). Read: strategies, Sharpe, yearly return, worst fall, the
  yearly return at a 20 % fall, each calendar year, who enters and who leaves; holding the same coins beside it.
- No record of a book that is not `paying` enters a portfolio version: `update.py` reads the paying books only.

## Expected outcomes
| # | Outcome | Shown by | What it would mean |
|---|---|---|---|
| P1 | A2 makes the portfolio better | with A2: the yearly return at a 20 % fall higher by at least a tenth (today +47.9 %), and none of 2022, 2025, 2026 lower by more than 2 points | propose A2's rule for the combine card (the operator decides), then a new version |
| P2 | A2 changes little | the yearly return at a 20 % fall within a tenth either way | keep today's rule: no reason to admit strategies that do not pay alone |
| P3 | A2 makes it worse | lower by more than a tenth, or a falling year lower by more than 2 points | A2 closed, with its reason |
Also read: how many of the 143 are still confirmed on the 25 coins, and how many pay there (B15: effects weaken on 25
coins).

## Reading
(after the run)
