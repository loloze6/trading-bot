# Regime: the kind of period a coin is in

(Shared definition. **Status: proposed 2026-11-29, for the operator's review; not yet in force.** It amends and renames
`market_profile.md`, which stays the definition the code and the prompts read until the rule below is chosen and the
workflow renamed in one pass: next steps B23. Asked by the operator on 2026-11-29: "a regime is reassessed at every
bar and stable over the mid term"; "think business definition, standard".)

## Business objective, one question
**What kind of period is this coin in, so that a strategy acts only in the kind of period its idea was written for?**

Why: a trading idea is true in some periods and false in others (buying a dip works while a coin is rising, and loses
while it is falling). A strategy that cannot tell them apart is judged on both together, and a real idea reads "no
effect" (`runs/WEAK_YEARS_RUN.md`, `runs/B22_RUN.md`).

## What a regime is
**A regime is a lasting state of a coin's market, in which its price behaves in a recognisable way: which way it has
been going, and how much it swings. A coin stays in a regime much longer than a trade lasts, then moves to another.**
This is the market regime of trading practice: a bull, a bear or a sideways market for the direction; a quiet or a
volatile market for the swings.

A regime has two elements, each read from the coin's own bars:
| Element | The standard notion | Its states (the workflow's words; the usual market words) |
|---|---|---|
| **The trend** | the trend regime | **rising** (a bull market), **falling** (a bear market), **choppy** (a sideways market: no direction) |
| **The agitation** | the volatility regime | **calm** (low volatility), **agitated** (high volatility) |
And one state for both: **unknown**, when the bars cannot say which state the coin is in (not enough history, or an
agitation that has not settled). In an unknown regime a strategy written for a regime holds no position.
How long "lasting" is depends on the trading timeframe: a regime is long against the trades made in it (weeks or
months when trading daily bars; it could be a day when trading hourly bars). The definition gives no duration; the
rule does, for the bar size it is written for. We start with daily bars.

## What a regime must be (the requirements a rule is chosen by)
1. **Known at the bar's close:** read from that bar and the bars before it, never later. It is reassessed at every bar.
2. **The coin's own:** read from the coin's own bars (`idea_definition.md`: each coin is tested on its own bars).
3. **Lasting, between a minimum and a maximum**, both counted against the trades, not in days:
   - **long against a trade:** most of a regime's periods last several times the longest time an idea holds a
     position on that bar size. Why: a regime must still hold while a trade plays out; a state that has changed before
     the trade ends said nothing useful at its start;
   - **not so long that it cannot be tested:** each state occurs in enough separate periods over the data, all coins
     together and, as far as their history allows, coin by coin. Why: an idea is judged inside its regime, and a state
     seen twice proves nothing.
4. **Few changes that come back:** a change of regime soon followed by a change back is a false change. They cannot be
   removed, only kept few, and counted.
5. **One rule for every coin, and no number chosen from a strategy's results.** Its lengths are set for a bar size
   (daily first); another bar size gets its own lengths when we trade it.

## The rule (daily bars; proposed, for the operator's choice)
One mechanism for both elements: **a state counts once it has held 20 days in a row.**
| Element | State | Rule |
|---|---|---|
| The trend | rising | the close above its 200-day mean for the last 20 days in a row |
| | falling | the close below its 200-day mean for the last 20 days in a row |
| | choppy | otherwise: the close has crossed its 200-day mean within the last 20 days |
| The agitation | agitated | the 90-day swing above its past year's median for the last 20 days in a row |
| | calm | the 90-day swing under its past year's median for the last 20 days in a row |
| Both | unknown | not enough history (220 days for the trend, 475 for the agitation); or the swing has crossed its median within the last 20 days |
Why this rule (`runs/REGIME_PICTURE_RUN.md`, two rounds, no return read; 25 coins, 2016 on):
| | A period lasts (median) | Changes per coin and year | Periods for a ten-year coin |
|---|---|---|---|
| The rule in force (`market_profile.md`: 60-day return, 30-day swing) | trend 3 to 4 days; agitation 11 to 12 | 35; 12.5 | 28; 35 |
| This rule | rising 51, falling 54, choppy 24 days; agitated 69, calm 86 | 5.8; 5.7 | 12, 10, 27; 13, 15 |
A longer length alone (a 300- or 400-day mean, the 60-day return made a 200- or 365-day return) does not do it: the
periods still last 3 to 4 days, because the price crosses the line day after day whatever its length. Against the
longest hold of today's ideas (10 days), a period lasts 5 times longer or more, except the choppy one (2 to 3 times).
Until the operator's choice and the renaming, the rule in force stays `market_profile.md`'s.

## A regime's measures, after a backtest
Computed from a backtest's record, for every backtest, by one shared calculation (to be built with the rule; it also
answers topic 4, "record the regime detector's values"):
| Measure | What it says |
|---|---|
| Time in each regime | the share of the record's coin-days in each state, unknown included |
| How long a regime lasts | the median and the mean length of a state's periods; the number of periods |
| False changes | the share of changes followed by a change back within the rule's holding length (20 days) |
| The strategy in each regime | its days in a position and its mean return a day there |
Read by steps 5, 6 and 7 (is the strategy acting where its idea says, and earning there?) and by the portfolio.

## Terms built on it (carried over from `market_profile.md`, the word "profile" becoming "regime")
- **An idea's regime:** the regime an idea names as the place its effect lives; at most one; its trend, its agitation,
  or both. An idea that names none acts in every regime.
- **A regime specialist:** a strategy whose positions are all in one regime.
- **A box:** a regime and a side (long or short). **A strategy's presence in a box**, **its times the market**, **the
  regime map**, **a run's target box:** as defined today, on regimes.
(`market_profile.md` holds their full text until the renaming.)

## What this definition does not do
It does not say what earns in a regime (the research does), nor how a portfolio shares its money between regimes
(`orchestration/combine/card.md`).
