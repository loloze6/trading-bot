# Regime: the kind of period a coin is in

(Shared definition. **Status: in force since 2026-11-29 (B23, built; awaiting the designer's proof).** It replaces
`market_profile.md` (the 60-day return and the 30-day swing; removed, git keeps it). Asked by the operator on
2026-11-29: "a regime is reassessed at every bar and stable over the mid term"; "think business definition, standard".
Read by steps 1, 2, 3 and 7 (their prompts), step 3's code (it builds it), step 4's code (its measures), the regime
map, the target box and the combination's boxes. **The one calculation is `regime.py`.**)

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

## The rule (daily bars; in force)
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
| The legacy rule (`market_profile.md`: 60-day return, 30-day swing) | trend 3 to 4 days; agitation 11 to 12 | 35; 12.5 | 28; 35 |
| This rule (in force) | rising 51, falling 54, choppy 24 days; agitated 69, calm 86 | 5.8; 5.7 | 12, 10, 27; 13, 15 |
A longer length alone (a 300- or 400-day mean, the 60-day return made a 200- or 365-day return) does not do it: the
periods still last 3 to 4 days, because the price crosses the line day after day whatever its length. Against the
longest hold of today's ideas (10 days), a period lasts 5 times longer or more, except the choppy one (2 to 3 times).
**Other bar sizes:** the lengths are in days and multiplied by the bars per day (200 days = 4,800 hourly bars), as the
legacy market profile did. This is carried over, not chosen: the operator decides other bar sizes later.
**The calculation** (`regime.py`, `coin_regime`): it gives exactly the reference's states (`topics/57_review/regime/round3.py`)
on BTC, ETH and ADA daily, 0 day differing (`runs/B23_BUILD_RUN.md`), except that a state needs its full history
(the reference labels about 20 days earlier, counting the days before the mean exists as "under").
**Why this cannot leak:** each state uses closes up to its bar's close; the past year's median is the year ending at
the bar.

## How step 3 builds an idea's regime
An idea's regime is a line of its own (`regime: falling agitated`, `regime: choppy`); step 3's code, not the model,
adds it to the config, the same way for every idea (`03_test_plan/helper/make_test_plan.py`, `add_regime`). The model
writes the idea's forecast as if the regime were not there; the code keeps the book flat on every bar outside it.
| Element | Component | Settings, in days (converted to bars) | In the regime when |
|---|---|---|---|
| The trend | `MovingAverageAgeComponent` (`regime_trend`) | `period` 200, `max_bars` 20 | rising: at +20; falling: at -20; choppy: between |
| The agitation | `VolatilityMedianAgeComponent` (`regime_agitation`, B23) | `vol_period` 90, `lookback_period` 365, `max_bars` 20 | agitated: at +20; calm: at -20 |
An element the idea does not name is not built. Each condition the bar does not meet is a veto of the regime detector
that sends the bar to a regime slot with no position (the bot's four regime slots are not changed); inside the regime
the config's own slots and forecast apply unchanged. Before the detector has its history (220 days for the trend, 475
for the agitation) it is not ready and no position is held: the unknown regime.

## A regime's measures, after a backtest
Computed from a backtest's record, for every backtest, by one shared calculation (`regime.py`, `record_measures`),
written by step 4 at the end of the backtest's `run.md` and in `regime_measures.json` beside it (it also answers topic
4, "record the regime detector's values"). Read on the record's coin-days (the position at each day's close, as the
boxes read them) and each coin's daily regime that day; per element (the trend, the agitation, the combined regime):
| Measure | What it says |
|---|---|
| Time in each regime | the share of the record's coin-days in each state, unknown included |
| How long a regime lasts | the median and the mean length of a state's periods, in days, cut at the windows' edges; the number of periods |
| False changes | the share of changes followed by a change back within the rule's holding length (20 days) |
| The strategy in each regime | its days in a position and its mean return a day there (the next day's return of the position held at the close) |
Readable by steps 5, 6 and 7 (is the strategy acting where its idea says, and earning there?) and by the portfolio. No
gate, no verdict. On bars other than daily, the measures still read the daily regime (the day's close).

## Terms built on it (carried over from `market_profile.md`, the word "profile" becoming "regime")
- **An idea's regime:** the regime an idea names as the place its effect lives ("in a falling, agitated market, a
  sharp one-day fall rebounds over the next two days"). At most one. It names only what the idea's theory implies: its
  trend and its agitation (one of the six regimes), or its trend only ("in a choppy market": calm or agitated), or its
  agitation only ("in an agitated market": any trend). An idea that names none acts in every regime.
- **The days of a strategy's regime** (operator, 2026-11-30; topic 58, A18): for each coin, the days the coin is in
  the regime the idea names (its trend, its agitation, or both, by `regime.py`), whether the strategy holds a position
  that day or not. An idea that names no regime: every day. A **period** of the regime: consecutive days of one coin in
  it (in a backtest record, cut at the windows' edges, as the regime's measures cut them). Step 6 judges a strategy on
  these days (`measures.md`); the portfolio stays on calendar days. Why: a regime specialist is idle outside its regime
  by design; judged on the whole calendar it is marked down for doing what its idea says.
- **A regime specialist:** a strategy whose positions are all in one regime: the book of an idea that names its
  regime, built with that regime as its regime detector's vetoes (`forecast.md`: a regime limits where a position
  exists; inside it the forecast is graded).
- **A strategy's side:** long when at least 90 % of its coin-days in a position are long, short when at least 90 % are
  short, both otherwise. Read from its backtest's positions when it enters the similarity register, and kept there
  (`books.json`, field `side`; 2026-11-25, next steps 1t).
- **A box:** a combined regime and a side (long or short): twelve boxes. **A strategy's presence in a box:** the share
  of its coin-days in a position that fall in that box (the coin's own regime that day, the position's sign; a day
  whose regime is unknown is in no box). **Its times the market:** that presence divided by the market's own share of
  the regime over the same coins and dates (about 1: it does not choose that market; well above 1: it does). Used by
  the combination step (`orchestration/combine/card.md`).
- **The regime map:** the proven and profitable strategies (step 5 confirmed, step 6 profitable enough), by regime
  and side: twelve cells (six regimes, long or short), and the strategies acting in every regime.
  - **A cell holds** the specialists whose idea names a regime that holds that cell ("rising" holds rising calm and
    rising agitated; "agitated" holds the three agitated regimes), on their side (a "both" strategy on each side),
    each with its idea. They are placed by the regime their idea names, because that is where they trade: step 3's
    code keeps the book flat outside it.
  - **Strategies acting in every regime** (their idea names none) are counted by side, not placed in cells.
  - **Kept by code:** `orchestration/ideas_similarities_check/register/REGIME_MAP.md`, rewritten each time a book enters
    the register, and after a night's merge. Read by lines 7.e and 7.g: a discovery is looked for where the map is
    empty or thin, by regime and by side.
  - **A run's target box** (`target_box.md`) is chosen from the map, counting only the strategies whose idea names the
    box's regime exactly (a cell here also holds those whose idea names a wider regime).
- **The books built before B23** were built with the market profile's rule (their plans' `Regime:` line still points
  to `market_profile.md`); their idea's named regime is read with the same words, and their presence in a box with the
  rule above.

## What this definition does not do
It does not say what earns in a regime (the research does), nor how a portfolio shares its money between regimes
(`orchestration/combine/card.md`).
