# combine: one portfolio from the research's strategies, by the boxes they trade in (designed 2026-11-25; not built)

(Function card, `../../HOW_WE_DESIGN_A_CARD.md`; no model call, so no prompt or model sections. It replaces the draft
`../../topics/44_review/COMBINATION_STEP_DRAFT.md`, whose evidence E1 to E10 it keeps. Designed with the operator on
2026-11-25 (next steps P6b): "a logical reading mechanism of regime, to allow the best combination without
overfitting"; then "regimes do not overlap, so why split the money?"; "one side does not mean we should exclude it:
deciding so would be overfitting"; "go, let's try and iterate if necessary".)

## Business objective, one question
**From every strategy the research has proven, which portfolio uses, in each kind of market, the strategies that
trade there, without any choice tuned on results, and does it hold on data nobody used to build it?**
Why: P4's 20 strategies, combined at equal capital without regard to where they trade, held on 2016-17 and lost on
2026 (`runs/PORTFOLIO_UNSEEN_RUN.md`); night 7 made strategies that trade in one regime (topic 49), and P10b's
map portfolio earned on 2026 (Sharpe 0.29 against -0.73), but its choice saw 2026.

## The words (`../../common/regime.md`)
- **A box:** a regime (six) and a side (long or short): twelve boxes.
- **A strategy's presence in a box:** the share of its coin-days in a position that fall in that box (the coin's own
  regime that day; the position's sign).
- **Its times the market:** that presence divided by the market's own share of the regime (all coin-days of the same
  coins and dates). About 1: the strategy trades there as often as the market is there (it does not choose); 5: it
  chooses that market (night 7's 038-01: 81 % of its days in "falling agitated", against 16 % for the market).
- **Its return in a box:** the mean return of its positions on its days in a position in that box (the position held
  at a day's close earns the next day's return).

## The rules
| # | Rule | Why | Number, and what it means |
|---|---|---|---|
| 1 | **Place:** a strategy goes in every box holding at least 10 % of its days in a position; its times the market is shown for each | a strategy is used where it really trades, specialist or not (no strategy is put aside for trading in every market or on one side: that would be a choice made from results) | **10 %**: a box where it trades on fewer days is not where it trades |
| 2 | **Admit:** step 5 confirmed and step 6 profitable enough on its own run (a register book of kind `paying`); **step 5 confirmed on its common record** (the portfolio coins; step 6's answer there is not asked); and **its return in each of its boxes above 0** (2026-12-02) | it must be proven real on the coins it will trade, and earn in every box it is placed in: placed in a box, it is judged in that box (as step 6 judges a strategy in its regime) and it trades on all that box's days, so a losing box costs the portfolio; whether it pays enough is judged by the portfolio (the operator, 2026-11-26: new data judges the portfolio) | 0, in every box |
| 3 | ~~One per family~~ **dropped** (the operator, 2026-12-01; decisions below) | with a stable regime, variants of one idea can sit in different boxes and do not compete there; when they share a box, rule 4 says whether they are one bet | none |
| 4 | **Unrelated:** strategies taken in brief order (the time each was made; a tie by key); one enters if, with every strategy already in that shares a box with it, the correlation of their daily returns **on the days of the boxes they share** (`../../common/regime.md`, "the days of a shared box") is under **0.6**, or they have fewer than 365 such days in common | two related strategies are one bet twice (E5: at 0.64 to 0.71, no gain from combining); they compete only on the days of the box they share, so they are compared on those days; the order uses no result | **0.6, provisional** (the operator, 2026-12-01): one explains less than 36 % of the other's moves on their shared days; it is to be confirmed on the unseen coins before it is fixed; if it does not hold there, **0.5** stays. **365**: the days of the shared boxes both strategies have, under a year: not comparable (they are then not called related) |
| 5 | **Weights:** each strategy runs at 1 ÷ the number of strategies in its most crowded box, of its own size; fixed once (a risk factor was built and parked, 2026-12-02: decisions below) | on a day a coin is in one regime only, so strategies of different regimes never hold the same coin at once: their money is not split; strategies sharing a box are, so that a box never holds more than one full strategy | 1 ÷ n |
| 6 | **Judge:** the portfolio's daily return is, coin by coin, the weighted sum of its strategies' returns, then the mean over coins; step 6's measures on the folds; then the unseen coins (next steps 1u), compared once with two portfolios fixed now: (a) every strategy admitted by rules 2 and 4 at equal weight, (b) P10b's map (P10a's rule, without sides); then the sealed holdout, once, for the chosen version; every version tried stays listed | a choice judged on the data it was chosen on proves nothing; the list of versions shows any search | holds: Sharpe after costs above 0 |

**What keeps it from overfitting:** no number is chosen from results (10 % and 1 ÷ n are fixed on this card
before any portfolio is built; rule 4's 0.5 was too, and its 0.6 was read on results, which is why it stays provisional
until the unseen coins confirm it); no strategy is weighted or dropped by its result beyond step 5's and step 6's answers and the sign of its return in each box ; the
comparison with (a) and (b) is made once and recorded whatever it shows; the holdout is opened once.

**Shown, not ruled** (visibility): how often, coin-day by coin-day, the strategies' positions add up to more than one
full position (strategies in a wider regime, such as "agitated", overlap with a narrower one, such as "falling
agitated").

**Parked** (topic 53, option D): moving the money each day to the strategies that hold a position that day (more
capital used, weights changing every day).

## Open points
**Rule 5 "box of the day"** (the operator's remark, 2026-12-03; measured, not adopted:
`../../runs/RULE5_BOX_OF_THE_DAY_RUN.md`; built as an option, `combine.RULE5_BOX_OF_THE_DAY`, the default being the
rule in force). **Measured on v8's 15 strategies:** Sharpe 2.22 against 2.16, but +77.4 % a year at a 20 % fall against
+80.1 %, better in 17 of 32 windows (all 14 falling ones, 3 of the 18 others), the same from 2022; the builder
recommends not adopting it (the run's reading); the operator decides.
- **In plain words:** a strategy's share of a coin's money is set by the box it is trading in today, not by the most
  crowded box it can ever trade in. Today, a strategy placed in "falling calm long" (10 strategies in v8) runs at 0.1
  every day, even on a "rising agitated short" day where it may be one of two; with the proposed rule it runs at 1/2
  that day, and 1/10 only on its "falling calm long" days.
- **The rule:** on each coin-day, the strategy's weight is 1 ÷ the number of portfolio strategies placed (rule 1) in
  the box it trades that day. Its counts are rule 1's and rule 4's, the same as today's: only the box read changes.
- **Which regime:** the coin's own, at the previous day's close (the close the position earning that day was decided
  on), read from the record's regime columns: the same states the strategy's own regime filter used to decide
  (`../../common/regime.md`, the regime's contract), and the same box the box reader and the portfolio's analysis give
  that day's return ("the position held at a day's close earns the next day's return").
- **Which side:** the side of the position held at that close.
- **A day with no position at that close:** its weight would multiply a return of 0 for a daily strategy; an hourly
  strategy can open and close inside the day, so it still has a weight: its fixed one (below).
- **A day outside its boxes** (an unknown regime, or a box rule 1 did not place it in, under 10 % of its days, where
  it still trades): **its fixed weight, the weight of its most crowded box** (today's rule). The simplest standard:
  one fallback for every day outside its boxes; it never gives a strategy more money in a box nobody counted it in
  (1 ÷ the number placed there could be 1 ÷ 0).
- **Why this cannot leak:** day d's weight reads the box at d-1's close: the coin's regime there is computed from
  closes up to that bar (`regime.py`: rolling means and medians ending at the bar), the position is the one decided at
  that close; the box counts are rule 1's, read on the whole record exactly as today's fixed weights are. Confirmed in
  code by the run (the regime of a day recomputed from closes up to that day only: the same; `combine.day_boxes`).
- **What it changes elsewhere if adopted:** the version records `box_weights` per strategy (`update.py` writes and
  `measure_again` reads them); the final test (`final_test.py`), the portfolio's analysis (contributions) and A8's
  additions read today only the fixed weights: they would read the day weights too before a version is built with it.
- **Relation to topic 53, option D (parked):** related, not the same. Option D moves the money each day to the
  strategies **that hold a position that day**, whoever they are (the weight depends on the other strategies'
  positions, a quantity that changes daily and that no count on this card fixes). "Box of the day" keeps rule 5's
  count (the strategies **placed** in a box, fixed when the version is built): the weight changes only when the
  coin's regime or the position's side changes, not when another strategy enters or leaves. A box with ten strategies
  placed and one in a position that day still gives it 1/10 (option D would give it all). It is option D's first,
  smaller step: the money follows the box, not the positions.

## Versions by rule, on the common records (`../../common/data_use.md`, steps 10 to 12; built 2026-11-26)
Once `data_use.md` runs (a run whose `orchestration/loop/<run>/data_use.json` says `"version": 2`), no person builds
or judges a version: three rules do.

| Step | Rule | Where | Output |
|---|---|---|---|
| **10, a new version** | **when the list of candidates or the rules in force change** (the rules since 2026-12-02), the next version (`v<n+1>`) is built by rules 1 to 5 above (rule 3 dropped; since 2026-12-02 rule 2 on the common record's step 5 and per box), each candidate read on its **common record** (all portfolio coins, the windows of `research_2016.json`; step 9) in place of its research record; rule 4's correlation on the common records' daily returns, on the days of the shared boxes | `helper/update.py`, called by `run_idea` right after a candidate's common record (version 2 runs only) and by `night_merge` at the end, after the register's rebuild | the version's folder and its INDEX line |
| **11, ready for the final test** | the version's daily Sharpe after costs on the portfolio coins **above** holding the same coins (equal weight, the coin-days it trades, the same days) | `update.py`, on every new version | `measures.json` (`portfolio_coins`, `ready`; the scale and the yearly return at a worst fall of 20 %, informative), the INDEX line |
| **12, the final test, once** | a ready version's strategies, unchanged, at its weights, on the **final coins** (`common/coins.py`, `FINAL`), over the windows of `research_2016.json` past each coin's first 90 days (the same windows and rule as step 9's common record: one kind of record for steps 11 and 12; the designer, 2026-11-26); each strategy's plan found as step 9 finds it; **a report** (below), the workflow's bar shown as information; **the operator decides go or no-go** (2026-12-02); **once per final group** | `helper/final_test.py VERSION`, by hand (the operator's act) | `final_tests/<group>.json` (the record, with the operator's decision filled by hand), `final_tests/<group>/` (the report), `measures.json` (`final_test`), the INDEX line |

- **A candidate:** a register book of kind `paying` (`books.json`; steps 5 and 6 answered) with a common record: its
  chart file `04_backtest/<run>/common/backtests/<plan id>/chart_bars.csv.gz` and its result
  `orchestration/common_record/<run>/<plan id>.json` (both, the interface of step 9).
- **The list compared:** the sorted keys of the candidates, against `candidates` in the `portfolio.json` of the last
  version built this way (the INDEX's order).
- **The rules in force** (2026-12-02): one place names them, `RULES` in `helper/update.py`: one line per rule of the
  table above, with its parameters (rule 1's 10 %, rule 4's bar and its 365 days, read from the code's constants, so a
  changed parameter changes the rules). Each version writes them in its `portfolio.json` (`rules`); a version without
  them (v1 to v7) was built by `RULES_BEFORE`, the rules of 2026-12-01 (rule 2 on the pool of its boxes). Compared
  with the last version's. The same list and the same rules: nothing is written. Why: a version is the product of its
  candidates and its rules; a change of either is a new portfolio, and the workflow, not a person, writes it. No candidate: nothing is written (so
  until step 9 has made a record, every call changes nothing).
- **Why holding as the bar** (`data_use.md`, Open 3, proposed): a portfolio that earns less than holding its own coins
  adds nothing an investor could not get by buying them. Same days, same coins: the comparison reads the market the
  version was in, not another one.
- **Holding is one number** (next steps A10, 2026-11-27). A **coin-day of the portfolio** is one coin on one day for
  which at least one of its strategies has a return. Holding is read from the coins' daily data files
  (`trading-bot/local_data/kraken_<COIN>_1d.csv`): each coin's return from the previous day's close to that day's
  close, on the portfolio's coin-days, then the mean over the coins of that day, on the same days as the portfolio. A
  coin-day whose previous day is missing from the file has no holding return (counted, not filled). Before, each
  coin's closes came from the first strategy's record holding that coin: a record with fewer windows gave the coin
  fewer days, so the bar moved with the order of the strategies (v4: 1.075 or 0.945).
  Why this cannot leak: the closes are read after the fact, for a comparison; no strategy's decision uses them.
- **The return at the risk the operator accepts** (next steps A11; the operator, 2026-11-27: "Fall 20% yes"): one
  informative number on every version, its yearly return when every daily return is multiplied by one scale k, k
  chosen so that the worst fall of the scaled returns is **20 %**. The method: the worst fall grows with k, so k is
  found by halving an interval (from 0, doubling an upper bound until its fall reaches 20 %, then 60 halvings); the
  yearly return is step 6's formula on the scaled returns. A version that never falls has no k. It is before any cost
  of leverage (k above 1 means borrowed money) and **in no rule**: `ready` does not read it.
- **A version whose strategies left the register is refused** (2026-12-01; next steps A19): before the record is
  written, so the final group stays unused (v3 to v6 hold old-state strategies, `portfolios/INDEX.md`).
- **The final test's record is written before the run** (the group, the version and its commit, this commit, the
  measures expected and the go bar); its existence marks the final group used, so a second test on the same group is
  refused, even when the first stopped half-way (a test that could be rerun until it says go would be a search).
- **Rule 6 above** (judged on the folds, then the unseen coins, then the sealed holdout) **is replaced in this mode**
  by steps 11 and 12. **`judge_unseen.py` is no longer the judge**: it stays only to read the versions built on the
  research records (v1, v2, v2b), and goes with `unseen_coins.md` in the clean-up list of `data_use.md` (section 6,
  for the operator's go).

## The final test (step 12): what it runs, what it reports, who decides (the operator, 2026-12-02)
**The question:** on coins no step has used, do the version's strategies, unchanged and at its weights, still earn,
and how does that compare with what they did on the portfolio coins? **It answers with a report; the operator
decides go or no-go** (the workflow does not).

**Each strategy's plan, as step 9 finds it** (one rule for steps 9 and 12): `common_record.find_plan` (its run's plan
first, else the one other run whose plan's config equals the book's record config, e.g. `paying_rerun_run`'s books,
whose plans are in `validation_run` and `night3_1h_run`; `../common_record/card.md`). Its plan and step 5's
measure.py are written in the record. **A version any of whose plans cannot be found is refused before the record**
(the group stays unused): found at run time, it would stop the test half-way with the group used
(`../../runs/FINAL_TEST_PREP_RUN.md`, finding 1).

**The refusals, all before the record:** the version has no `measures.json`, or is not ready (step 11); a test was
already made for this final group; a strategy left the register; a plan cannot be found.

**The report** (`final_tests/<group>/report.md`, its numbers also in the record), three parts:
- **(a) Step 6's checks on the portfolio, on the final coins.** The portfolio is one book (`../../06_profitability/card.md`,
  "On a portfolio"): its daily return is rule 6's (coin by coin the weighted sum of its strategies' returns, then the
  mean over the coins of that day), on every day it has one (no regime: a portfolio acts on every day); holding is
  the same coins, equal weight, on the same days (the coins' daily files, as step 11). Each of `rule.yaml`'s measures
  with its value, its bar and passed or not: Sharpe; Sharpe minus holding's; the lowest Sharpe with one window left
  out (the windows of `research_2016.json`, by number); Calmar; trades per day (every strategy's trades, a close
  forced at a window's last bar not counted, over the portfolio's coin-days). Beside them, informative: the yearly
  return, the worst fall, the daily standard deviation, the return at a 20 % worst fall, the days and coin-days.
- **(b) The portfolio's analysis on the final records** (`../portfolio_analysis/card.md`, parts 1 to 4: the windows
  and the weak windows, the contributions by box and side, by kind of idea, the crossings and the windows' table),
  written in `final_tests/<group>/analysis/` (not in `portfolio_analysis/<v>/`, which keeps the version's analysis on
  the portfolio coins). **Parts 5 and 6 (the supply and the direction) are not made:** they steer the next run, and
  the final coins never steer the research.
- **(c) The same as (a), for the version on the portfolio coins** (its common records), side by side with (a); the
  version's own analysis on the portfolio coins is `portfolio_analysis/<v>/analysis.md`.

**The workflow's bar, as information:** Sharpe after costs above 0 and above holding's (step 11's bar, on the final
coins), shown "met" or "not met". It decides nothing.

**The decision:** the record says "result; the operator decides go or no-go" and holds a field `decision`
(`go_or_no_go`, `by`, `date`, `why`), empty when the test ends, filled by hand by the operator. `live_preparation/`
stage 0 reads it.

**After the test:** step 13 (`../../common/data_use.md`): **the final group is redrawn**, by `../../common/coins.md`'s
rule (one coin per category, at least 4 years of data, a new seed), an act of the operator (or of a session on the
operator's go), written in `coins.md` and `coins.py` (`FINAL`); the final test never redraws it. **The research does
not restart by itself:** the final test starts no run and never starts the research loop (`../research_loop/`); the
operator restarts it.

## What a run adds to the portfolio (next steps A8, 2026-11-27; `helper/addition.py`)
**The question:** did this run, or this batch (a list of runs), make the portfolio better? A run is judged by the
final product, not by its count of confirmed and profitable strategies (night 9: 11 candidates, almost nothing added).

**The rule:** the portfolio is built twice by rules 1 to 5 (rule 3 dropped) on the common records, as step 10 builds it: **with** every
candidate, and **without** the candidates of the run or batch. Both are then measured on the **same coin-days** (the
coin-days on which both have a return), and the reading reports for both:
- Sharpe, yearly return, worst fall, and the yearly return at a worst fall of 20 % with its scale (A11);
- the same on each window (`../../common/period.md`, since 2026-11-30: windows named with their year, in place of the
  calendar years; the window's return at a 20 % fall uses the whole period's scale: one scale per
  portfolio, not one per year);
- which strategies entered the portfolio with the run, and which left it.

It decides nothing and is in no rule: no version is built, nothing is written in `portfolios/`. It writes one small
file, `additions/<name>.md` (the run's name, or the batch's given with `--name`), that the run's reading quotes
(`../../runs/NIGHT_RULES.md`). The file holds no date and no commit: the same candidates give the same file.
Why this cannot leak: it reads finished records after the fact; the two portfolios are built by rules that read no
result beyond step 6's answer.

## Decisions
| Date | Decision | By | Why | Rejected, and why |
|---|---|---|---|---|
| 2026-12-01 | **Rule 3 (one per family) dropped** | the operator (next steps A19) | with a stable regime, variants of one idea can sit in different boxes and do not compete; similarity is rule 4's job. Example: night 8's family choppycalm 058-02, whose register variants include a calm range-edge continuation and a falling agitated reversal: rule 3 kept one of them | keeping it: it left out variants that trade elsewhere, a choice that is not about being one bet |
| 2026-12-01 | **Rule 4 on the days of the shared boxes**, not on every day (`../../common/regime.md`) | the operator (A19) | two strategies sharing a box compete only on that box's days; on the others, their returns say nothing about being one bet. The quick calculation: 3,313 pairs at or above 0.5 on shared days, 2,804 on all days | every day (today's rule until then): it mixes days where only one of the two can trade |
| 2026-12-01 | **Rule 4's bar 0.6, provisional**: confirmed on the unseen coins before it is fixed; if it does not hold there, 0.5 stays | the operator | on the one-generation candidates (97 + the replay's 25), 0.6 gives the best return at equal risk (+59.8 % a year at a 20 % fall, against +45.8 % at 0.5); 0.5 the fewest weak windows (3 against 7) | 0.7, 0.8: many more books (32, 44) and more weak windows (10, 11); fixing 0.6 now: a bar read on the results it is judged by would be a choice tuned on results |
| 2026-12-02 | **Rule 2: step 5 confirmed on the common record**; step 6's answer there not asked | the operator (next steps A20) | a strategy must be proven real on the coins it will trade; whether it pays enough is the portfolio's question (the ruling of 2026-11-26: new data judges the portfolio). Evidence (the pictures of 2026-12-02, in-sample): of v7's 19, 12 fail "confirmed and profitable enough" on the 25 coins; 3 of v7's 4 strategies that cost the portfolio (one removed at a time, at equal risk: 028-04 -5.4, 074-01 -4.5, 058-02.b1.g1.b2.b1 -2.0 points a year at a 20 % fall) fail it; asking step 6 there too (the strict admission) drops v7's working shorts (026-04, 074-01: confirmed, not profitable alone) and weakens the falling windows (+1.5 % against +3.6 % a window at equal risk) | step 6 on the common record too (strict): drops strategies that pay only together, in falling markets; nothing on the common record (v7's rule): admits strategies not proven on the coins they trade |
| 2026-12-02 | **Rule 2 per box**: it must earn in every box it is placed in, not only on the pool of its boxes | the operator | placed in a box, a strategy is judged in that box, as step 6 judges a strategy in its regime; it trades on all its days, so a losing box costs the portfolio. Example in v7: night4_volumehour 028-04 earned on the pool (+0.01 % a day) and loses in 3 of its 5 boxes; it is one of the 4 that cost v7. With the common record's step 5: 15 strategies, Sharpe 2.16, worst fall 6.6 %, +80.1 % a year at a 20 % fall (v7: +60.8 %), better than v7 at equal risk in 29 of 32 windows | the pool of its boxes (the rule until then): a good box hides a losing one |
| 2026-12-02 | **Rule 5's risk factor: built, measured, parked** (the operator, on the builder's recommendation). It was: each strategy's weight times a factor, a reference volatility over its own, its volatility the standard deviation of its daily returns (rule 6 on it alone) over the 365 days before each day, from 90 returns (else factor 1), the sum of the weights kept; fixed before measuring | the operator | **why parked: a volatility over every day measures how rarely a strategy trades, not its risk**; it gives the money to the rare traders (factors 0.001 to 23; 026-04, in a position on 7 % of its days, a mean weight 0.48; 001-01, 88 %, 0.02). Measured: with changes 1 and 2, +42.4 % a year at a 20 % fall against +80.1 % at fixed weights, 15 of 32 windows above v7; on v7 alone +27.6 % against +60.8 %; even with the whole backtest's volatility (lookahead) +61.1 % on the 15. The evidence asked for it (the picture of variants: lookahead risk weights beat v7 in 23 of 32 windows) did not carry to the admitted set. **A future risk weight** would read a strategy's risk on its days in a position, fixed before measuring, and be judged on data not used (next steps A22's frame) | the form as built (above); the whole backtest's volatility (lookahead: no rule can read it) |
| 2026-12-02 | **Step 10 also builds when the rules change**; each version records its rules (`rules`) | the operator | a version is the product of its candidates and its rules; without it a change of rules would wait for a new candidate, or be published by hand | a version published by hand; a rebuild of v1 to v7 (they stay as built) |

Built 2026-12-01 (`../../runs/COMBINE_RULES_BUILD_RUN.md`); versions v1 to v6 were built by the earlier rules and are
not rebuilt. Rule 2's two additions and step 10's rules trigger built 2026-12-02
(`../../runs/COMBINE_RULES_ADMISSION_WEIGHTS_RUN.md`); v1 to v7 are not rebuilt; the next `update.py` call builds v8,
the rules having changed.

## Input
The register (`../ideas_similarities_check/register/books.json`, each book's `side`), each book's records (steps 5
and 6; step 4's chart file: positions and value per coin and day), the coins' daily data, the unseen coins' results
(1u).

## Output
`orchestration/combine/portfolios/<version>/`: `boxes.csv` (each strategy's presence and times the market per box, its
boxes, its return there), `portfolio.json` (the strategies, their boxes and weights, the commit), `measures.json`
(in-sample; then the unseen coins; the overlap shown); one line per version in `portfolios/INDEX.md`.
Versions by rule (steps 10 to 12): the same folder, `boxes.csv` read on the common records, `portfolio.json` with
`records: common`, `candidates` and `rules` (the rules in force that built it, since 2026-12-02), `measures.json` with `portfolio_coins`, `ready` and, after step 12, `final_test`;
their lines in INDEX.md's second table ("Versions by rule"); `measured_again.json` when a version built before a
change of measure is measured again by the current one (`update.py --measure-again`: its strategies and weights as
stored, its `measures.json` untouched); `additions/<name>.md`, what a run or batch adds (A8);
`final_tests/<final group>.json`, one per final group (with the operator's decision, filled by hand), and
`final_tests/<final group>/` (`report.md`, `analysis/`: the report, "The final test" above);
the final records in `04_backtest/<run>/<final group>/backtests/<plan id>/` (per coin, made by step 9's runner
`common_record.backtest` with the final coins, joined 2026-11-27: one runner for steps 9 and 12), with the book's chart
file over the final coins.

## How to call it (when built)
```
VENV_PYTHON orchestration/combine/helper/boxes.py                    # each register book's presence by box
VENV_PYTHON orchestration/combine/helper/combine.py --version NAME    # a version, by the rules above
VENV_PYTHON orchestration/combine/helper/update.py                    # steps 10 and 11: a version if the list changed, then its analysis (../portfolio_analysis/)
VENV_PYTHON orchestration/combine/helper/update.py --measure-again VERSION [VERSION ...]   # a built version, by today's measures
VENV_PYTHON orchestration/combine/helper/addition.py --runs RUN [RUN ...] [--name NAME]    # A8: what a run or batch adds
python3 orchestration/combine/helper/final_test.py VERSION --python VENV_PYTHON   # step 12, once per final group
```
- The environment (`common/pinned_environment.md`, E16, 2026-12-02): the helper runs only on the pinned venv; started with another Python and `--python VENV_PYTHON`, it starts again on the venv, so every step it starts with its own interpreter runs there too; with no `--python` (a helper that takes none) it refuses.
Why this cannot leak: it reads finished records after the fact; each day's regime uses closes up to that day.

## Done when
The box reader's tests pass (hand-made records whose boxes are known); rule 4 on the days of the shared boxes and
the two variants of one idea both entering: their tests pass (`helper/test_update.py`, 2026-12-01); on night 7's specialists it gives the regime
their idea names; a first version is built and judged on the unseen coins against (a) and (b).

Steps 10 to 12: their tests pass on hand-made records (`helper/test_update.py`: a changed list builds a version, an
unchanged one does not, ready and not ready against holding, the final test's refusals, its record before the run);
status 2026-11-26: met on hand-made records only; no common record exists yet, and no final test has been made
(`../../runs/BUILD_A4_PORTFOLIO.md`).

Holding from the data files (A10), the return at a 20 % fall (A11) and what a run adds (A8): their tests pass
(`helper/test_update.py`, `helper/test_addition.py`); v3 and v4 measured again, nights 7 to 9 read; status 2026-11-27:
built (`../../runs/BUILD_A8_A10.md`).

The final test's plan rule, refusal and report (2026-12-02, `helper/test_update.py`; the whole test end to end on
three portfolio coins standing in for the final group: `../../runs/FINAL_TEST_REPORT_BUILD_RUN.md`).

## What this function does not do
It does not change a strategy, choose ideas (step 7 and `select_next` never read it), read the unseen results to
choose, move money by the day (parked), or trade (the portfolio layer, P5); decide go or no-go after the final test (the operator does); nor, after it, draw
the next final group (step 13) or restart the research.
