# B17 (2026-11-28): on which coins does a strategy work, and could we have known? (written before the measurement)

**The operator (2026-11-28):** after B15 ("we just proved that a strategy was working on some coins and not other"):
find on which coins, by criteria picked by logic, not in the dark: "what could possibly change a market's behaviour in
such a profile"; then go. No model call, no engine time: the candidates' saved backtest records.

## Purpose
One question: **inside a market profile, what makes one coin behave differently from another, and does that tell in
advance on which coins a strategy earns?** If yes, a strategy is given its coins (or its days) instead of being asked
to work on all 25.

## The criteria, and the reason for each (fixed before any number is read)
A coin's profile says which way it has been going and how much it swings. Two coins in the same profile can still
behave differently, for these reasons:
| # | Criterion (known at the day's close) | Why it could change behaviour in a profile |
|---|---|---|
| A | **Falling (or rising) with the market, or alone:** is BTC's own trend the same as the coin's that day? | A coin that falls because everything falls is moved by the whole market's sellers; a coin that falls alone has its own story. A bounce, or a continuation, does not mean the same in the two cases. The profile is read coin by coin and cannot tell them apart (a coin's trend matches the market's on 61 to 75 % of days, `common/market_profile.md`) |
| B | **How tied the coin is to BTC:** correlation of its daily returns with BTC's over the last 365 days | A coin that only follows BTC has no move of its own for a strategy to read; its signals are BTC's, late |
| C | **How much it trades:** median daily traded value over the last 365 days | In a thin coin a move overshoots and comes back (few orders move the price); in a deep coin a move carries information and lasts |
| D | **How much it usually swings:** standard deviation of daily returns over the last 365 days | The cost of a trade is fixed; the move it buys is larger on a coin that swings more. And the coins that swing most are those traded with borrowed money, where forced selling makes falls sharp and bounces violent |
| E | **Its age:** years since its first day on Kraken | A young coin still has holders unlocking and selling, and no long-term owners: its falls persist. (Age is also where the old 6-coin test and the 25-coin test differ) |
| F | **Its kind of use:** the category of `common/coins.md` | Who trades it and why: payment coins follow the wide market, privacy and meme coins their own news and crowds |
| G | **Borrowed-money trading:** the perpetual's traded value against the spot's (`universe_measure_2026-11-28.csv`) | The direct measure of D's second reason. Known only as of today, not day by day: weak evidence, shown apart |
**The trap of the period:** old coins have the years before 2022, young ones do not. Every comparison is therefore made
**among the coins present on the same day** (the day's higher half against its lower half), never old years against
new ones.

## Method (`topics/b17_review/by_coin.py`)
- **Data:** the 131 candidates' common records (`chart_bars.csv.gz`: each coin's position and value, day by day, from
  the bot's backtest on the 25 coins). A strategy's return on a coin-day is what its position held at the close
  earned the next day; only days in a position count.
- **Families** (a strategy's main box, as `combine/helper/boxes.py` reads it): rising markets long; falling markets
  long; falling or choppy markets short.
- **For a family and a criterion:** each day, the mean return of the family's strategies on the coins of the higher
  half minus on the coins of the lower half (A: with the market minus alone); summed by week; the mean weekly
  difference and its t, on the years before 2022, on 2022 onward, and on all.
- **Why this cannot leak:** every criterion is computed from closes and volumes up to the day's close (G apart); the
  return compared starts at that close.

## Expected outcomes
18 comparisons are made (6 criteria, 3 families): one |t| above 2 is expected by chance alone. So:
| # | Outcome | Shown by |
|---|---|---|
| C1 | A criterion tells in advance where a family earns | |t| at least 3 on all years, and the same sign with |t| at least 1.5 in each half |
| C2 | Differences that do not last | a |t| above 2 somewhere, but the sign changes between the halves, or the other half is flat |
| C3 | Nothing separates the coins | no |t| above 2 beyond what chance gives |
C1 would lead to a test with the bot's backtest (the family's strategies limited to those coins or days), not to a rule
at once. C2 or C3: the 25-coin test stays as it is.

## Reading
(after the measurement)
