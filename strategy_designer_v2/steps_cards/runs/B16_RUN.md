# B16 (2026-11-28): does an effect between coins exist in the falling years? (written before the measurement)

**The operator (2026-11-28):** "Go" on the measurement proposed after B15 (`B15_RUN.md`, after the reading). No model
call, no engine change, nothing built.

## Purpose
One question: **on the 25 portfolio coins, do the coins that rose most over the last weeks go on to do better than the
coins that rose least, and does that hold in the years the portfolio earns nothing (2022, 2025, 2026)?**

Why: about 250 single-coin ideas in falling and choppy markets gave nothing stronger than a t of about 2 on 25 coins.
A book that holds the stronger coins against the weaker ones does not need the market to rise. Before anyone builds
anything (the engine trades one coin at a time), measure whether the effect is there.

## The measure, fixed before any number is read (`topics/57_review/b16/between_coins.py`)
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
(2026-11-28, about 15:30 Paris; `topics/57_review/b16/between_coins.csv`)

**Outcome: M4, no effect.** Ranked on the last 28 days, the book of stronger against weaker coins earns nothing: over
467 weeks its weekly mean after costs is -0.06 % (t -0.24); before costs it loses too. The two other lookbacks say the
same (7 days: t +0.01; 84 days: t +0.28).

| Year | Coins (median) | Book's return after costs, ranked on 28 days | Ranked on 7 days | Ranked on 84 days | Holding all the coins |
|---|---|---|---|---|---|
| 2018 | 7 | -51.8 % | -28.0 % | -68.8 % | -84 % |
| 2019 | 8 | +45.8 % | +5.2 % | +70.7 % | +13 % |
| 2020 | 11 | +26.5 % | +18.8 % | -10.3 % | +218 % |
| 2021 | 17 | -38.6 % | -44.7 % | +100.9 % | +447 % |
| **2022** | 19 | **-11.1 %** | +5.6 % | -24.8 % | -70 % |
| 2023 | 21 | +15.0 % | -16.3 % | +23.1 % | +112 % |
| 2024 | 23 | +1.2 % | +22.2 % | +35.2 % | +142 % |
| **2025** | 25 | **+31.3 %** | +22.2 % | +3.9 % | -42 % |
| **2026** (34 weeks) | 25 | **-7.7 %** | -5.7 % | -6.7 % | -24 % |
(2017: 16 weeks on 6 coins, -49 %; in the csv.)

- In the three falling years the portfolio needs: positive in 1 of 3 (2025), and no year's t reaches 2 at 28 days.
- Neither leg carries an effect: top third against all coins -0.10 % a week, all coins against the bottom third
  +0.18 % a week (28 days), both inside the noise.
- Costs are not the cause: the 28-day book loses 44.9 % before costs.
- Not measured: other horizons than a week's hold, rankings on anything but past return (volume, swings), funding.

**Step back: what does it show, and what one change would a practitioner make?** Two different sources now say the
same about the falling years: single-coin ideas (about 250 tested, a t of about 2 at best on 25 coins) and the
simplest between-coins book (no effect). What the records do show is that the portfolio already does the useful thing
there: it stays near zero (+6.7, -1.7, +0.8 %) while holding the coins loses 70, 42 and 24 %. A practitioner would
stop paying for search in the falling years and put the effort into making the existing portfolio real: its forward
record, the decisions waiting on it (A2: leverage and the Calmar-only candidates), then the final test when the
operator wants it. A new search is worth opening again when a new kind of data arrives (funding, order flow), not
before.

**Corrected the same day (the operator's remarks):** this measure was made by the designer's own script, outside the
bot's backtest: weaker evidence than a backtest record, and nothing a strategy could be built from as it is. The
recommendation above (stop searching the falling years) is withdrawn: 4 candidates short in falling markets exist (2
pay on the 25 coins), and the mirror of the rising-market strategies has never been tested. `B17_RUN.md` follows.
