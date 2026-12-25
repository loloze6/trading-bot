# Check of the premium session's reading (twins_step5/later, commit b791a85ce7b): written before any figure of theirs or mine is seen (2026-12-25)
Read so far: CHECK.md (question, no figure), the programs draw.py, bets.py, make.py, and the parts of later.py and rule.py that say how a recorded book is loaded. NOT read: sample.json, sample.csv, RUN.md, reading.py, kept.md, later.md, any answer in made/*.json.

**Question:** for a book, does a measure taken on windows ended by 2021-12-31 rank its Sharpe net of costs from 2022-01-01 to 2026-08-31? Measures: A, B, average, slope (no grid), the plan's own t, the past Sharpe. Books: 100 drawn at random among 1,705, plus the recorded books, one a twin group and horizon; weights 1,705 / drawn usable, and 1.

**Rebuilt with my own code** (`later_check.py`): the book's day from the chart files (recorded) and, for my 15 drawn books, from the chart files too, against made/*.days; A and B from the chart files (recorded, my 15) against made/*.bets; costs; the link (weighted ranks); both errors, 2,000 draws each.

**Then, to break it**
1. drawn books alone, no weight; recorded alone.
2. Two names, one book: books whose later days move together above 0.95 counted once.
3. The market: every book also held to the plain average of the 25 coins; the part of its days that market does not explain, before and after. If a link comes only from being long, it goes there.
4. Other dates for the past Sharpe (end of 2022, 2023, 2024): one date is one draw.
5. Before costs on both sides; costs and share held long taken out of the ranks.
6. Later years one by one.
7. Families and months drawn again together (their error takes the larger of the two; the true one holds both).
8. "Confirmed at the end of 2021" against the other drawn books.

**Expected:** past Sharpe 0.3, A and B 0.15, average and slope 0.1, plan's own t 0.1, each with an error near 0.1: only the past Sharpe over 2 errors. Confirmed less the others: +0.1, error 0.2.

**Verdict rule:** a link HOLDS if mine is within half an error of theirs and on the same side of 2 errors; a conclusion is BROKEN if a rebuild, or one of 1 to 7, puts it on the other side.

**Limit known before:** the ideas were written by a workflow that had seen the years after 2021; this is a sample of books, not a test on unseen days.
