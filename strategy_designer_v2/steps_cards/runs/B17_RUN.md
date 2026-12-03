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

## Method (`topics/57_review/b17/by_coin.py`)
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
(2026-11-28, about 16:40 Paris; `topics/57_review/b17/by_coin.csv`, `by_category.csv`; 131 candidates, 2,029,021 coin-days
in a position; families: rising long 81, falling long 17, falling or choppy short 13, other 20 not compared)

**Outcome: C3 for the rising-market strategies, one near C1 for the shorts.** By the rule written before: no
comparison meets C1 in full; one misses it by a hair.

| Family | Criterion | Higher half (bps a day) | Lower half | t before 2022 | t from 2022 | t on all years |
|---|---|---|---|---|---|---|
| Falling or choppy, short (13) | **D, how much the coin swings** | 2.2 | **16.9** | -3.57 | -1.49 | **-3.12** |
| Falling, long (17) | C, how much it trades | 4.5 | 10.2 | -2.59 | -1.04 | -2.56 |
| Falling, long (17) | B, tied to BTC | 6.1 | 9.0 | +0.70 | -2.88 | -1.30 |
| Falling or choppy, short (13) | B, tied to BTC | 12.6 | 6.8 | +2.16 | +0.17 | +1.36 |
| Rising, long (81) | every criterion | 13 to 17 | 14 to 18 | | | all between -1.3 and +0.7 |
(the other comparisons: |t| under 1.6 on all years; the csv)

- **Rising markets, long: the coin does not matter.** No criterion separates the coins: these strategies earn about
  15 bps a day in a position on calm or wild, old or young, deep or thin coins alike. That is what a robust effect
  looks like.
- **Shorts in falling or choppy markets earn on the coins that swing less:** 16.9 bps a day on the day's calmer half
  of coins against 2.2 on the wilder half; the same sign before and after 2022 (t -3.57 and -1.49; the rule asked
  1.5). Among 18 comparisons a |t| above 3 is not expected by chance (about 1 chance in 20). The reason given before
  the measure fits: on the coins that swing most, a fall is cut by violent bounces, and a short is caught in them.
- **Falling markets, long (buying a rebound):** better on thin coins before 2022 (t -2.59), not after (-1.04): C2.
- **A (falling with the market or alone) separates nothing** where it could be measured (the shorts have too few
  weeks before 2022).
- **By category (no test, the csv):** shorts earn most on payment coins (49 bps a day; 43 from 2022) and lose on meme
  coins (-10): the same reading as D. Falling-long earns on payment and privacy coins, nothing on platforms from 2022.

**A limit to keep in mind:** these 13 short strategies were found in runs on the 6 old coins (BTC, ETH, LTC, XMR, XRP,
ZEC), which are also the calmest coins. "They earn on calm coins" may partly say again "they earn where they were
found". The comparison inside the same day removes the effect of the period, not this one.

**Step back: what does it show, and what one change would a practitioner make?** The rising side needs no coin rule.
On the short side the measure points one way, with a reason: **the short strategies should be tested on the calmer
half of the coins, with the bot's backtest**, as C1 says (a test, not a rule): the 13 short candidates, unchanged, on
the coins under the day's median swing against the coins above it, judged by steps 5 and 6. If they confirm and pay
there, the rule "a short strategy trades the coins that swing less than the median" is proposed, and night 9's finds
are read again under it.
