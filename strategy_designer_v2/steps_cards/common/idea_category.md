# Idea category: what an idea watches, how it reasons, how complex it is

(Shared definition. **Status: proposed 2026-11-30, for the operator's review; not in force.** No step reads it yet.
Asked by the operator in topic 57 (2026-11-29): "the 'category' notion should get a business definition and be
standardized, and side notions might be needed, e.g. 'watched notion'... e.g. complexity". First used by the census
B21 (`runs/B21_RUN.md`; the classing of every component: `topics/57_review/b21/components.csv`).)

## Business objective, one question
**What kind of idea is this, so that we can see whether the search covers what the market shows, or keeps looking at
the same thing in the same way?**

Why: an idea that is not confirmed tells us little if every idea before it read the same data and bet on the same
behaviour. A category says which part of the market an idea looks at, which behaviour it bets on, and how much
calculation it needs; counted over the ideas, it shows what was never tried.

## What a category is
**An idea's category is three answers about it: what market fact it reads (the watched notion), which standard
behaviour of prices it bets on (the mechanism), and how much calculation turns the reading into a bet (the
complexity).** Each is first given to a component (one measure of the bot, `components/card.md`), then to an idea from
the components of its config. The three are independent: an idea on volume can bet on a continuation or a reversal,
simply or with a model.

