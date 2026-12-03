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
(filled after the measure)

## Readings
(filled after the measure)
