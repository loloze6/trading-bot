# A2's picture (2026-11-29): what the portfolio becomes when real effects that fail Calmar alone are admitted

**The operator (2026-11-29):** "Yes go" on preparing A2's numbers (next steps A2; direction agreed 2026-11-26:
"failing Calmar means low profit or deep falls, but combined the idea can be leveraged: keep them for the
combination"). No model call, no engine time.

## Purpose
One question: **if a confirmed strategy that fails step 6 on Calmar alone may enter the portfolio, what does the
portfolio become, on the whole record and in the falling years (2022, 2025, 2026)?**
The expected outcomes were not written before this picture (it was run as soon as asked): it is a first measure to
size the decision, not a test.

## Method (`topics/57_review/a2/a2_picture.py`)
- The register's 512 books, each on **its own research record** (the bot's backtest, its chart file) and its step 6
  check. The portfolio is built by the combine card's rules 1 to 5 (`combine.py`, `choose`, unchanged), three times:
  admitting the paying books only (the rule today); those and the confirmed books failing Calmar alone (A2); those
  and every confirmed book.
- **Why the research records and not the common records:** a confirmed book that does not pay has no common record
  (step 9 is made for candidates only). So each book is read on the coins and years of its own run: the three
  portfolios compare with each other; none is version v4 (11 strategies, Sharpe 1.91 on the common records).
- **Missing on this machine:** the research records of 35 paying books (`paying_rerun_run`; their chart files are not
  committed) and of 24 confirmed ones. All three portfolios lack them alike.

## Reading
(2026-11-29, about 07:50 Paris; `topics/57_review/a2/a2_picture.json`)

| Books | Number | Have a record here |
|---|---|---|
| Paying | 133 | 98 |
| Confirmed, failing Calmar alone | 143 | 141 |
| Confirmed, failing more than Calmar | 236 | 214 |

| Portfolio, on the same days (2018 to 2025, 2,898 days) | Strategies | Not paying alone | Sharpe | Yearly | Worst fall | Yearly at a 20 % fall |
|---|---|---|---|---|---|---|
| Paying only (the rule today) | 9 | 0 | 1.92 | +17.4 % | 8.1 % | +43 % |
| **With those failing Calmar alone (A2)** | 19 | 15 | **2.10** | +18.3 % | **6.1 %** | **+60 %** |
| With every confirmed strategy | 36 | 32 | 1.95 | +13.3 % | 5.8 % | +46 % |

| Year | Paying only | With A2 | With every confirmed |
|---|---|---|---|
| 2018 | +23.2 % | +18.4 % | +19.1 % |
| 2019 | +25.4 % | +32.2 % | +23.4 % |
| 2020 | +53.9 % | +48.1 % | +24.9 % |
| 2021 | +17.7 % | +23.4 % | +15.1 % |
| **2022** | **+3.4 %** | **+3.7 %** | +5.9 % |
| 2023 | +5.1 % | +3.7 % | +2.2 % |
| 2024 | +11.9 % | +20.1 % | +14.7 % |
| **2025** | **+5.9 %** | **+4.0 %** | +3.2 % |
(2016, 2017 and 2026 exist only in the two wider portfolios: +2.0, +6.4 and +0.6 % with A2.)

- **A2 makes the portfolio steadier, not richer in the falling years.** The same return for a shallower worst fall
  (6.1 % against 8.1 %), so more at the risk the operator accepts (+60 % a year against +43 % at a 20 % fall, before
  any cost of leverage). 2022 and 2025 do not move (+3.7 and +4.0 % against +3.4 and +5.9 %).
- **Admitting every confirmed strategy is worse than A2** (Sharpe 1.95, +46 %): Calmar alone is the right line.
- **The portfolio changes a lot:** 18 strategies enter (7 of them in the falling boxes, 5 short), 6 of today's 9
  leave (the rules keep one per family and drop related ones, in the order the books were made).
- **Limits:** each strategy is read on the coins of its own run (the old 6 coins for most), where B15 showed effects
  look stronger than on 25 coins; the gain may shrink on the common records. One measure, expected outcomes not
  written before.

**Step back: what one change would a practitioner make?** The direction the operator gave on 2026-11-26 is supported
by this first measure: A2 is worth its proper test. That test is the same portfolios on the **common records**: the
141 books failing Calmar alone need their common record (step 9: about 10 minutes each for a daily book, 24 to 30
engine hours in all, no model call), then `update.py` with A2's rule against today's, by year, and the worst fall.
All 141 are needed, not only the 18 that enter here: rules 3 and 4 choose among them on the common records.
