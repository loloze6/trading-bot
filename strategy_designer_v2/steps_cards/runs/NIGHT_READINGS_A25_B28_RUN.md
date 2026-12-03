# Night readings A25 (a), A25 (c), B28 (2026-12-03/04): unknown-regime days, closing days, how a regime's name is read (written before the measure)

**Asked by the designer (2026-12-03, overnight, unattended), for the operator's 9:00 Paris reading.** Readings of
files only: no rule, prompt or card changed, nothing in `trading-bot/`, no new portfolio version, no final coin, no
backtest, no model call. Portfolios read: **v8** (the traded one, final test made) and **v11** (the latest,
`orchestration/combine/portfolios/INDEX.md`), on their common records (the 25 portfolio coins). Scripts and outputs:
`runs/night_readings_a25_b28/`.

## Purpose
Three questions, each the operator's to decide on later:
1. **A25 (a):** how many of the portfolio's coin-days have no regime ("no box"), why (the 200-day mean's warm-up, the
   agitation's 475 days, an agitation that has not settled, a missing previous day, other), how much of the return and
   the risk sits on them (by year and coin), and is it a part of the strategy or an artefact of the record? What does
   it mean for the live bot (`live_preparation/`, stage 2: the bot needs the same warm-up)?
2. **A25 (c):** what the group "no position at the close" is in the records (a coin-day whose previous close shows no
   position, yet the value moves), how much it costs, and why (costs, an exit rule that sells after the move, a timing
   convention). A real cost of the strategies, or a measurement convention?
3. **B28 (prepare the operator's decision; change nothing):** how the regime's names are read in the workflow's texts
   (the writer's prompts in `02_ideation/`, the step 7 lines' prompts, the briefs in `01_brief/briefs/`, the ideas of the
   last 3 days); how many places read a name like "falling" as "will keep falling" (5 real quotes); beside each regime,
   the 25 coins' next-20-day return distribution (the forward picture); then a draft wording, a proposal only.

## Words (fixed before any number)
- **A coin-day of the portfolio, its contribution, its group:** `common/contribution.md`, as `portfolio_analysis`
  computes them (`analyse_portfolio.contributions`, imported unchanged). **No box:** the coin's regime at the previous
  close is unknown, or not read. **No position at the close:** a known regime, but the strategy's position at the
  previous close is zero.
- **Why a coin-day has no box** (one cause each, first that applies): (1) *no previous day in the record* (the first
  day of a window, or a missing day); (2) *trend warm-up*: fewer than 220 days of the coin's history at the previous
  close; (3) *agitation warm-up*: fewer than 475; (4) *agitation unsettled*: the swing crossed its median within 20
  days; (5) *other* (whatever is left; it is named if not empty). Read from the coin's daily price file and the
  record's columns; nothing recomputed in place of the record's own states except to name the cause.
- **Risk** on a group: its share of the portfolio's daily variance (the covariance of the group's daily sum with the
  portfolio's daily return, over the portfolio's variance: the shares add up to 100 %).
- **A closing day** (A25 c): a coin-day in "no position at the close" whose previous day the strategy held a position
  (the day after the position is set to zero). Its parts: the move between the last close held and the exit price,
  and the cost, read from the record's trades (`chart_trades.csv.gz`) and values.
- **"Read as will keep falling"** (B28): a sentence that infers the future direction or the persistence of the move
  from the regime's name (e.g. "falling, so it will keep falling", "short the downtrend while it lasts" used as the
  reason a position earns), as against a sentence that uses it as the place the idea acts. Counted by hand on a
  search of the regime words; every counted place listed in a file.
- **The forward picture:** for each of the 25 coins and each day whose regime is known at the close, the coin's
  return from that close to the close 20 days later; by regime: count, mean, median, share above 0, the 10th and 90th
  percentiles. Read on the research windows only (the windows of `research_2016.json`), never the holdout.

