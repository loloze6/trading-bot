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
been going, and how much it swings. A coin stays in a regime for weeks or months, then moves to another.**
This is the market regime of trading practice: a bull, a bear or a sideways market for the direction; a quiet or a
volatile market for the swings.

A regime has two elements, each read from the coin's own bars:
| Element | The standard notion | Its states (the workflow's words; the usual market words) |
|---|---|---|
| **The trend** | the trend regime | **rising** (a bull market), **falling** (a bear market), **choppy** (a sideways market: no direction) |
| **The agitation** | the volatility regime | **calm** (low volatility), **agitated** (high volatility) |
And one state for both: **unknown**, when the bars do not say clearly which regime the coin is in (a change under way,
or not enough history). In an unknown regime a strategy written for a regime holds no position.

## What a regime must be (the requirements a rule is chosen by)
1. **Known at the bar's close:** read from that bar and the bars before it, never later. It is reassessed at every bar.
2. **The coin's own:** read from the coin's own bars (`idea_definition.md`: each coin is tested on its own bars).
3. **Lasting, between a minimum and a maximum:**
   - **at least a month, as a rule** (half of a regime's periods last 30 days or more). Why: a regime must still hold
     while a trade plays out, and our ideas hold a position for 1 to 10 days; a state that lasts 3 or 4 days has
     changed before the trade ends and said nothing useful at its start;
   - **not so long that it cannot be tested:** each state occurs in at least ten separate periods over the ten years
     of data, all coins together and, as far as their history allows, coin by coin. Why: an idea is judged inside its
     regime, and a state seen twice proves nothing.
4. **Few changes that come back:** a change of regime followed within 10 days by a change back is a false change.
   They cannot be removed, only kept few, and counted. The honest answer to a doubtful bar is **unknown**.
5. **One rule for every coin and every bar size:** its lengths are in days (a regime means the same on daily and on
   hourly bars), and no number is chosen from a strategy's results.

## The rule
**To be chosen** by the picture of candidate rules (`runs/REGIME_PICTURE_RUN.md`): candidates are compared on
requirements 3 and 4 alone, with no return read. Until then the rule in force is `market_profile.md`'s: the trend is
the coin's return over 60 days (rising above +10 %, falling under -10 %, choppy between), the agitation its 30-day
swing against the past year's median. Measured on the 25 portfolio coins: under that rule a trend state lasts 3 to 4
days (median) and changes about 34 times a year for a coin: it fails requirements 3 and 4.

## A regime's measures, after a backtest
Computed from a backtest's record, for every backtest, by one shared calculation (to be built with the rule; it also
answers topic 4, "record the regime detector's values"):
| Measure | What it says |
|---|---|
| Time in each regime | the share of the record's coin-days in each state, unknown included |
| How long a regime lasts | the median and the mean length of a state's periods; the number of periods |
| False changes | the share of changes followed by a change back within 10 days |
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
