# Check of the random sample's reading (twins_step5/later, commit b791a85ce7b), 2026-12-25
**HOLDS.** Plan first (`LATER_PLAN.md`, 6324e3b38d3), my figures committed (a07a35425b6) before theirs were opened. Programs: `later_build.py`, `later_check.py`, `later_links.py`, `later_years.py`, `later_compare.py`.

**Rebuilt.** My 15 drawn books from their chart files: 780,490 coin-days, no difference. The other 85 drawn: their days and bets files taken as given. Recorded: A, B, average, slope from the chart files. Same 336 books (86 + 250); A, B, average, slope, past Sharpe, later Sharpe equal book by book to 4 decimals.

| Link with the later net Sharpe, every book | theirs | mine | in errors (mine) |
|---|---|---|---|
| A | 0.24 (0.10) | 0.24 (0.10) | 2.3 |
| B | 0.23 (0.10) | 0.23 (0.10) | 2.3 |
| average | 0.21 (0.10) | 0.21 (0.10) | 2.1 |
| slope | 0.20 (0.12) | 0.20 (0.13) | 1.5 |
| plan's own t | 0.15 (0.09) | 0.20 (0.09), days always pooled | 2.2 |
| past Sharpe | 0.59 (0.22) | 0.59 (0.23) | 2.6 |
| confirmed at the end of 2021 less the others | -0.29 (0.29) | -0.29 (0.28) | 1.0 |

**My error, corrected after opening theirs:** four parts of whole/days name coins "AAVE", the others "AAVEUSD"; my cost lookup missed them, 63 recorded books had a wrong Sharpe (by up to 0.6), links moved by 0.01 or less. The committed a07a35425b6 holds the wrong ones; the files here the right ones.

## What I would change in the words
1. **"SEEN, just" is on the line.** 2.6 errors is the mark; 20 tries of the 500 month draws give 2.5 to 2.8. Families and months drawn together (error 0.24): 2.5. It should read "hinted to seen".
2. **The reason of the large error is measured: the market.** Raw link by later year: 2022 -0.37, 2023 +0.66, 2024 +0.61, 2025 0.00, 2026 +0.09. Books with a high past Sharpe were long; they rise and fall with the market.
3. **With the market taken out of the later days, the link is clear:** 0.58 (0.10), 5.9 errors; both errors together 0.13, 4.5. Same sign in all five years: 0.37, 0.38, 0.38, 0.22, 0.18. So "it is not the long side" is right, and this is the firmer form of it. (What the market explains is measured on the later days themselves: an explanation, not a rule one could have traded.)
4. **The plan's own t hangs on the pooling of days:** 0.15 as the words ask, 0.20 pooled: "too small to see" or "hinted" by that choice alone.

## Where the t's link sits (not in my plan, looked at after: a lead, not a result)
| | books (drawn) | A | B | past Sharpe |
|---|---|---|---|---|
| first ideas | 47 (21) | 0.78 (0.12) | 0.75 (0.12) | 0.73 (0.15) |
| ideas grown from another | 289 (65) | 0.06 (0.11) | 0.06 (0.12) | 0.54 (0.09) |

A's and B's hint comes from 21 drawn first ideas (alone: 0.81 and 0.77; none of 2,000 shuffles does as well). The 26 recorded first ideas give 0.14 and 0.08. On ideas grown from another, the t says nothing here. To settle it: more first ideas drawn at random.

## Other attempts, nothing broken
- Same book under several names (later days together above 0.95) counted once, 84 dropped: A 0.23, B 0.21, past Sharpe 0.63.
- Drawn alone, no weight: 0.25, 0.22, 0.58. Before costs: 0.51. Cost and long side out: 0.52 to 0.57 by how "long" is counted.
- Drawn books by third of past Sharpe: later net Sharpe -0.49, 0.06, 0.40 on average.
- Other dates, past Sharpe to the end of 2022, 2023, 2024 against after: 0.70, 0.55, **0.07**. The last has 20 months only in a flat or falling market.

**Not checked:** the 85 other drawn books from their chart files; funding (left out on both sides); the plan's t to the word (0.86, 0.13). **Not removable:** the ideas were written with 2022 to 2026 known.

## How large a link appears with no skill (`later_noskill.py`, asked by the study session after the result; 5,000 draws)
Every book keeps its share of the market (as measured on its later days) and the market as it was; what is left earns 0 on average, its months drawn again, the same for all books, so books that resemble each other stay alike.

| Link | real | no skill: middle | 1 draw in 40 above | draws as high as the real one |
|---|---|---|---|---|
| A | 0.24 | 0.02 | 0.25 | 3.8 % |
| B | 0.23 | 0.02 | 0.23 | 2.3 % |
| past Sharpe | 0.59 | 0.12 | 0.44 | 0.06 % (3 of 5,000) |
| past Sharpe, market out | 0.58 | 0.00 | 0.40 | 0 of 5,000 |

- **Past Sharpe: the market and shared months do not make 0.59**, but they can make 0.4: a link of that size on one later period would prove nothing.
- **A and B: near the edge of what luck gives**, and two of six measures looked at: "hinted" is the most that can be said.
- With no luck at all in the rest, the market's share alone would rank the books at 0.67 with the past Sharpe: past winners were the long books. That part is small beside the luck of the rest, hence the 0.12.
- **Not sized: ideas written by someone who knew the later years.** It works like skill in both halves and nothing in these files separates the two; only days nobody had seen can.