## Expected outcomes
| # | Outcome | Shown by | What it would mean |
|---|---|---|---|
| a1 | Most "no box" coin-days are warm-up (the first 220 or 475 days of a coin), and their money comes from a few young coins | the cause table, by coin | an artefact of the record: the strategies trade there because the books naming no regime act whatever the regime; the live bot needs 475 days of history per coin to label a day; the box tables should show the warm-up apart |
| a2 | Most are "agitation unsettled" days on old coins (the swing crossing its median) | the same table | a real part of the market (turns of agitation) that no box describes: the regime's rule leaves a large share unlabelled; it is a property of the rule, not of the data |
| a3 | Most are "no previous day" (the windows' first days, gaps) | the same | a measurement artefact of the reader; small to fix in the reader |
| c1 | "No position at the close" is mostly the exit's cost (the cost of selling, charged on the day after the close shows zero) | the closing-day parts | a measurement convention (the record shows the target position at the close, the trade fills on the next bar): a real cost of trading, wrongly put in its own group; it belongs to the box of the position closed |
| c2 | It is mostly a price move after the decision (exit at the next open, price moved against the position) | same | a real cost of the exit timing (selling after the move) |
| c3 | It is mostly intraday entries on 4h/1h books (the card's stated limit) | the split by bar size | the group is right by definition; nothing to change but the wording |
| b1 | Few places (under 5) read a name as a forecast; the prompts define it as where the coin has been | the census | B28 is a note; the regime card's wording is enough |
| b2 | Many places (5 or more) read it as a forecast | the census | the prompts and the theme note need the definition said where the name is used |
| b3 | The forward picture is about the same in every regime (next-20-day mean above 0 in "falling" too) | the forward table | the name says nothing of the next 20 days; a forward measure beside the label would show it at once |
| b4 | "Falling" has a clearly lower forward return (mean or median under 0) | same | the name does carry some forward information; the wording must say how much, not deny it |

## Method
`runs/night_readings_a25_b28/` (scripts and their outputs; every number below is in a `.json` or `.csv` there):
| Script | Reads | Writes |
|---|---|---|
| `a25a_no_box.py v8 v11` | the version's contributions through `analyse_portfolio.contributions` (imported unchanged: the same groups as `portfolio_analysis/<v>/`), the records' regime columns at the previous close, each coin's first day in its price file | `a25a_<v>.json` |
| `a25a_agreement.py v8 v11` | the same contributions, by the books' bar size | `a25a_agreement_<v>.json` |
| `a25c_no_position.py v8 v11` | the same, with each coin-day's position at the previous close and at the close (`analyse_portfolio.book_coin_days`, unchanged) | `a25c_<v>.json` |
| `b28_forward.py` | the 25 portfolio coins' daily closes, `regime.coin_regime` (unchanged), the research windows; no close after the last research window | `b28_forward.json` |
| `b28_census.py`, `b28_claims.py`, `b28_name_as_forecast.py` | the prompts, the 254 briefs, the 7 runs of the last 3 days (91 briefs, 310 ideas), all 2,407 idea files for scale | `b28_census.csv`, `b28_claims.csv`, `b28_name_as_forecast.csv` |
Check: the contributions sum to the version's sum of daily returns (v8 211.6 points, v11 214.8, as their analyses).
Nothing was changed outside `runs/`; no backtest, no model call; no final coin, no holdout file read.

## Readings
(2026-12-04, about 00:45 Paris.) v8 and v11 give the same picture to the decimal on every reading (v11 adds one
book, +3.1 points); the tables show v8, the traded version, with v11 where it differs.

### 1. A25 (a): the coin-days of unknown regime ("no box")
**Outcome: a1 and a2 together, half each; not a3.** The "no box" money is real trading money of the books that name no
regime (they trade every day, labelled or not); the label is missing, not the strategy. Half of it sits in the coins'
first 475 days (warm-up: an artefact of a ten-year record of young coins, which the live bot will not meet on these 25
coins); half in "agitation unsettled" days, a permanent hole of the rule (about 1 coin-day in 5 today).

**The money and the risk** (points: sums of contributions, `common/contribution.md`)
| | v8 | v11 |
|---|---|---|
| The portfolio's sum of daily returns | 211.6 | 214.8 |
| On "no box" coin-days | **67.3 (32 %)** | 67.3 (31 %) |
| "No box"'s share of the portfolio's daily variance (risk) | **29 %** | 28.5 % |
| Sharpe of the portfolio / without the "no box" contributions / the "no box" part alone | 2.16 / 1.94 / 1.71 | 2.15 / 1.93 / 1.71 |
| Portfolio coin-days whose regime is unknown | 16,549 of 55,782 (30 %) | same |
So "no box" earns in proportion to its days (30 % of the coin-days, 32 % of the money, 29 % of the risk), at a Sharpe
close to the rest: nothing special happens there, the label is just absent.

**Why the regime is unknown** (one cause per coin-day, the first that applies; v8)
| Cause | Book coin-days | Points | Share of "no box" money |
|---|---|---|---|
| Agitation unsettled (the 90-day swing crossed its median within 20 days; the coin has 475 days or more) | 117,507 | **+33.8** | 50 % |
| Agitation warm-up (fewer than 475 days of the coin's history) | 50,896 | +17.0 | 25 % |
| Trend warm-up (fewer than 220 days) | 11,754 | +15.5 | 23 % |
| No previous day in the record (a gap) | 96 | +0.9 | 1 % |
| Other | 0 | 0 | 0 |
On the market (the 25 coins, every research day from each coin's 90th, 57,813 coin-days): **31.5 % unknown**: 16.4 %
agitation unsettled, 10.1 % agitation warm-up, 5.0 % trend warm-up. An unsettled stretch lasts 19 days (median; 90th
percentile 43; 378 stretches). The warm-up is gone by 2026 (0 coin-days), the unsettled part stays: **21.5 % of the
coin-days in 2024, 20.1 % in 2025, 23.0 % in 2026.**

**By year** (v8, points; "no box" / all): 2016 5.1 / 21.3; **2017 22.3 / 47.5** (warm-up 14.1 of it); 2018 4.4 /
10.0; 2019 3.8 / 15.3; 2020 7.3 / 37.7; 2021 8.7 / 30.1; 2022 0.9 / 3.7; 2023 4.5 / 19.6; **2024 10.9 / 24.7** (9.1
unsettled); 2025 1.1 / 0.2; 2026 -1.8 / 1.6. Warm-up money: 32.5 points, 28.1 of them in 2016 to 2021.
**By coin** (v8, "no box" points, of which warm-up): ETH 12.5 (5.4), XMR 9.0 (8.3), LTC 8.4 (0), XRP 7.4 (4.0), DOGE
6.4 (3.2), ZEC 5.2 (2.6), ADA 3.9 (1.2), BTC 2.9 (0); the 17 others under 2.5 each. Not "a few young coins": the old
coins (LTC, BTC, ETH) carry the unsettled part.
**By book:** all of it from the 13 books that name no regime (largest: 001-01 RSI continuation +19.6, 018-05 hourly
plunge +13.4, 032-01 calm-chop continuation +8.1); the books naming a regime have 0 there (they are flat, as built).

**Found on the way (not asked; a topic, nothing changed):** the hourly and 4-hour books' records carry the regime
computed on their own bars (the 200-day mean of hourly closes, held 480 bars), which differs from the daily regime on
**21 % of the 1h books' coin-days and 17 % of the 4h books'** (v8: 78,474 of 99,140 and 27,502 of 33,330 the same).
The analysis puts their days in boxes by that hourly regime, so one coin-day can sit in two boxes across books.

**What it means for the live bot (stage 2, `live_preparation/00_plan.md`):**
- The books naming no regime (13 of v8's 15) trade whatever the label: they need no regime warm-up, only their own.
- The books naming a regime (2 in v8) hold no position until the coin has **475 days of daily history** (220 for the
  trend alone) and then on about **1 day in 5 they are flat because the agitation is unsettled**. The bot must load
  the history the backtest loads (`05_mock_paper_trading.md` already says "up to 950 days for some strategies").
  On the 25 coins every one has more than 475 days today (the youngest, TAO, starts 2024-07-01), so the live bot will
  not meet the warm-up part of "no box"; it will meet the unsettled part.
- So the research record's "no box" share (30 %) overstates what live trading will see (about 20 %): the warm-up
  is a property of a ten-year record that starts with young coins.

**Recommendation (one):** split "no box" in the analysis's tables into its two causes, **warm-up** and **agitation
unsettled**, as information (`portfolio_analysis`, part 2; the card first). Gain: the operator reads at once that half of
it does not recur live and half is the rule's permanent blind spot; effort: one column, one rule in
`common/contribution.md`; risk: none (no gate). Whether a 20 % blind spot is acceptable for the regime specialists
(e.g. a third agitation state, "turning") is a separate question for the operator: noted, not proposed.

### 2. A25 (c): "no position at the close"
**Outcome: c1, with one correction of the premise: these are the days a position is opened, not closed.** The group
is the cost of entering a position, charged on the day of the entry, when the previous close shows no position. A real
cost of the strategies; its place in its own group is a convention of the contribution's box (read at the previous
close).

**How a daily book records a trade** (a real record, `night9_fallcalmfade_run`, 074-01, AAVE, w17):
| Day | Close | Position at the close | Value | What happened |
|---|---|---|---|---|
| 2021-05-29 | 297.99 | 0 | 1000.000 | flat |
| 2021-05-30 | 324.83 | -0.2547 | **999.659** | the short is taken at this close; its cost (0.034 % of the book, 0.13 % of the position) is charged today |
| 2021-05-31 | 382.90 | 0 | 953.738 | held over the day (-17.9 % x -0.25), closed at this close |
On 05-30 the previous close shows no position, so the day goes to "no position at the close" with -0.034 %: the
entry's cost alone. On 05-31 the previous close shows the short: the day, the move and the exit's cost, sits in the
short's box. A closing day is in its box; an opening day is not.

**What the group holds** (v8; v11 in brackets)
| Part | Coin-days | Points | Negative |
|---|---|---|---|
| Daily books, entry days (pure cost: 0 of 16,010 positive) | 16,010 | **-7.96** (-8.24) | 100 % |
| 1h books, entry days (entered during the day: their first hours' move and cost) | 2,568 | +0.68 | 72 % |
| 4h books, entry days | 1,449 | +0.74 | 59 % |
| Flat both closes, value moved (a trade opened and closed within the day) | 162 | -0.29 | |
| **Total "no position at the close"** | | **-6.84** (-7.12) | |
The cost of an entry: median **0.134 %** of the position (10th to 90th percentile 0.055 % to 0.232 %; 22,587 daily
entries). Every daily entry's cost, wherever it falls: -10.9 points (1.8 of them in "no box"); the exit costs, at the
same rate, about -11.3 points, sit inside the boxes. **Not c2** (no exit timing: an exit is in its box) **and not c3**
(the intraday entries net +1.4 points). Why "-6 to -19 in every variant": a variant with more strategies trading more
often pays more entry costs.

**Recommendation (one):** **put an entry day in the box of the position it opens** (one rule for every coin-day: the
side is the position held at the previous close, or, when there was none, the position at the day's close; the regime
stays the previous close's). The group then holds only intraday round trips (-0.3 points). Gain: the boxes carry their
full cost (entry and exit), the unexplained line disappears; effort: one rule in `common/contribution.md` and
`analyse_portfolio.weighted`, a rerun of the analyses (the box reader `boxes.py` reads positions at the close already);
risk: the boxes' money falls by about 7 points in all, the direction's supply moves with it. The operator decides.

### 3. B28: how the regime's names are read
**Outcome: b3 for the forward picture; between b1 and b2 for the texts (few sentences make the name itself the forecast,
many ideas bet on the name's direction, and no text says what the name does not mean).**

**The forward picture** (25 portfolio coins, every research day with a known regime; the coin's return from the close
to the close 20 days later; 20-day spans overlap, so the counts are not independent cases)
| Regime at the close | Coin-days | Mean | Median | Share above 0 | 10th pct | 90th pct |
|---|---|---|---|---|---|---|
| rising calm | 5,142 | +3.5 % | -1.4 % | 45.7 % | -19.7 % | +28.1 % |
| rising agitated | 7,235 | +4.1 % | -1.3 % | 47.3 % | -26.3 % | +38.9 % |
| choppy calm | 5,729 | +1.9 % | -1.7 % | 45.4 % | -21.5 % | +25.3 % |
| choppy agitated | 3,240 | +2.5 % | -0.1 % | 49.8 % | -21.0 % | +24.8 % |
| **falling calm** | 12,435 | **+1.7 %** | -1.3 % | 46.8 % | -21.8 % | +28.7 % |
| **falling agitated** | 5,381 | **+4.3 %** | **+2.2 %** | **55.6 %** | -19.0 % | +30.6 % |
| unknown | 18,151 | +5.9 % | -2.2 % | 45.4 % | -26.0 % | +40.9 % |
| **By trend: rising / choppy / falling** | 17,373 / 12,715 / 24,310 | +5.0 / +2.9 / **+1.9 %** | -1.5 / -1.7 / **-1.1 %** | 46.5 / 45.9 / **47.4 %** | | |
- **"Falling" says nothing of the next 20 days that "rising" does not:** the median is a little under 0 in every
  regime (a skewed market: most 20-day spans lose a little, a few gain a lot), the mean above 0 in every regime, and
  the share of rises is 46 to 47 % in all three trends. "Falling agitated" is the regime most often followed by a
  rise (55.6 %).
- Against the same day's market (the mean of the 25 coins' next 20 days): falling -0.1 %, rising -0.4 %, choppy
  +0.2 % (means): the label does not separate the coins either.
- Coin by coin, the mean next-20-day return in "falling" is above 0 on **21 of 25 coins** (rising: 15 of 25).
- What does move it is the year, not the label: "falling" days were followed by -3.2 % (2018), -2.9 % (2022), -2.4 %
  (2026) and +16.4 % (2020), +11.8 % (2021), +6.8 % (2024) (means).
- The next day (as `SHORT_IDEAS_PICTURE_RUN.md`): above 0 in every regime; falling calm the lowest (+0.005 %).

**The texts: the census** (every place listed in the `.csv` files; regexes then read by hand; a regex misses some
wordings, so the counts are floors)
| Texts | Files | Naming a regime | The name itself as the forecast ("in a falling market, a coin keeps falling") | A claim of continuation in the name's direction (after a signal: "a coin that has fallen over three days keeps falling") |
|---|---|---|---|---|
| Prompts (steps 1, 2, the 7 lines, 07_common) | 11 | 3 sentences, as examples of the `regime:` line | **0** | 0 |
| The regime card, pasted into steps 1, 2 and 7 (`{{REGIME}}`) and the box's theme note (`target_box.box_note`) | 2 | throughout | 0; but neither says what the name does **not** mean | |
| Briefs (`01_brief/briefs/`) | 254 | 148 | **2** | 13, read by hand, of about 129 that name falling or rising (10 falling, 3 rising) |
| Ideas of the last 3 days (7 runs) | 310 | 310 (header) | **1** | 36 (20 of 78 falling, 16 of 150 rising) |
| Every idea file, for scale | 2,407 | | 3 (the one above, and two of `night7_panic_run`, 038-01 and 038-02: "In a rising market, a coin keeps rising") | 55 file names say "keeps falling" or "keep falling" |
Five real examples:
1. Brief `058_quiet-volume-calm-decline-continues`: "In a falling, calm market, **a coin's decline carries on**, and the
   more it has fallen over the past weeks, the more it keeps falling over the next days."
2. Brief `060_volume-dry-up-extends-downtrends`: "In a falling market, calm or agitated, **a coin keeps falling over
   the following days**, and it falls further the more its trading volume over the past month has shrunk".
3. Idea `loop20261203b_r05_run/038-01.g2` (last 3 days): "In a rising, calm market, **a coin keeps rising over the
   next 3 days**, more so the larger its 3-day return".
4. Brief `040_calm-downtrend-falls-keep-falling` (followed in `night20261203_r04_run`): "In a falling, calm market, a
   coin that has fallen over three days keeps falling over the next three days."
5. Idea `night20261203_r04_run/074-02.b1.b1.b1.b1_quiet-stretch-keeps-falling`: "In a falling, calm market, when a
   coin's close sits below its 20-day average ... it keeps falling over the next 5 days".
Where the reading comes from (my reading, not measured): the regime card describes a regime by "which way it has been
going" (right) but also as "a bull, a bear or a sideways market" and "buying a dip works while a coin is rising, and
loses while it is falling", the market's usual words, which carry a forecast; the box note tells the writer "falling
calm markets, short positions" with no word on what "falling" means. A run on a "falling ... short" box can then only
write "falling, and short", i.e. a bet that the fall goes on (the night of 2026-12-02/03: 93 short ideas, 0 paying).

**Draft wording (a proposal only; nothing changed)**
- *The regime card* (`common/regime.md`, "What a regime is", after the table of states), one paragraph:
  > **A regime's name says where the coin has been, never where it goes.** "Falling" means: the coin has closed under
  > its 200-day mean for the last 20 days. It does not mean the coin will keep falling: on the 25 portfolio coins, the
  > next 20 days after a "falling" day rose as often as after a "rising" day (47 % against 46 %; mean +1.9 % against
  > +5.0 %, median -1.1 % against -1.5 %; `runs/NIGHT_READINGS_A25_B28_RUN.md`). An idea that bets the move goes on
  > needs a reason of its own beyond the name, and its test says whether it holds.
  And in "Business objective", replace "buying a dip works while a coin is rising, and loses while it is falling" by
  a wording that names a past result, not a law: "an idea can work in one kind of period and fail in another".
- *The theme note* (`target_box.box_note`), one sentence after "This research is about one regime and one side":
  > The regime is where the coin has been (its trend and swing over past months), not a forecast: a {side} position
  > in a {regime} market earns only when the idea's own signal says the next move is {down/up}; the regime's name does
  > not say it.
- *A forward measure beside the label:* **I recommend a fixed table in the regime card** (the one above, measured once
  on the research windows, with its date), **not a measure computed for each bar or each run.** Why: the question
  is what the name means, and a fixed table answers it in the one place every writer reads; a per-bar forward measure
  would read closes after the bar (lookahead if anything ever used it) and would be one more number for the writers
  to fit. The table is a fact about the research period, in no rule, no score and no gate.

## Recommendations, one per reading (the operator decides; nothing built)
| Reading | Recommendation | Gain | Effort | Risk |
|---|---|---|---|---|
| A25 (a) | Split "no box" into warm-up and agitation unsettled in the analysis (information) | half of the "third" is seen not to recur live | one rule in `contribution.md`, one column | none |
| A25 (c) | Put an entry day in the box of the position it opens | the "unexplained" -7 points become the boxes' entry costs | one rule, the analyses rerun | the boxes' money and the direction move by about 7 points |
| B28 | The regime card's paragraph, the box note's sentence, and the fixed forward table in the card | writers stop reading "falling" as "will fall" | wording only (prompts read the card) | an operator's prompt change: to rerun one night to see the ideas change |
Found on the way, for a topic card if the operator wants it: the hourly and 4-hour books' regime differs from the
daily one on 17 to 21 % of their coin-days.

**Cards' tests:** `VENV_PYTHON -m pytest -q strategy_designer_v2/steps_cards` on this branch: 343 passed (8 min 25 s;
venv `/home/user/venv` created from `trading-bot/requirements.txt`). Nothing refused by a permission check during the night.
