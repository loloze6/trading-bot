# EXPIRY_17 (2026-12-09): do v21's strategies weaken from 2022 in the same kind of market? (written before the measure)

**The operator (2026-12-09):** the assumption "ideas expire" must be confirmed before acting on it. No model call, no
backtest, nothing in `trading-bot/` changed: existing records only.

## Purpose
At the portfolio level (v21, `orchestration/portfolio_analysis/v21/periods.csv`), split by 4-month window and by whether
holding the coins rose or fell in the window:

| Market in the window | 2016-21 | 2022-26 |
|---|---|---|
| up (holding return > 0) | +12.8 % a window, Sharpe 3.2, 12 windows | +8.5 %, 2.2, 6 windows |
| down (holding return < 0) | +2.8 %, 0.9, 6 windows | -0.3 %, -0.1, 8 windows |

About 40 % of the drop comes from the mix (more down windows from 2022), about 60 % from weaker results in the same
kind of market. One question: **is that 60 % a weakening shared by most strategies (expiry), or chance?**

## The words
| Word | Meaning |
|---|---|
| A strategy | one of the 17 books of v21 (`orchestration/combine/portfolios/v21/portfolio.json`, field `books`) |
| Its daily return | its common record on the portfolio coins, read as the portfolio analysis reads it (`analyse_portfolio.book_coin_days`), then as "a portfolio of that strategy alone" (`analyse_portfolio.weighted`, weight 1): a day's return = the mean of its coins' returns that day (the coins with a return that day). Its whole record, not only v21's boxes for it |
| A window | a 4-month test window of `04_backtest/windows/research_2016.json`, by number (1 = 2016-01 ... 32 = 2026-05) |
| Before / from 2022 | windows 1 to 18 (first day before 2022-01-01) / windows 19 to 32 |
| The kind of window | up when v21's `periods.csv` `holding_return` > 0, down when < 0: one definition for every strategy (12 up and 6 down before, 6 up and 8 down from 2022) |
| A strategy's result in a group of windows | its **Sharpe** on its daily returns pooled over those windows (step 6's `sharpe`: mean / std x sqrt(365)), and its **mean return per window** (each window's daily returns chained, then averaged over the group's windows) |
| Lower from 2022 | its Sharpe from 2022 below its Sharpe before, in the same kind of window |
| Days in a position | days on which it held a position on at least one coin at the previous close, over the 32 windows |
| Idea kind | from its category's source of return (`common/idea_category.py`, read as the portfolio analysis reads it, `category_of`): trend (continuation), reversal, seasonality (calendar); a strategy with several sources is counted in each |

## What is measured (`runs/expiry_17/expiry_17.py`)
For each of the 17: Sharpe and mean return per window, before and from 2022, in up windows and in down windows; days in
a position; its source of return and information.
Then, separately for up windows and for down windows: the number of strategies lower from 2022, and a **sign test**
across the 17 (two-sided binomial, p = 1/2; a tie, equal Sharpe, is left out). The same counts per idea kind (counts
only, no further test).

## Expected outcomes, fixed before reading
| # | Outcome | Shown by | What it would mean |
|---|---|---|---|
| E1 | **A real weakening** | in a kind of market, most strategies lower from 2022, sign test p < 0.05, in both up and down windows | "ideas expire" is supported at the strategy level: worth acting on (e.g. a measure of a strategy's recent result in the selection) |
| E2 | **Chance** | changes go both ways, neither sign test significant (p >= 0.05) | the portfolio's 60 % is not a shared weakening; no action on expiry; the few windows (2018 one episode) explain it as well |
| E3 | **Mixed** | one kind significant, the other not (e.g. weakening in down markets only) | expiry is supported only in that kind of market; the next question is why there (e.g. which idea kind carries it) |

## Limits, said before
- **"From 2022" is not out of sample.** The 17 were selected using all 32 windows, 2022-26 included: a strategy that
  weakened a lot from 2022 is less likely to be in v21. This biases the test toward E2 (against finding expiry).
- **Before 2022 only 9 coins have data**; from 2022 more coins enter. "Before" and "from 2022" differ in the coins, not
  only in the time. Not separated here.
- The kind of window is the portfolio's holding return, not each strategy's own coins.
- Pooled Sharpe over few windows (6 down windows before) is noisy; the sign test counts directions, not sizes.

## Reading
(to be written after the measure)
