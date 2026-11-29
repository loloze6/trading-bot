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
(2026-11-29, about 21:00 Paris; `topics/57_review/weak_years/strategies_by_state.csv`, `gate_estimate.json`; the 131
candidates of B17's list)

**Outcome: the direction of H1 for the shorts, without the strength its rule asked; a strong difference for the long
strategies of rising markets; and the two readings of the regime are not stable.**

Mean return a day in a position (bps), by the market's regime at the close:
| Family | BTC above its 200-day mean | BTC below | Under a third of the coins falling | Over two thirds falling |
|---|---|---|---|---|
| Falling or choppy, short (13) | +6.8 | **+25.5** (t +1.1) | -6.4 | **+25.3** (t +1.2) |
| Rising, long (81) | **+29.1** (t +5.1) | +6.1 (t +1.2) | **+31.2** (t +4.8) | -3.4 (t +0.1) |
| Falling, long (17) | +8.8 (t +2.4) | +18.8 (t +0.5) | +17.4 (t +2.6) | +11.8 (t -0.2) |
(A t is on the day's mean over a family's strategy-coin pairs, summed by week; it can differ in sign from the pooled
mean beside it when a few days hold many pairs.)

- **The shorts earn four times more when the market is weak** (25 against 7 bps a day), 11 of the 13 by BTC's trend and
  13 of 13 by the count of falling coins, and in the same direction inside the weak years (+21.6 against -16.6) and
  inside the others (+32.0 against +18.1). But the t is 1.1 to 1.2, under the 2 the rule asked: 13 strategies, found
  with another switch, on swinging days. H1's direction, not H1.
- **The long strategies of rising markets earn almost only when the market is healthy** (29 against 6 bps a day; t 5.1
  against 1.2; 73 of 81 earn less in the weak regime). This one is strong.
- **Neither reading is a stable regime.** BTC crosses its 200-day mean 74 times in 10.9 years; a state lasts 4 days
  (median; 53 on average: long stretches cut by days of crossing back and forth). The count of falling coins: 2 days.
  They are closer to the operator's regime than the coin's 60-day state, and still not it.

**An estimate of the switch on the portfolio (not a backtest; `gate_estimate.py`):** version v6 from its saved
coin-day returns, each long strategy's return set to 0 when BTC is under its 200-day mean at the previous close, each
short one's when above, the two-sided ones unchanged; the cost of leaving and re-entering at each crossing not counted.
| | Sharpe | Yearly | Worst fall | At a 20 % fall | 2022 | 2025 | 2026 |
|---|---|---|---|---|---|---|---|
| As it is | 1.91 | +21.0 % | 9.7 % | +47.9 % | +6.7 % | -1.7 % | +0.8 % |
| With the switch | 1.81 | +17.8 % | 9.5 % | +41.2 % | +8.2 % | -4.0 % | +3.3 % |
The switch does not improve this portfolio: its long strategies are mostly rebound specialists that also earn in weak
markets (it loses their gains of 2018 to 2021), and 4 of its 11 strategies trade both sides.

**Step back: what does it show, and what one change would a practitioner make?** The operator's regime is a real
thing in our records: strategies earn very differently in a healthy and in a weak market. But (1) the workflow has no
notion of it: an idea's switch is its coin's 60-day state, and an idea is judged over all days together, so an idea
that works only in a weak market is read "no effect"; (2) the two readings tried here flip too often to be a regime;
(3) bolting a switch onto strategies chosen without one does not help. The change is upstream: **define the market's
regime as a shared notion (what it is, how stable it must be), then let an idea be written for a regime and judged
inside it.** The definition comes first, and it is the operator's notion to settle.
