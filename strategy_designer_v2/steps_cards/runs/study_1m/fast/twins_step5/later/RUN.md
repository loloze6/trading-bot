# Does the stricter answer pick what goes on earning? (topic 88; 2026-12-25; read only)
Rules, groups, dates and expected figures were committed before the first run (`later.py`); `why.py` and `past.py` came after it, to explain.

**In short: on the books we have, NO, and these books cannot settle it. The stricter test picks nothing better than the plan's own; no t to date goes with what a book earns after. But the books were kept by a t on ALL years, and that alone turns such a link upside down. What does go with later gain is the book's own past Sharpe.**

## The reading: from the end of 2021 to 2026-08-31, 250 books, equal weight
STRICT = sized by the bet, the coins of a day as one, at 2 or more. OWN ONLY = the plan's own kind passes, STRICT does not. Later Sharpe, after the costs we measured (error: the larger of families and months).
| | books (families) | later Sharpe | before costs | 2022 | 2025 | 2026 |
|---|---|---|---|---|---|---|
| STRICT | 118 (51) | 0.44 (0.24) | 0.74 | -0.26 | -0.16 | 0.06 |
| OWN ONLY | 56 (38) | 0.45 (0.32) | 0.65 | -0.77 | -0.05 | 0.07 |
| NEITHER | 76 (44) | 0.58 (0.31) | 0.77 | -0.88 | 0.11 | -0.04 |
| **STRICT less OWN ONLY** | | **-0.01 (0.13)** | | | | |
- The other dates: -0.36 (0.15), -0.26 (0.17), -0.04 (0.20) from the ends of 2022, 2023, 2024. **IT PICKS: no**, by the mark (2 errors above 0 asked).
- Every plan's own record with a chart file (666 books, 130 of them refused, their own coins): STRICT less OWN ONLY -0.27 (0.23). Before costs the three groups are level (0.66, 0.54, 0.67): STRICT books trade more and pay more.
- In that sample the refused books later earned MORE than the confirmed (0.56 against 0.01, net). Why a refused plan has a chart file is not known: no conclusion.

## Rank link of each t to date with the later Sharpe (end 2021; error)
| | common records | own records |
|---|---|---|
| SIZED, days pooled | -0.15 (0.10) | -0.18 (0.11) |
| AVERAGE, days pooled | +0.09 (0.13) | -0.16 (0.12) |
| SLOPE, days pooled | -0.38 (0.09) | -0.20 (0.07) |
| the plan's own kind | -0.28 (0.10) | -0.25 (0.08) |
| SLOPE, days not pooled | -0.44 (0.09) | -0.20 (0.08) |
| **the book's own past Sharpe** | **+0.50 (0.20)** | **+0.48 (0.09)** |

## Why the links are under 0: the way the books were kept (why.py)
A book weak to 2021 had to be strong after, or its t on all years would not have passed. Made-up books, 32 of 100 kept as in our plans: where t really does go with what follows (+0.31 in all books), it shows as **-0.35 among the kept ones**; with no more than +0.10 in all, -0.51. So a link of -0.4 here is what a USEFUL t could look like. **This sample cannot say whether a t picks.** It can say two things: the days not pooled do worst everywhere, and the stricter test shows no advantage that beats the selection.

## The past Sharpe holds in spite of the same selection (past.py)
- Not the long side: at equal long share +0.53 (I had guessed it would fall to 0.2). Partly the costs, which last: before costs +0.36 (0.08) and +0.40 (0.05); daily books alone +0.29 and +0.35; one a family +0.57 and +0.50.
- Thirds by past net Sharpe, later net: 0.21, 0.50, 0.75 (common); -0.61, 0.49, 0.60 (own). The gain is in leaving the worst third.
- Its error by months is large (0.20): four and a half later years, one market. And D1 stands: a good record gives half of itself the next year. The ideas were written by people who knew these years.

## The names we hold (names.csv, six.py): SIZED, days pooled, all years
- **v8: none under 1.** Lowest 1.57 (heavy weekend falls, 1h) and 1.91 (calm choppy month); 13 of 15 at 2.0 or more. To the end of 2021 two were under 1: long-run-pause (0.13), calm choppy month (0.71).
- **v28: two of 36 under 1:** the late-evening fall rebound, 1h (0.46), and the flat-range breakout, 1d (0.82; it was 1.81 to 2021). 23 at 2 or more, 11 from 1.19 to 1.91.
- Both portfolios were chosen in December 2026 on windows to 2026-08-31: "to the date it was chosen" is all years. For information: no name enters or leaves.

## What would settle it
A sample NOT kept by its answer: 100 of the 2,125 plans drawn at random, refused ones in, run on the common coins and windows as `common_record.py` does (4 to 14 minutes each: about 10 hours of one machine, 3 of four). Then t to the end of 2021 against the years after, once. Until then nothing measured says that the stricter test would keep better books, only that it asks everybody the same question.

Limits: my program reads each plan's test in three kinds, not to the word; costs before 2022 taken as 2022's; funding left out; 5 of the 118, 56 and 76 books still have holes. Variants: 8 measures x 4 dates x 2 samples, one of them the reading.
