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
(2026-11-29, about 16:50 Paris; `topics/57_review/a2/a2_test.json`, `records.csv`; ten sessions, 2.3 to 3.5 hours
each, 28.8 engine hours, no refusal, no crash; the 143 common records made)

**Outcome: P3, A2 makes the portfolio worse. A2 is closed.**

| Portfolio on the common records (25 coins, 3,864 days) | Strategies | Sharpe | Yearly | Worst fall | Yearly at a 20 % fall |
|---|---|---|---|---|---|
| Today's rule (the paying books): version v6's numbers again | 11 | 1.91 | +21.0 % | 9.7 % | **+47.9 %** |
| A2's rule (those and the 143 failing Calmar alone) | 20 | 1.64 | +20.1 % | 14.3 % | **+29.5 %** |
| Holding the same coins | | 1.06 | +70.1 % | 91.7 % | |

| Falling year | Today's rule | A2's rule |
|---|---|---|
| 2022 | +6.7 % | +3.3 % |
| 2025 | -1.7 % | -3.3 % |
| 2026 | +0.8 % | -8.5 % |
(Other years: A2's rule is higher in 2019, 2020, 2021 and 2024, lower in 2016, 2017, 2018 and 2023; the json.)

- **The return at the accepted risk falls by more than a third** (+29.5 % for +47.9 %): the worst fall deepens from
  9.7 % to 14.3 % for the same yearly return. All three falling years are lower, 2026 by 9 points.
- **The first picture was the research coins' doing.** On each strategy's own coins A2 looked better (Sharpe 2.10 for
  1.92); on the 25 coins it is worse. The limit written in `A2_PICTURE_RUN.md` was the result.
- **The 143 on the 25 coins:** 110 still confirmed, 30 profitable enough, 26 both; 84 confirmed and not paying.
- **How the portfolio changed:** 17 of the 143 enter, 8 of today's 11 strategies leave: rules 3 and 4 keep one
  strategy per family and per related group, the earliest made, and the earlier strategy is often the one that does
  not pay. Not tested: A2 with the paying strategies kept first in those two rules (a rule chosen after seeing this
  result; it would need its own reason before being tried).

**Step back: what does it show, and what one change would a practitioner make?** A strategy that fails Calmar alone on
its own coins is, on 25 coins, mostly a strategy that does not pay (113 of 143), and admitting them costs the
portfolio its steadiness. Today's rule stands. What the test leaves as a finding of its own: **26 of the 143 are
confirmed and profitable on the 25 coins**, more than night 10 and night 11 found together; by today's rule they are
not candidates, because they did not pay in their own run. Whether a strategy that pays on its common record is a
candidate, whatever its own run said, is a different question from A2, and a cheaper one: the records exist.
