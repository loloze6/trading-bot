# Idea category: five standard questions about an idea

(Shared definition. **Status: accepted by the operator 2026-11-30 ("Ok for definition"): the standard for classing an idea; recorded for every idea since 2026-11-30 (`idea_category_record.md`, topic 59).** Read by
`target_box.py` (`category_words`): its tables give the words of the kinds and lacking-kinds notes pasted into steps 1, 2
and 7. Asked by the operator in topic 57 (2026-11-29), then, on the first version: "challenge your own
categorization to avoid a tendency to patch what you observed; think standard category, reusable, even if none was
already tested" ("Go for proposal", 2026-11-30). First used by the census B21 (`runs/B21_RUN.md`; the classing of
every component: `common/idea_category_components.csv`, moved there from `topics/57_review/b21/` on 2026-11-30, unchanged; the calculation: `common/idea_category.py`).)

## Business objective, one question
**What kind of idea is this, so that we can see whether the search covers the standard kinds of trading idea, or
keeps trying the same kind?**

Why: an idea that is not confirmed tells us little if every idea before it was of the same kind. Standard categories,
fixed before we look at our ideas, show what was never tried as clearly as what was.

## What a category is
**An idea's category is its answers to five standard questions of trading practice: what information it uses, why it
should earn, what it is compared with, over what horizon, and by what method.** Each question has its own fixed,
complete list, independent of what the bot can do today: a value no component and no idea has stays in the list, so
its absence shows. The questions are independent of each other (a trend idea can use price or funding, over hours or
months, with one rule or a model).
The **regime** (where the idea acts, `regime.md`) and the **side** (long, short, both, `idea_definition.md`) are
existing notions and stay apart.

## Question 1. What information does it use?
The kind of data that goes into the idea.
| Value | Business definition | Example from practice |
|---|---|---|
| **price** | the asset's traded prices: open, high, low, close, and what is made from them (returns, averages, ranges, highs and lows) | a 50-day moving average |
| **volume** | the quantity traded in each period | volume against its 20-day average |
| **trades and the order book** | the trades one by one (size, aggressor side) and the resting orders (depth, spread, imbalance) | the imbalance between bids and asks |
| **derivatives** | what futures and options say: funding rate, basis, open interest, liquidations, implied volatility | the perpetual's funding rate |
| **on-chain** | the blockchain's own records: transfers, active addresses, exchange flows, holders' cost | coins flowing into exchanges |
| **sentiment and news** | what people say or feel: sentiment indexes, social media, news | the Fear and Greed index |
| **macro and other markets** | other assets and the economy: other coins, BTC, equities, rates, the dollar | BTC's trend, read for an altcoin |
| **calendar** | the time itself: hour, weekday, month, a known date | the weekend |

## Question 2. Why should it earn? (the source of return)
The economic reason the idea's bet should pay: the standard families of return of trading practice.
| Value | Business definition | Example from practice |
|---|---|---|
| **trend** | a move tends to go on (slow reaction, herding): buy what rose, sell what fell | time-series momentum |
| **reversal** | a move tends to come back (overreaction, liquidity shocks): buy what fell, sell what rose | buying a sharp one-day drop |
| **carry** | a position is paid to be held (a yield, a funding payment), whatever the price does | short the perpetual when longs pay funding |
| **value** | the price is far from a fair value set by something other than the price (fundamentals, cost basis) | buying when the market value is low against the realised value |
| **volatility** | the bet is on the size of moves itself: swings grow or shrink, or the position earns from them | selling options when implied volatility is high |
| **seasonality** | prices behave differently at known times | the weekend effect |
| **flow and liquidity** | who is forced to buy or sell, or who supplies liquidity, moves the price: order-flow pressure, rebalancing, buying against selling volume | buying when buying volume dominates |
| **relative value between assets** | two or more assets that should move together have drifted apart, or one is stronger than the others | long the strongest coins, short the weakest |
| **event** | a known event moves the price: a listing, an unlock, an upgrade, an announcement | buying before an exchange listing |

## Question 3. Compared with what?
| Value | Business definition | Example from practice |
|---|---|---|
| **the asset's own past** | the idea reads one asset against its own history (time-series) | the coin's return over 20 days |
| **other assets at the same time** | the idea compares assets with each other at one moment: a ranking, a pair (cross-section) | the coin's return against the market's |

## Question 4. Over what horizon?
How long a position is held: the idea's holding period (`forecast.md`, 7: `min_holding_bars` times the bar's length).
| Value | Business definition | Example from practice |
|---|---|---|
| **within a day** | held under 24 hours | an hourly idea held 6 hours |
| **days** | held 1 to 6 days | a daily idea held 3 days |
| **weeks** | held 7 to 29 days | a daily idea held 2 weeks |
| **months** | held 30 days or more | a monthly trend held 2 months |

