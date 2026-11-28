# B16 (2026-11-28): does an effect between coins exist in the falling years? (written before the measurement)

**The operator (2026-11-28):** "Go" on the measurement proposed after B15 (`B15_RUN.md`, after the reading). No model
call, no engine change, nothing built.

## Purpose
One question: **on the 25 portfolio coins, do the coins that rose most over the last weeks go on to do better than the
coins that rose least, and does that hold in the years the portfolio earns nothing (2022, 2025, 2026)?**

Why: about 250 single-coin ideas in falling and choppy markets gave nothing stronger than a t of about 2 on 25 coins.
A book that holds the stronger coins against the weaker ones does not need the market to rise. Before anyone builds
anything (the engine trades one coin at a time), measure whether the effect is there.

## The measure, fixed before any number is read (`topics/b16_review/between_coins.py`)
- **Coins and dates:** the portfolio group's daily files, the days of the research windows (`research_2016.json`);
  a coin counts from its 91st day. No final coin is read.
- **Each 7 days**, on the day's close: every usable coin's return over the last **28 days** (the main measure; also 7
  and 84 days, all three reported, none chosen afterwards). At least 6 usable coins, or the week is skipped.
- **The book:** half its capital long the top third (equal weight), half short the bottom third, held 7 days. Its
  weekly return = (mean return of the top third - mean return of the bottom third) / 2.
- **Costs:** each change of weight pays the venue's fee and the coin's slippage (`trading-bot/config/cost_model.json`,
  Kraken futures), on the weight changed.
- **Read:** by year and over the whole record: the weekly mean after costs, its t, the yearly return, the Sharpe; the
  two legs apart (top third minus all coins; all coins minus bottom third); holding all the coins beside it.
- **Why this cannot leak:** a week's ranking reads closes up to the decision day only; the return it earns starts at
  that close. Nothing later is read; no parameter is chosen on the result.
- **Limits known before:** weights are not rebalanced inside the week; a short costs funding, not counted; before 2018
  few coins exist (the number of coins per year is in the table); the check half (2022 on) is read here by the designer
  once, with one fixed definition, as B15 did.

## Expected outcomes (main measure: 28 days)
| # | Outcome | Shown by |
|---|---|---|
| M1 | The effect exists and holds in the falling years | whole record: t of the weekly mean after costs at least 2; and a positive return in at least 2 of 2022, 2025, 2026 |
| M2 | It exists, but not where the portfolio needs it | t at least 2 overall; positive in at most 1 of the three years |
| M3 | The opposite effect: the weaker coins catch up | t at most -2 |
| M4 | No effect | t between -2 and 2 |
Also read: whether the gain comes from the long leg or the short leg (the short leg needs perpetuals and funding).

## Reading
(after the measurement)
