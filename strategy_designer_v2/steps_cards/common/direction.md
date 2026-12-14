# A run's direction: where, and with what kind of idea, the next run searches

(Shared definition. **Status: in force since 2026-11-30 (topic 59, B24; the operator's decisions of 2026-11-30;
built, `runs/B24_BUILD_RUN.md`; awaiting the designer's proof).** It extends `target_box.md` (in force) and does not
sit beside it: one rule, one flag (`run_brief --target-box`), one file kept by the run (`target_box.json`), one theme
note. The operator, 2026-11-30: "With these three (box / category / period) we could cross check and give a direction
for further research workflow runs"; "Writer can be told and would know what it means. But we keep the way that it
also can be told one of them only or none". Code: `common/target_box.py`; the analysis that recommends it:
`orchestration/portfolio_analysis/`.)
**Changed 2026-12-02 (the operator's decision; `runs/DIRECTION_BY_MONEY_BUILD_RUN.md`): the box and the kinds are
chosen by the money, no longer by the market's days and the strategies named** (below, "The rule"). **And the same day
(topic 60): a box's money left is divided by (1 + its failed tries)** (below, "The failed tries";
`runs/RESEARCH_LOOP_BUILD_RUN.md`).
**Changed 2026-12-03 (the operator's decision; `runs/DIRECTION_EVERY_WINDOW_BUILD_RUN.md`): the money is read on every
window, the days step 6 judges a book on, no longer on the weak windows only** (below, "The days read").
**Changed 2026-12-04 (the operator's decision; `runs/NIGHT_FIX_ROUNDING_REGIME_SOURCE_RUN.md`): a box's need
reads each coin-day in the coin's daily regime, whatever books the version holds** (below, "A coin-day's box"). Before,
the need took the regime of the first book holding the coin-day, so it moved when books came and went (a 4-hour or
hourly book reads the regime at its own bar size).
**Added 2026-12-04 (topic 61; the operator: "try it and observe it, alternating"; `runs/LOOP_ALTERNATING_VARIETY_BUILD_RUN.md`):
a third optional part, the kinds the portfolio lacks, given to a variety run** (below, "A variety run").
**Added 2026-12-10 (R4, the operator's frame for the reasoning layer; branch `night20261210_layer_r4`): a research
direction, the reasoning layer's one output: a theme and a box for `run_brief`, ranked by the gap it targets** (below,
"A research direction").

## Business objective, one question
**Where should the next run search, and with what kind of idea, so that what it finds fills what the portfolio lacks
where it does not pay?**

## What a direction is
**A run's direction is up to two parts, each optional: a box (a regime and a side, `regime.md`), and kinds of idea (a
source of return, a horizon: `idea_category.md`'s questions 2 and 4).** A run's target box (`target_box.md`) is its
first part. A run can be given both, the box only, the kinds only, or neither (a run as before).

## The rule that recommends it: the money left (since 2026-12-02; on every window since 2026-12-03)
**Business definition first.** A box is worth searching when **there was money to take there and the portfolio did not
take it**, on the days a strategy found there will be judged on. This is the standard reading of **performance attribution against a benchmark**: the benchmark is a full
position on the box's side, held on every coin-day the portfolio trades that falls in the box; what the portfolio
earned there is set against it; the difference is **the money left**.
| Word | What it is, in plain words |
|---|---|
| **A box's need** | the money a full position on the box's side would have made **over every window** on the portfolio's coin-days in the box: on each such coin-day, the coin's return (holding's, close to close) signed by the side (long: as is; short: its opposite), divided by the day's number of coins, as a contribution is counted (`contribution.md`); summed, in points |
| **A coin-day's box** | **for the need: the coin's daily regime at the previous close** (`regime.md`'s rule computed on the coin's daily closes, as the contract computes a daily record's columns; `boxes.daily_regimes`): a fact of the coin, the same whatever books the version holds, the same for a coin-day traded by a daily, a 4-hour or an hourly book. **For the supply: each book's contribution in the box its record reads** (`contribution.md`: its regime at the previous close, at its bar size, and the side held then). On a daily book's coin-day the two are the same box; on a 4-hour or hourly book's coin-day they can differ (the contract computes a record's regime at its bar size): on v11, 3,027 of 89,203 contributions in a box, 4.4 points of 154.6 (`runs/NIGHT_FIX_ROUNDING_REGIME_SOURCE_RUN.md`) |
| **A box's supply** | what the portfolio already takes there: the version's contributions in the box (`contribution.md`: the coin's regime at the previous close, the side of the position held then), **every strategy, whatever regime its idea names** |
| **A box's score** | **need minus supply: the money left**, in points |
| **The days read** | **every window** of the last portfolio version: the days step 6 judges a book on (each book on the days of its regime, A18), so the direction and the judge speak of the same money |
| **The weak windows** (`period.md`) | no longer in the score. The same rule read on them alone is **shown beside, for reading** (`direction.json`, `with_weak_windows_only`: its box and its twelve rows; `analysis.md`, part 6, after the ranked list): where the portfolio is weak, which a hedge would serve (topic 58) |
- **The highest score wins.** **Ties** (scores equal to the hundredth of a point, as recorded): the larger need (more
  money there), then the map's order. **No box is recommended when the highest score is 0 or less** (the portfolio
  already takes all the money there was, in every box); the analysis says so ("No box recommended", `direction.json`
  with no regime and its reason) and `auto` then gives the run no box. One rule for every case.
- **The kinds inside the chosen box, by the same logic.** For each value of question 2 (source of return) and of
  question 4 (horizon): **score = the box's need minus what the portfolio's strategies of that kind took in the box**
  (a strategy counts in each value its recorded category holds, as in the supply's counts). The values tied at the top
  score are **all named** (a value no strategy of the portfolio holds took nothing: they tie at the box's need). "No
  source named by the config" is a count, never a recommended kind. **Why the box's need and not its money left:** the
  money left already subtracts every kind's take; subtracting one kind's take from it again would count that take
  twice. The ranking of the kinds is the same either way (the box's term is common to every value).
- **No box: no kinds** (there is no box to read them in).
- **Why this rule (the finding of 2026-12-02,** `runs/REGIME_OR_STRATEGY_PICTURE_RUN.md`, "Q1"): the rule before it
  (score = the market's share of the regime's days / (1 + the strategies naming the regime exactly)) said "falling calm,
  long" on v6, on the one-generation portfolio and on v8. A full long there lost **-149 points** in the falling-market
  windows; the short side made **+149**. Two words were at fault: (1) **need** counted days, the same for both sides,
  so the side was chosen by supply alone; (2) **supply** counted strategies by the regime their idea **names**, while
  the need and the losses are counted by the regime **of the coin-day**: v6's falling calm short was served (+23.0
  points in the falling-market windows) by a strategy naming no market (074-01.b1.d2), which the count did not see.
  Read in money, both are fixed: the need has a sign (a side), and the supply is what the portfolio really earns in the
  box. On the picture's numbers it points at **rising agitated, short** for v6 (need +14.8, taken +0.7) and **falling
  calm, short** for the one generation (+39.6, +2.5); the build's proof (`runs/DIRECTION_BY_MONEY_BUILD_RUN.md`)
  reruns both and v8.
- **Why every window (the finding of 2026-12-03,** `runs/SHORT_IDEAS_PICTURE_RUN.md`; the operator's decision the
  same day): read on the 6 weak windows of v8 (falling-market windows), the rule sent the night's 4 loop runs to short
  boxes (falling calm short +40.3 points of need, rising agitated short +19.3, choppy calm short +15.9, rising calm
  short +6.9); they tested 93 short ideas: 0 paying. Over all past records short ideas pay 4.8 % of the time (24 of
  503) against 30.4 % for long (221 of 727), and never outside a falling regime (0 of 116). The cause is crypto's
  upward drift: in every box, even falling calm, the coins' mean next-day return over all windows is above 0, so a
  full short loses on the days a book is judged on. The word at fault was **the days read**: the need was read on
  days the judge does not judge on alone. Read on every window, the rule points to **rising agitated, long** on v8
  (the build's proof, `runs/DIRECTION_EVERY_WINDOW_BUILD_RUN.md`). A short box comes back only where a full short made
  money over every window.
- **Not in this rule; a possible later use, not adopted (the operator, 2026-12-02):** a box's money is of two kinds,
  made while the regime label held (a specialist of the regime can take it) or while it was late (only a better reading
  of the regime, or an idea for the turn, can). The "regime or strategy" function (`orchestration/regime_or_strategy/`)
  splits a version's results so, on demand; the direction neither reads nor shows it. Counting it in the direction, or
  showing it beside the score, would need the operator's go.
- **Shown beside the score, never in it** (visibility, unchanged): for each cell, the ideas tried (a step 5 verdict),
  confirmed, paying, in the portfolio, named exactly; so an **empty cell** (nothing tried) is told apart from a **cell
  tried and failed** (tried, none paying). The tried ideas whose plan names no regime, or whose side is not known, are
  counted apart (not placed).
- **The days it replaces** (2026-12-02 to 2026-12-03): the need and the supply read on the weak windows of the last
  version (every window when none was weak); the rest of the rule unchanged.
- **The rule it replaces** (2026-11-30 to 2026-12-02): score = need / (1 + supply), need the market's share of the
  regime on the weak windows, supply the proven and profitable strategies naming the regime exactly, on the side; the
  kinds by the same count. `target_box.md`'s rule (the shares on every window) stays only for `auto` when the last
  version has no analysis.

## The failed tries: a box tried without success ranks lower (topic 60; the operator, 2026-12-02)
**Business definition first.** The money left says where the portfolio lacks money; it does not say whether the research
already tried there and failed. Without it, an unchanged portfolio gives an unchanged direction, and runs chase one box
forever (falling calm long: 9 ideas tried, 0 confirmed, before 2026-12-02).
| Word | What it is, in plain words |
|---|---|
| **A box's failed tries** | the ideas tried in the box whose book did not become a candidate of the last version. **Tried and placed** as the visibility table places them (`portfolio_analysis`, `tried_ideas`): a step 5 verdict and a config; the plan names the box's regime exactly; the idea's side is the box's, or both (counted on each side). **A candidate** (`orchestration/combine/card.md`): a paying book with a common record, as listed in the last version's `portfolio.json` |
| **The direction's ranking** | each box's score (the money left) divided by (1 + its failed tries), to the hundredth; highest first; ties to the larger need, then the map's order (the ties above) |
- **`auto`'s box is the first of the ranking whose divided score is above 0** (dividing never changes a sign: no box when
  no money is left, as before). With no failed try anywhere, the ranking is the money's order: the same box as before.
- **Read when the box is chosen, not when the version is analysed:** a run that adds no candidate makes no new version
  (`combine`'s rule), and its tries must still count. No new record: the counts come from the tried ideas' files and the
  last version's candidates, both already kept. Kept in the run's `target_box.json`: the table with each box's
  `failed` and `ranked`, and `failed_from`.
- **The kinds** the analysis names are for its own top box: given to a run (`auto`, `auto kinds`) only when the ranking
  keeps that box first; otherwise none, said in `kinds_from`.
- **The research loop** (`orchestration/research_loop/`) gives its free slots the ranking's boxes in order, skipping
  the boxes its other runs search.
- Code: `target_box.py`, `failed_tries`, `ranking`, `ranked_boxes`; tests: `test_target_box.py`.

## How a run is given it (`run_brief --target-box`, parts separated by ";")
| Value | The run's direction |
|---|---|
| `auto` | the first box of the direction's ranking (the last analysis's money left on every window, `orchestration/portfolio_analysis/<v>/direction.json`, divided by the failed tries: above) and the kinds the analysis recommends when that box is the analysis's own; when it recommends no box, no box (said in `target_box.json`, `box_from`); with no analysis of the last version: the box by `target_box.md`'s rule, no kinds |
| `auto box` / `auto kinds` | the box only / the kinds only, from the analysis |
| `falling calm, long` | that box (the operator's choice), as before |
| `source: trend, carry` / `horizon: weeks` | those kinds (the operator's choice); with a box or alone |
| nothing | no direction: no file, no note; the prompts as before |
Written once in `orchestration/loop/<run>/target_box.json` (`regime`, `side`, `chosen_by`, `need_from`, `table`: the
twelve boxes' need, supply and score; `box_from` when no box is recommended; `kinds`, `kinds_from`), kept when resumed; a call naming another box is refused (as before).

## The writer is told (the theme note)
The note pasted after the brief (step 1 for a run, step 2, every step 7 line; `target_box.py`, `theme_note`) is the
box's part, byte for byte as before, then, when the run has kinds, one block: **the kinds of idea this research looks
for, part of the brief's theme**, each value with its definition **read from `idea_category.md`'s tables** (the
definition column only; no example, no label in an idea's text). A run given neither gets an empty note.
- **No idea outside the direction is refused.** `run_idea` records, for a run given kinds, whether each tested idea is
  of them (`table.json`, field `in_kinds`: for each question named, one of its values is in the idea's recorded
  category); the loop records `in_box` as before. The run's reading counts both.

**Why this cannot leak:** it reads finished records (the last version's analysis, the map) before the run starts; the
note and the fields read the run's file, header lines and a plan's category.

## A variety run: the kinds the portfolio lacks (topic 61; the operator, 2026-12-04)
**The kinds the portfolio lacks are the values of `idea_category.md`'s questions 1 (what information an idea uses) and
2 (why it should earn, its source of return) that none of the strategies of the portfolio version in force has.**
- **The level: each question's single values, not their combinations.** The two questions are the category's fields
  that say what an idea watches and its mechanism; their single values are the standard's fixed, complete lists (8
  and 9), defined before any idea was looked at, so a value no strategy has shows as absent. A combination ("price +
  volume") is not a standard value: its list is open, and a combination can be absent while each of its values is
  held. A strategy's category is read as the portfolio's analysis reads it (`analyse_portfolio.category_of`); a
  combination holds each of its values; "none named by the config" is not a value of the list.
- **Only what the workflow's data can provide** (the designer's amendment, 2026-12-04: a kind the data cannot provide
  only produces "cannot build" and spends a run's budget). **The kinds kept** for a variety run are: the lacked
  information values that the data provides (`data_available.md`, "The information the data provides"); the lacked
  sources of return that a strategy reading the provided information can have, by the table below (a source is kept
  when one of the information it needs is provided). Both the lacked and the kept kinds are recorded.

  | Source | Needs | Why |
  |---|---|---|
  | **trend** | price | a move read from the price that goes on |
  | **reversal** | price | a move read from the price that comes back |
  | **carry** | derivatives | the payment for holding (a funding rate, a yield) is not in the price |
  | **value** | on-chain | a fair value set by something other than the price (cost basis, fundamentals) |
  | **volatility** | derivatives | a bet on the size of moves itself needs an instrument that pays on it (options); a spot position on a swing reading is a trend or reversal idea (`idea_category.md`) |
  | **seasonality** | calendar | known times |
  | **flow and liquidity** | trades and the order book | buying against selling volume, or the trades' imbalance; volume alone names no direction (`idea_category.md`) |
  | **relative value between assets** | macro and other markets | another asset's price at the same time |
  | **event** | sentiment and news | the dates of listings, unlocks and announcements are not in the bars |
- **Computed at a run's launch, from the version in force** (`target_box.lacking_kinds`), and recorded in the
  research loop's launch line (`lacked`, `kept`, `lacking_from`: the version). On v14 (17 strategies, 2026-12-04):
  information lacked: trades and the order book, derivatives, on-chain, sentiment and news, macro and other markets;
  sources lacked: carry, value, volatility, flow and liquidity, relative value between assets, event. **Kept (2026-12-04):
  macro and other markets; relative value between assets. Since 2026-12-06 none of these two: no strategy reads another
  asset's bars (`data_available.md`).**
- **A variety run** is a run given the kept kinds as part of its brief's theme (`--target-box "<box>; lacking information:
  a, b; lacking source: c, d"`, written in `target_box.json` as `lacking`, `lacking_from`). Its theme note is the box's
  part, then one block: "this research looks for ideas of these kinds, which none of the portfolio's strategies has",
  each value with its definition read from `idea_category.md` (the definition column only, no example), then "every
  idea you write uses one of the information named here, or earns for one of the reasons named here". **A normal run**
  is given no such part: its note is today's, byte for byte.
- **When none is kept** (every value held by some strategy, or none the data provides): the run is given no such part, so it gets today's note;
  its launch line still says `variant: variety` with the empty lists (visible: the reading sees it was a variety run
  with nothing to ask).
- **Not refused, not filtered:** an idea of a kind the portfolio holds is tested like any other. Its category is
  recorded as for every idea (`idea_category_record.md`), so the reading can count the ideas of a lacked kind.
- **Known before the first run:** no component of the bot reads another coin today (`idea_category_components.csv`):
  a kept "other coins" idea needs the components step to build one. That is visible in the variety runs' files.

## A research direction: what the reasoning layer gives the research (R4; the operator, 2026-12-10)
**Business definition first.** **A research direction is what the research workflow should look for next to make the
portfolio stronger: a theory of market behaviour to research, where (a box: a regime and a side, when the evidence
names one), with which information, and why it would strengthen the portfolio: the portfolio's weakness or gap that
the reasoning layer's tests measured, and its size.** It is the reasoning layer's one output (`reasoning/README.md`):
the layer gives direction to the research; it does not change the workflow's rules, the judge, the admission, the
sizing or the portfolio's composition (the operator, R4).
| Word | What it is, in plain words |
|---|---|
| **theme** | the theory, in the operator's words for a brief (`run_brief --theme`): how the market behaves, why, and what would prove it wrong; no workflow words (no threshold, setting, step name) |
| **box** | the run's target box when the evidence names one (`run_brief --target-box "falling calm, long"`, this card's "How a run is given it"); none otherwise |
| **information** | the kind of information the theory reads (`idea_category.md`, question 1); said in the theme |
| **position** | how the strategy sought would strengthen the portfolio: both ways, rise without cost, rise with cost, or hedge (`hypothesis.md`, decided 2026-12-13) |
| **need** | the need sentence of its target, written by code (`reasoning/room/card.md`): "I need: a <side> strategy that earns in <market type> markets ... Because: ..."; it closes the theme, so the research reads what the portfolio needs |
| **gap** | where the portfolio's falls come from and what it lacks there (`portfolio_gap.md`, since 2026-12-11): the market state where it loses over its deepest falls, the side that carried the loss; the direction looks for strategies that earn when the portfolio loses there, or move apart from what it holds (not "against holding", which describes the market) |
| **gap size** | the portfolio's loss in **points of return** over its deepest falls in the market state the direction's box names, carried by the sides other than the box's own (`portfolio_gap.md`), written by code from the campaign's diagnosis; none when the direction names no box |
- **One direction = one `run_brief` call:** a theme, and a box when there is one. Written by the reasoning cycle as
  `reasoning/cycle/<campaign>_run/directions/<H>.json` (`theme`, `target_box`, `information`, `gap`, `gap_points`,
  `evidence`, `rank`, `command`) and `<H>.theme.txt` (the theme alone, for `--theme "$(cat ...)"`).
- **Written only from a supported hypothesis** (a test's verdict kept by its challenge): a direction rests on measured
  evidence, never on an explanation alone.
- **Ranked by its gap size** (`reasoning_cycle.md`, "The research directions, ranked"). The gap as defined measures the
  room of a hedge or a both-ways strategy (the portfolio's loss in the falls); one ranking across the four positions
  is open (`hypothesis.md`, open point 2).
- It refuses nothing and runs nothing: the operator (or the designer) launches `run_brief` with it.

## What this definition does not do
It does not write a brief, choose an idea (`select_next` is unchanged) or refuse an idea outside the direction.