## Question 5. By what method?
How much calculation turns the information into a bet, judged by what the calculation does.
| Value | Business definition | Example from practice |
|---|---|---|
| **one rule** | one measure, possibly divided by a usual size of itself (a swing, an average) or taken as a share of its own total; a percentile, a z-score or an average is a usual size, not a fit | a 20-day return in usual moves |
| **several rules combined** | two or more measures that each mean something alone, multiplied, gated or weighted together, in one component or as several | a fall, taken only on a weekend |
| **a statistical model** | parameters fitted on past data inside the calculation (a correlation, a regression) | weighting signals by how well each predicted lately |
| **a learned model** | a machine-learning model fitted on past data (trees, networks) | a gradient-boosted classifier of the next day's return |

## A sub-level, counted apart: the signal's form
A way to build a signal, not a source of return, never mixed into question 2: **breakout** (the price goes beyond a
range or level; a trend idea when bet with the move), **failed breakout** (a level crossed then given back: a reversal
idea), **support and resistance** (levels met before, how near, how often they held), **divergence** (two readings that
usually agree part ways, a price low not confirmed by its RSI). An idea with none reads a plain move, level or state.

## The rules of classing (one rule each)
**Which components are the idea's.** All the components of its config (`03_test_plan/<run>/plans/<id>_config.json`):
the strategy's, and the regime detector's **except those that compute the regime itself** (the ones step 3's code
writes: `regime_trend`, `regime_agitation`; before B23, `profile_trend`, `profile_swing`). Before B23 a detector also
held the idea's situation (a weekday, an hour, a recent move): it is part of the idea. A constant component (a holding
offset) reads nothing and answers no question.

**A component** is classed once, from what its calculation does (its docstring and its catalogue row,
`03_test_plan/helper/reference/component_catalogue.md`), never from its name (`idea_category_components.csv`):
- **Information:** from the columns it reads, with its settings: open, high, low, close → price; volume → volume;
  timestamp → calendar; funding → derivatives; Fear and Greed → sentiment and news; a trades feed → trades and the
  order book.
- **Source of return:** from what it reads and the sign the config gives it:
  - a reading of a past **move**, a **level** (where the price stands against an average, a high, a range) or a
    **break** of a level carries a direction: that of the move its value grows with (when two moves, the more recent;
    a setting such as `side` "down" turns it over). Times the config's sign (the weight's sign, times −1 for each
    `negate`; standardise, clip, power and thresholds keep it): **with the move → trend; against it → reversal**;
  - a **failed breakout** → reversal; a **divergence** → by the same sign rule (its value grows after a fall its
    momentum did not confirm);
  - a calendar reading → seasonality; funding → carry; buying against selling volume, or large trades' imbalance →
    flow and liquidity; a sentiment index → by the sign rule (against the crowd → reversal);
  - a statistical model → the sources of the signals it weighs (momentum → trend; reversal → reversal);
  - a reading **without direction** (the size of moves, the volume alone, how straight the path is, how near a level)
    names no source by itself: it says when or how much, not which way. **Volatility** is a source only when the idea
    trades volatility itself; scaling a move by the usual swing leaves a trend or reversal idea whose information is price.
  - A regime-detector component (not the regime's) gives its seasonality if it reads the calendar; its other
    directions are conditions on where to act, not bets, and name no source.
- **Signal's form:** breakout, failed breakout, support and resistance, divergence, as its reading says.
- **Method:** one rule, several rules combined (when it multiplies or gates measures that each mean something alone),
  a statistical model, a learned model.

**An idea:**
- questions 1, 2 and the signal's form: every value any of its components gives; it counts once in each; the
  combination (for example "price + calendar") is exclusive, so shares add up to 100 %. An idea whose components name
  no source of return is counted as **"none named by the config"** (its reason is in its text only);
- question 3: other assets at the same time when a component reads another asset; otherwise the asset's own past;
- question 4: from its holding period (`min_holding_bars`, 1 when absent, times its bar: the id's `_1d`, `_4h`, `_1h`);
- question 5: the highest method among its components, and at least "several rules combined" when two or more
  components read something.

## What this definition does not do
It does not judge an idea's quality, it does not say how an idea was reasoned from its brief (topic 57's second
aspect). Since 2026-11-30 (topic 59, B24) step 3's code records every new idea's category beside its plan
(`idea_category_record.md`) and the portfolio's analysis crosses it with the box and the window.