## Where the answers are read
- **A component**: from what its calculation does, as its class's docstring and its catalogue row say
  (`03_test_plan/helper/reference/component_catalogue.md`: its exact output and the columns it reads). Never from its
  name (some names mislead: the catalogue's list).
- **An idea**: from its config (`03_test_plan/<run>/plans/<id>_config.json`): the components of its strategy, with
  their settings, weights and transforms. **The regime detector's components are left out**: they say where the idea
  acts (its regime, `regime.md`), not what it reads to bet. They are counted apart. A constant component (a holding
  offset, `BuyAndHoldStrategy`) reads nothing and is left out of the three answers.

## 1. The watched notion
**The watched notion is the market fact a measure reads: which kind of information about the market goes into it.**
It is the "data" in trading practice's split between price, volume, time, positioning and outside information.

| Notion | What it is | Read by the bot today |
|---|---|---|
| **the close** | the price at each bar's close, and everything made from closes alone: returns, averages, highs and lows of closes, streaks, the swing of returns | yes |
| **the bar's shape** | the open, the high and the low of each bar: its range, its body, its wicks, where the close sits inside it, the highs and lows of bars | yes |
| **the volume** | the quantity traded in each bar | yes |
| **the calendar** | the time itself: the hour, the weekday, the time to a funding settlement | yes (regime detectors only so far) |
| **funding and derivatives** | what the futures market says about positioning: the funding rate; open interest, the basis, liquidations | the funding rate only (two components, no idea used them) |
| **trades and the order book** | the trades one by one (their number, their size, buyer or seller) and the resting orders (depth, spread, imbalance) | one component on large trades' imbalance (needs a feed; no idea used it); nothing on the order book |
| **other coins and the market** | another coin's price, BTC, the market as a whole (breadth, an index) | no: an idea reads its own coin only (`idea_definition.md`) |
| **outside the market** | data not made by trading the coin: a sentiment index, on-chain flows, news, macro data | the Fear and Greed index only (two components, no idea used them) |

**The rule for a component:** its watched notions are those of the bar columns its output is computed from, with its
settings: `close` → the close; `open`, `high`, `low` → the bar's shape; `volume` → the volume; `timestamp` → the
calendar; `funding_rate` → funding; a trades feed → trades; `fear_greed` → outside. A component that reads several
columns watches several notions (where the close sits in the bar's range: the close and the bar's shape). A setting
that changes the columns read changes the notions (`DistanceFromHighComponent` with `source` "high" reads the highs:
the bar's shape is added).
**The rule for an idea:** the notions of all its strategy components. It counts once in each notion it reads; its
combination (the set, for example "close + volume") is exclusive and gives shares that add up to 100 %.

## 2. The mechanism (the category of reasoning)
**The mechanism is the behaviour of prices the idea bets on: the standard family of trading reasoning its bet belongs
to.** One per component use; the names are trading practice's.

| Mechanism | The bet, in plain words | Standard names |
|---|---|---|
| **continuation** | a move goes on: buy what has risen, sell what has fallen | momentum, trend following |
| **reversal** | a move comes back: buy what has fallen, sell what has risen; a break of a level that fails comes back | mean reversion, fading, contrarian, false breakout |
| **breakout** | a price that leaves a range or crosses a level goes on in that direction | breakout, range expansion |
| **support and resistance** | the price behaves at levels it has met before (how near it is, how many times they held), without a direction of its own | support, resistance, pivots |
| **volatility** | the size of the moves (calm or agitated, narrow or wide bars) announces what follows, without a direction of its own | volatility regime, squeeze, compression and expansion |
| **trend strength** | how clean or choppy the path is, without a direction of its own | efficiency ratio, choppiness, trendiness |
| **volume** | the activity says whether a move is backed: heavy volume confirms, thin volume contradicts, without a direction of its own | volume confirmation, volume divergence, accumulation |
| **divergence** | two readings that usually agree part ways (a price low not confirmed by its RSI) | divergence |
| **calendar** | prices behave differently at certain times | seasonality, time-of-day and day-of-week effects |
| **positioning and sentiment** | what traders hold or feel (funding, large trades, a sentiment index), usually read against the crowd | carry, order flow, contrarian sentiment |
| **chosen by a model** | a fitted model chooses or weights the bet from the past (which signal has predicted lately) | adaptive, learned |

**The rule for a component**, from its reading (one per class, in `components.csv`):
| Its reading | Its mechanism |
|---|---|
| **a move** or **a level** (the value grows with a rise, or with a fall: its direction is +1 or −1) | its direction times the sign the config gives it (the weight's sign, times −1 for each `negate`): **+ → continuation, − → reversal** |
| **a break** (the value grows as the price goes beyond a level) | the same product: **+ → breakout, − → reversal** |
| **a failed break** (a level crossed, then given back) | **reversal** |
| **a level without direction**, **agitation**, **trend strength**, **volume**, **divergence**, **time**, **positioning**, **learned** | support and resistance, volatility, trend strength, volume, divergence, calendar, positioning and sentiment, chosen by a model |
The direction of a reading is that of the move its value grows with; when it grows with two moves (a fall times the
rise before it), the more recent one. A setting that names a side (`side` "down", `reference` "high") turns it over.
`standardise`, `clip`, `signed_power` and thresholds keep the sign (`forecast.md`: standardise scales, it does not
centre).
**The rule for an idea:** the mechanisms of all its strategy components (one per use); it counts once in each, and its
combination is exclusive.

## 3. The complexity
**The complexity is how much calculation lies between the market's data and the idea's bet, judged by what the
calculation does, not by how clever it looks.**

| Level | What the calculation does | Example |
|---|---|---|
| **1. one reading** | one measure of one series, possibly divided by a usual size of itself (a swing, an average range, an average volume) or taken as a share of its own total | a 20-day return in usual moves; where the close sits in the bar; volume against its 20-day average |
| **2. a combination** | two or more measures that each mean something alone, multiplied, gated or weighted together in one component; or an idea made of two or more components | a fall times where the close sits in the bar; a return times a volume ratio |
| **3. a fitted model** | values or weights fitted on past data inside the calculation (a correlation with later returns, a regression, a learned model) | weighting four signals by how well each predicted lately |
A percentile rank, a z-score or a moving average is a usual size, not a fit: level 1.
**The rule for an idea:** the highest level among its strategy components, and at least 2 when it has two components
or more that read something.

## Open (found by B21, for the operator)
Before B23 a regime detector also held the idea's situation (a weekday, an hour, a recent move): 158 tested ideas
keep their calendar condition there. The rule above leaves it out and so hides it. Proposed: the detector's components
count as the idea's, except those that compute the regime (`regime.md`).

## What this definition does not do
It does not judge an idea's quality, it does not say how an idea was reasoned from its brief (topic 57's second aspect),
and no step uses it yet.
