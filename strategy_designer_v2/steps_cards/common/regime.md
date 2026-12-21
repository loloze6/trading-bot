# Regime: the kind of period a coin is in

(Shared definition. **Status: in force since 2026-11-29 (B23, built; awaiting the designer's proof).** It replaces
`market_profile.md` (the 60-day return and the 30-day swing; removed, git keeps it). Asked by the operator on
2026-11-29: "a regime is reassessed at every bar and stable over the mid term"; "think business definition, standard".
Read by steps 1, 2, 3 and 7 (their prompts), step 3's code (it builds it and declares its method), step 4's code (it
writes each bar's regime in the record, and its measures), steps 5 and 6 (they read the record's columns), the regime
map, the target box and the combination's boxes. **The one calculation is `regime.py`; how it travels through the
steps: "The regime's contract" below.** A label's later verdict (the "regime or strategy" diagnostic, 2026-12-02): read
after the fact only, by the readers its section names, never by steps 3 to 6 or the engine.)

## Business objective, one question
**What kind of period is this coin in, so that a strategy acts only in the kind of period its idea was written for?**

Why: a trading idea is true in some periods and false in others (an idea can work in one kind of period and fail in
another). A strategy that cannot tell them apart is judged on both together, and a real idea reads "no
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
And two states for both, when the bars cannot say which state the coin is in (named by the operator, 2026-12-04):
- **regime not ready**: the coin has fewer bars of history than the rule needs (the trend's 220 days, the agitation's
  475: `regime.history_bars`).
- **regime unknown**: the history is enough but the rule cannot say: the agitation has not settled (its 90-day swing
  has crossed its past year's median within the last 20 days).
In either, a strategy written for a regime holds no position. The records' columns and the code write both as one
value, `unknown` (`regime.UNKNOWN`: "no regime at this bar"); the analysis tells them apart by the coin's history
(`contribution.md`, "No box: regime not ready or regime unknown").
How long "lasting" is depends on the trading timeframe: a regime is long against the trades made in it (weeks or
months when trading daily bars; it could be a day when trading hourly bars). The definition gives no duration; the
rule does, for the bar size it is written for. We start with daily bars.

**A regime's name says where the coin has been, not necessarily where it goes** (the operator, 2026-12-04, reworded 2026-12-10; next steps B28).
"Falling" means the coin has been under its long mean for weeks (the rule below); it does not mean the coin will keep
falling. On the 25 portfolio coins, the 20 days after a "falling" day rose as often as after a "rising" day (47.4 %
against 46.5 %; mean +1.9 % against +5.0 %; median -1.1 % against -1.5 %). An idea that bets the move goes on needs a
reason of its own beyond the name, and its test says whether it holds. The fixed table below is a fact about the
research period, measured once (`runs/NIGHT_READINGS_A25_B28_RUN.md`, 2026-12-04): it is in no rule, no score and no
gate, and it is not computed for any bar (it reads closes after the bar).

| Regime at the close | Coin-days | Next 20 days: mean | Median | Share above 0 |
|---|---|---|---|---|
| rising calm | 5,142 | +3.5 % | -1.4 % | 45.7 % |
| rising agitated | 7,235 | +4.1 % | -1.3 % | 47.3 % |
| choppy calm | 5,729 | +1.9 % | -1.7 % | 45.4 % |
| choppy agitated | 3,240 | +2.5 % | -0.1 % | 49.8 % |
| falling calm | 12,435 | +1.7 % | -1.3 % | 46.8 % |
| falling agitated | 5,381 | +4.3 % | +2.2 % | 55.6 % |
(25 portfolio coins, every research day with a known regime; 20-day spans overlap, so the coin-days are not
independent cases.)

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
| Both | regime not ready | not enough history (220 days for the trend, 475 for the agitation) |
| | regime unknown | the history is enough, and the swing has crossed its median within the last 20 days |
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
for the agitation) it is not ready and no position is held: regime not ready.

## The regime's contract: how a regime travels through the steps
(Asked by the operator on 2026-11-30, from `runs/REGIME_RETEST_RUN.md`, "Found during the run": step 5's programs each
recomputed the regime from prices, 424 of 466 with the old 60-day rule; step 6 recomputed it from the price file.
"Step 5 is mechanical"; "the verdict's calculation must not depend on how a regime is defined"; "standard, not complex,
structured, clean". Built by `runs/REGIME_CONTRACT_RUN.md`.)

**Business objective, one question: which bars of a strategy are in which regime, said once, and read the same way by
every step?**

**What it is: the regime of a strategy's bars is a fact of its backtest record, like its prices: decided by one method
named once, computed once, and read by every later step, never computed again.** Why: a verdict, a profitability check
or a measure that computes its own regime measures the idea against its own definition, not the strategy's; when the
rule changes, every such copy is silently wrong (the 424 programs above).

Three rules:
1. **Declared once.** The regime's method is declared in one place per strategy, its plan: the plan's header line
   `regime-method: <name> <settings>` (for example `regime-method: standard {"trend": {"mean": 200, "hold": 20},
   "agitation": {"swing": 90, "year": 365, "hold": 20}}`), written by step 3's code with the plan and the config, for
   every plan. Today there is one method, `standard`, the rule above; its settings are the rule's numbers, in days
   (converted to bars by the bar size). The config's regime components are built from it. The declaration is what
   would change tomorrow (another method, or other settings chosen by a strategy), nothing else.
2. **Computed once, written in the record.** Step 4 computes, after the engine, for every bar of every coin of the
   record, the coin's trend and agitation states by the declared method (`regime.py`, `write_record`), from the
   coin's price file with the history before the window, and writes them in the record: **two columns,
   `regime_trend` and `regime_agitation`, appended to every window's `bars.csv.gz`**, after the engine's own columns,
   which stay as the engine wrote them; `run.md`'s header names the method (`- Regime method: standard {...}`). Why in
   the bars: the bars are the one table every reader already reads, one row per bar, window by window; a state beside
   its bar needs no join and cannot fall out of step with it; and the bars are rebuilt from the plan with the record,
   so the columns travel with them. Every record holds them, whether its idea names a regime or not (a record always
   says its bars' regimes: one rule). **Why this cannot leak:** a bar's states use closes up to that bar's close.
3. **Read everywhere, recomputed nowhere.** Every later step reads the regime from the columns, through `regime.py`
   (`with_columns`, `in_regime`): step 5 (the model's program reads the columns and never computes a regime; the part
   "the strategy acts in its regime" of the situation check is done by step 5's code from the columns), step 6 (the
   days of the regime: the columns at each day's last bar), step 4's regime measures, step 7's explorations (they see
   the columns in the bars), the chart file (it carries them). A regime is computed only by step 4 and step 3's
   config (the engine's own detector, which acts on it).

4. **A label's later verdict is read after the fact only** (2026-12-02; the section below). It reads closes after
   the bar on purpose: it is never an input to a decision. Its one reader: the "regime or strategy" function
   (`orchestration/regime_or_strategy/`), called by hand, on demand, by the operator or the designer; no step and no
   orchestrator calls it, and no rule, score, admission, ranking or prompt reads what it gives. **Never read
   by steps 3 to 6 (their code and prompts; step 3's config builder), the engine or its wrapper (`trading-bot/`)**:
   `test_regime.py` (`test_no_step_3_to_6_code_nor_the_engine_reads_the_later_verdict`) fails if their code names it
   (`hindsight_`, `HINDSIGHT`, `regime_or_strategy`). It is not written in a record.

**A record made before the contract** (no columns, no method line; 2026-11-30): one rule for every reader: it gets
the columns from step 4's own calculation (`with_columns`: `bar_states`, the standard method, the record's bar size),
in memory, never written back. Why: such a record declares nothing, and the standard method is the only one there has
been since B23, the one step 4 would have written; nothing stored is rewritten; refusing would leave every earlier
record unreadable. A record built before B23 (the market profile's rule) is then read with today's rule, as A18
already read it. Step 4 itself reruns a record that lacks its plan's method line (its keep check compares it). To make such a record hold its columns for good, without rerunning the engine:
`04_backtest/helper/write_regime.py RECORD`, the same writer step 4 calls (`write_record`: the columns, and `run.md`'s
method line after its data line; the designer, 2026-11-30, for the 466 replayed records kept on data branches).

**What the contract does not do:** it does not choose a method (the research may, later, per strategy), nor change the
engine: the columns are written by the workflow's step 4, not by the bot.

## A label's later verdict: regime or strategy (the operator, 2026-12-01 and 02; next steps A23)
(Asked on 2026-12-01: "in the research workflow we do not have a way to see whether the regime or the strategy explains
a bad result"; the standard chosen by `runs/REGIME_OR_STRATEGY_PICTURE_RUN.md`; approved to build 2026-12-02; built by
`runs/REGIME_OR_STRATEGY_TOOL_BUILD_RUN.md`.)

**Business objective, one question: when a result made under a regime label is bad, was the coin not really in that
regime (the regime failed), or was it, and the strategy lost (the strategy failed)?**

**What it is: a coin-day's label held when the same rule, reading the closes from that day to the end of its
confirmation length, gives the same state; it was late otherwise. A result made under a label that held is the
strategy's; a result made under a label that was late is the regime's.** It is the rule's own definition with its
confirmation window read after the day instead of before: **no new number** (the method's own holding length, 20 days,
from its settings), the label in force judged by itself. "Really in the regime" can only be read with later prices: a
label known at the close cannot judge itself.
| Word | What it is |
|---|---|
| **The later verdict of a bar's label**, per element | **held**: the state the rule gives at the bar 19 bars later (its 20 closes from the bar on; 19 days on daily bars, the lengths multiplied by the bars per day otherwise) is the label's; **late**: another state (an agitation still unsettled then, regime unknown, is another state); **undetermined**: the label is `unknown` (regime not ready or regime unknown), or no bar that far is read (the last 19 days of a record) |
| **The elements** | the trend and the agitation, each judged the same way; **the box's label** (both elements, the combined regime): late when either element is late, else undetermined when either is, else held |
| **A coin-day's label** | the coin's regime at the previous close, as a contribution's box reads it (`contribution.md`): the label the position that earned the day was held under |
| **The regime's part / the strategy's part** of a result | its net (points, a sum of contributions) on the coin-days whose label was late / held, each with one standard error read by day (the day's contributions summed; positions held several days make it too small: a floor) |
| **Whose loss it is** (one rule) | a part **loses** when its net is under minus two standard errors; the loss is **the regime's** (only the late part loses), **the strategy's** (only the held part), **both**, or **none beyond noise** |
- **Why the trend and the agitation alike:** the picture read the trend only; the agitation is a regime element of the
  same rule (a state held 20 days), so it is judged by the same rule, with no other number. Its readings are untested
  against any expectation (`runs/REGIME_OR_STRATEGY_TOOL_BUILD_RUN.md`, untested).
- **The calculation:** `regime.py`, `hindsight_verdicts` (the verdicts of a frame of states) and `hindsight_at` (a
  record's bars: the states its method gives at its bar size, the series its columns come from, **cut at the record's
  last bar**). Every name starts with `hindsight_` (`hindsight_trend`, `hindsight_agitation`, `hindsight_regime`), never
  `regime_`, so that no step takes it for the regime in force.
- **Why this cannot leak, and why it must never feed a decision:** a bar's later verdict reads the closes after the bar
  on purpose, to judge its label after the fact. It reads no close after the record's own last bar (a later bar's
  close, the sealed holdout's included, is never read: such a verdict is undetermined). Read after a result is finished
  only (the contract's rule 4): never by steps 3 to 6, the engine or its wrapper.
- **The split of a result** (the function `orchestration/regime_or_strategy/`, its card): any result, a portfolio
  version's contributions or one backtest record alone (as a portfolio of that strategy alone), on its coin-days in a
  box (a position held at the previous close, in a known regime): the two parts and their coin-days, by element, by box
  and by window; and one line saying whose loss it is. On demand only (the operator, 2026-12-02).
- **What it supports:** a loss that is the regime's does not drop an idea for it (the lever is the regime's reading at
  turns, or an idea written for the turn); a loss that is the strategy's says the idea fails where it trades; a box's
  money taken on late labels is money for a turn, not for a specialist of the box. These are decisions for people;
  no rule reads it.

## A result of the regime in force (the operator, 2026-12-01; next steps A19)
**Business objective, one question: which stored results belong to the strategies of today's regime, so that what reads
them (the similarity register, the portfolio) reads one generation of strategies?**

Why: before 2026-11-29 an idea naming a regime ("falling agitated") was confined by the market profile's rule, a state
that changed every 3 to 4 days; the same words now mean the rule above. A result made under the old rule keeps the
regime's name, not its meaning: read beside today's results, two strategies with one name are two different things.

**What it is: a result (a backtest and the verdicts made on it) is of the regime in force when the strategy it
measures acted in the regime as the method in force builds it:**
- **its idea names no regime** (it acts on every bar, whatever the method: nothing in it depends on the regime's
  rule); **or**
- **the config its backtest ran on holds the regime detector the method in force builds for the regime its idea
  names** (each component and each veto step 3's code adds for that regime, `regime.py`, `built_for`).

**A result made under another rule** (the market profile, or a method replaced later) **is of another generation.**
It stays where it is (its plan, record and verdicts are not touched), and what reads one generation does not read it:
- **the similarity register** (`orchestration/ideas_similarities_check/`): such a result is not a book of the
  register; one already there leaves it when the register is compared again (`--all`), its line, comparison and
  returns with it. The register is the one input of the portfolio's versions (`orchestration/combine/`).

Why the config, and not the plan's declaration (`regime-method:`, rule 1 of the contract): measured on 2026-12-01, no
plan on disk declares a method (step 3 writes the line since the contract, after the last run), and the replayed ideas'
plans are the old plans' bytes, word for word (`Regime: ... (common/market_profile.md)`); only their configs differ
(the market profile's `profile_trend`, a 60-day return, against `regime_trend`, the 200-day mean held 20 days). The
config is what the engine acted on: the fact. For a new plan the two agree, the declaration building the config.
**It stays true when the method changes:** a result is compared with what the method in force builds at the time of
reading; the day the method or its settings change, the results of the previous one leave by the same rule, with no
list and no edit. (Open, if a strategy may one day choose its own method: "the method in force" becomes "a method the
workflow builds", `METHODS`; today there is one.)

## A plan made under the old state (the operator, 2026-12-02; next steps A21)
**Business objective: a person reading a stored plan sees at once that its regime's name meant the old state.**
The 479 plans written before 2026-11-30 that name a regime were confined by the market profile's state, which changed
every 3 to 4 days (the list: `topics/57_review/regime_retest/order.json`). Each carries one line in its header, rule 1
of the contract's own field: `regime-method: old-state (the market profile's changing state, before 2026-11-30)`.
Nothing else in them changes, nothing is moved or removed. Plans naming no regime, and every plan made since, carry no
such line (step 3 writes the method in force).
- **What the line is for:** reading. Which results belong to today's regime is decided from the config (above, "A
  result of the regime in force"), not from this line.
- **How the tools read it:** `regime.py`'s `declared_method` knows the retired name (`RETIRED`); a reader asking for
  the coin's regime on such a record gets it by the method in force, as for any record made before the contract.
- Written once by `runs/old_state_mark/mark.py` (`runs/OLD_STATE_MARK_RUN.md`).

## A regime's measures, after a backtest
Computed from a backtest's record (its regime columns, the contract above), for every backtest, by one shared calculation (`regime.py`, `record_measures`),
written by step 4 at the end of the backtest's `run.md` and in `regime_measures.json` beside it (it also answers topic
4, "record the regime detector's values"). Read on the record's coin-days (the position at each day's close, as the
boxes read them) and each coin's daily regime that day; per element (the trend, the agitation, the combined regime):
| Measure | What it says |
|---|---|
| Time in each regime | the share of the record's coin-days in each state, `unknown` (regime not ready or regime unknown) included |
| How long a regime lasts | the median and the mean length of a state's periods, in days, cut at the windows' edges; the number of periods |
| False changes | the share of changes followed by a change back within the rule's holding length (20 days) |
| The strategy in each regime | its days in a position and its mean return a day there (the next day's return of the position held at the close) |
Readable by steps 5, 6 and 7 (is the strategy acting where its idea says, and earning there?) and by the portfolio. No
gate, no verdict. On bars other than daily, the measures read the record's columns at each day's last bar.

## Terms built on it (carried over from `market_profile.md`, the word "profile" becoming "regime")
- **An idea's regime:** the regime an idea names as the place its effect lives ("in a falling, agitated market, a
  sharp one-day fall rebounds over the next two days"). At most one. It names only what the idea's theory implies: its
  trend and its agitation (one of the six regimes), or its trend only ("in a choppy market": calm or agitated), or its
  agitation only ("in an agitated market": any trend). An idea that names none acts in every regime.
- **The days of a strategy's regime** (operator, 2026-11-30; topic 58, A18): for each coin, the days the coin is in
  the regime the idea names (its trend, its agitation, or both: the record's columns at the day's last bar), whether the strategy holds a position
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
  with no regime, not ready or unknown, is in no box). **Its times the market:** that presence divided by the market's own share of
  the regime over the same coins and dates (about 1: it does not choose that market; well above 1: it does). Used by
  the combination step (`orchestration/combine/card.md`).
- **The days of a shared box** (operator, 2026-12-01; the combination's rule 4): two strategies placed in the same box
  (or boxes) are compared only where they both can trade. Those days are, for each strategy, its coin-days whose regime
  (the coin's regime at the day's close, read from the record's columns: `boxes.day_regimes`, the one reader) is the
  regime of a box both strategies are placed in. Each strategy's **daily return on them** is the mean, over its coins
  kept that day, of each coin's return from the previous close to the day's close; the days compared are those on
  which both strategies have such a return. Why: with a stable regime, two strategies of different boxes never trade
  the same coin-day, and two strategies sharing a box compete only on that box's days; on every other day their
  returns say nothing about whether they are one bet. Why this cannot leak: finished records read after the fact.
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
  - **A run's target box** is chosen by the money left (`direction.md`); only when the last portfolio version has no
    analysis is it chosen from the map (`target_box.md`), counting only the strategies whose idea names the box's
    regime exactly (a cell here also holds those whose idea names a wider regime).
- **The books built before B23** were built with the market profile's rule (their plans' `Regime:` line still points
  to `market_profile.md`); their idea's named regime is read with the same words, and their presence in a box with the
  rule above.

## What this definition does not do
It does not say what earns in a regime (the research does), nor how a portfolio shares its money between regimes
(`orchestration/combine/card.md`).
