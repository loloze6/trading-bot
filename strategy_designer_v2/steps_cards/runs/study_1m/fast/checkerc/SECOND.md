# Second draw (80 ideas from a brief): my check, written before their figures were opened (2026-12-25)
Plan `SECOND_PLAN.md`; code `second_origin.py`, `second_check.py`, `second_links.py`, `second_attack.py`, `second_side.py`; tables `second_check.csv`, `second_links.csv`, `second_level.csv`. The last two programs were written after my first print: what they give is post hoc.

**Books.** 80 of 80 come from a brief, 80 different briefs, other names included (one `source:` line, a TradingView script). 61 usable; the 19 others have under 30 case days. My own 20 rebuilt from the chart files (999,284 coin-days) and the 15 after 2021: same t to 0.00001.

**The question.** A against the later net Sharpe: **0.35, error 0.13, 2.66 errors: over the 2.6 mark, by a hair.** With 500 draws the error moves from 0.119 to 0.136 by luck alone, and 4 times in 40 the same link falls under the mark.
**Cost and long out: 0.47, 3.9 errors** (net long out: 0.43, 3.7). So by the rule written before: "the t says something on ideas from a brief".

| attack | link |
|---|---|
| A shuffled among books | a link this high 4 times in 1,000 |
| no skill, market and costs kept, same months for all | 3 times in 1,000 |
| market taken out of the later days | 0.40, 3.2 errors |
| before costs | 0.49 |
| one book left out, each in turn | 0.32 to 0.41 |
| all 78 books with both figures, no 30-day rule | 0.31 |
| families and months drawn again together | error 0.18: 2.0 errors |
| each year alone | -0.06, +0.06, +0.11, +0.07, +0.11: none seen |
| values instead of ranks | 0.05 (hourly books that lose 1.4 to 3.3 net); before costs 0.44 |
| books with 90 case days or more (41) / 180 (19) | 0.25 / -0.06 |

**Why it is believable all the same (post hoc).** A to 2021 against A after 2021, same books: 0.54, error 0.09; 0.61 with cost and long out. By third of A the t after is -0.61, -0.08, +0.59. The later net Sharpe is a blurred reading of the same thing (costs, side).

**What it does not say.** It does not pay. By third of A, later net Sharpe -0.50, -0.37, -0.24 (gross -0.33, -0.13, +0.28). The 12 books with A of 1 or more: net -0.65, gross +0.20. It ranks; it does not find winners.

**Level (a root of a year, all books with the figure, error by families).**

| kind | books | to 2021 | after 2021 | later net Sharpe |
|---|---|---|---|---|
| from a brief | 94 | +0.02 ± 0.05 | +0.03 ± 0.04 | -0.32 ± 0.09 |
| pattern | 10 | +0.71 ± 0.12 | +0.51 ± 0.15 (months 0.22) | +0.38 ± 0.16 |
| child | 76 | +0.59 ± 0.05 | +0.36 ± 0.05 (months 0.12) | +0.09 ± 0.09 |

Ideas from a brief: nothing on average, before or after. Patterns and children: a level on both sides of 2021, but they were found on data that ran past 2021, so their "after" is not unseen.

**Not checked:** the 60 other books' files from the chart files; funding; the plan's t to the word; what an earlier campaign knew when the briefs were written.

**Against my own plan:** I expected 0.15, not seen. Wrong.

# After opening their figures (3d64e2c74c4; `second_compare.py`): HOLDS WITH CHANGES (the words, not the figures)
| | theirs | mine |
|---|---|---|
| A, the question | 0.35 (0.13), 2.7 errors | 0.35 (0.13), 2.66 |
| cost and long out | 0.41 (0.13), 3.0 | 0.41 (0.13), 3.1 with their "long" (share of what is held); 0.47, 3.9 with mine (share of all coin-days) |
| past Sharpe | 0.74 (0.20) | 0.74 (0.21) |
| the plan's own t | 0.11 (0.13) | 0.16 (0.13) by my reading of the plan, 0.20 (0.14) by the program's figure (56 books): not seen in any |
| level, 177 books with both | | same figures to 4 decimals, same kinds |

Book by book on the 61: A, B, average, slope, past Sharpe, cost, later net and gross equal to 4 decimals. The own t differs on 33 books (another reading of the plan's words).

**Changes asked**
1. "Seen" stays, by the rule. Add that it is seen on the larger of two errors; with both together it is 2.0 errors (2.2 once cost and long are out).
2. "It is not the t the plan reads" is more than was shown: A's link less the own t's is 0.18, error 0.12, by families alone. Say: not seen on the plan's t; the difference is not shown.
3. The level's errors draw families only. The later months are shared by all books: with months drawn again the error after 2021 is 0.12 for children (not 0.05) and 0.22 for patterns (not 0.15). Children 0.36 is still about 3 errors; patterns 0.51 is 2.3.
4. Worth adding (post hoc): A to 2021 against A after 2021 is 0.54 (0.09, families) on the same 61. The t persists; what it gains is eaten by costs.

Not read by me: what they wrote after the reading on the grown ideas (grown.py, held.py): seen in the same file, not checked.
