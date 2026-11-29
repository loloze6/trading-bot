# B22 (2026-11-29): do our strategies earn in one state of the market and lose in the other? (written before the measure)

**The operator (2026-11-29):** "Your next step sounds the good one". A regime, for the operator, is a state that is
reassessed at every bar but **stable over the mid term** (a long average, for example), not one that lasts 2 or 3 days.
No model call, no engine time: the candidates' saved backtest records.

## Words (to keep the two apart from now on)
- **The coin's 60-day state:** what `common/market_profile.md` calls the market profile's trend: the coin's own return
  over 60 days, above +10 %, under -10 %, or between. Measured on the 25 coins: a coin keeps the same state 3 to 4 days
  (median) and changes about 34 times a year. It describes a coin's recent bars, not a market.
- **The market's regime:** a state of the whole market that lasts. Two readings, fixed in `B20_RUN.md` before any
  number: BTC's close above or below the mean of its last 200 closes; the share of the coins whose 60-day state is
  falling (under a third, a third to two thirds, over two thirds).

## Purpose
One question: **would a mid-term regime of the market be the on/off switch our strategies lack: do the short
strategies earn when the market is weak and lose when it is healthy (and the long ones the reverse)?**
Why: the ideas "for falling markets" were switched on by the coin's 60-day state, which is true in good years too (28 %
of their coin-days); B20 showed that selling every coin in a weak market earns nothing, but did not look at what the
strategies themselves do there.

## The measure, fixed before any number is read (`topics/57_review/weak_years/strategies_by_state.py`)
- The 131 candidates' common records, by family (`57_review/b17/families.json`): rising long (81), falling long (17),
  falling or choppy short (13). A strategy's return on a coin-day is what its position held at the day's close earned
  the next day; only days in a position count.
- Each coin-day is in the market's regime read **at that day's close** (the two readings above).
- For a family and a regime: the mean return a day in a position, and its t (the day's mean over the family's
  strategy-coin pairs, summed by week); over all years, inside the weak years (2022, 2025, 2026), inside the others.
  Also, strategy by strategy: how many of the family earn more in the weak regime than in the healthy one.
- Also shown: how long each regime lasts (the median number of days before it changes).
- Why this cannot leak: each regime uses closes up to the day's close; the return read starts at that close.

## Expected outcomes (for the 13 short strategies)
| # | Outcome | Shown by | What it would mean |
|---|---|---|---|
| H1 | The market's regime is the missing switch | in the weak regime the shorts earn (t at least +2); in the healthy regime they earn nothing or lose; the same direction inside the weak years and inside the others; most of the 13 earn more in the weak regime | test it with the bot's backtest: the short candidates allowed to act only in the weak regime (an idea must then read the market, not only its coin: a change to the bot, the operator's go) |
| H2 | No difference | the shorts earn alike in both regimes | the switch is not what they lack |
| H3 | The reverse | the shorts earn in the healthy regime | read why before anything |
Also read for the long families: do they lose in the weak regime (a switch would protect them)?

## Reading
(after the measure)
