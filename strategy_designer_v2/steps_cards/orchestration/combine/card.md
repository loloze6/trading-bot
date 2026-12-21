# combine: one portfolio from the research's strategies, by the boxes they trade in (designed 2026-11-25; built 2026-12-01)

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
  **A rule reads it unrounded** (the operator, 2026-12-04: `../../runs/NIGHT_FIX_ROUNDING_REGIME_SOURCE_RUN.md`):
  `boxes.csv` shows it rounded to 5 decimals for a reader; rule 2 reads the value itself (`boxes.table`), never the
  file's (a box earning +0.037 bps a day read 0.0 and failed).

## The rules (the table: the set "brief_order", in force from 2026-12-02 to 2026-12-20; the set in force now: "The rules, by version" below)
| # | Rule | Why | Number, and what it means |
|---|---|---|---|
| 1 | **Place:** a strategy goes in every box holding at least 10 % of its days in a position; its times the market is shown for each | a strategy is used where it really trades, specialist or not (no strategy is put aside for trading in every market or on one side: that would be a choice made from results) | **10 %**: a box where it trades on fewer days is not where it trades |
| 2 | **Admit:** step 5 confirmed and step 6 profitable enough on its own run (a register book of kind `paying`); **step 5 confirmed on its common record** (the portfolio coins; step 6's answer there is not asked); and **not shown to lose in any of its boxes**: its return there not shown negative, t above -2 (2026-12-02, read on evidence 2026-12-06: topic 63) | it must be proven real on the coins it will trade, and earn in every box it is placed in: placed in a box, it is judged in that box (as step 6 judges a strategy in its regime) and it trades on all that box's days, so a losing box costs the portfolio; "losing" is said on evidence, as step 5 says "real" (topic 63: on the sign alone, books moved in and out on noise, and the more boxes a book is placed in the likelier one shows a negative sign by chance); whether it pays enough is judged by the portfolio (the operator, 2026-11-26: new data judges the portfolio) | **t -2**, in every box: step 5's level of evidence (a mean below 0 within its noise is not a loss shown); `combine.LOSING_T` |
| 3 | ~~One per family~~ **dropped** (the operator, 2026-12-01; decisions below) | with a stable regime, variants of one idea can sit in different boxes and do not compete there; when they share a box, rule 4 says whether they are one bet | none |
| 4 | **Unrelated:** strategies taken in brief order (the time each was made; a tie by key); one enters if, with every strategy already in that shares a box with it, the correlation of their daily returns **on the days of the boxes they share** (`../../common/regime.md`, "the days of a shared box") is under **0.6**, or they have fewer than 365 such days in common | two related strategies are one bet twice (E5: at 0.64 to 0.71, no gain from combining); they compete only on the days of the box they share, so they are compared on those days; the order uses no result | **0.6, provisional** (the operator, 2026-12-01): one explains less than 36 % of the other's moves on their shared days; it is to be confirmed on the unseen coins before it is fixed; if it does not hold there, **0.5** stays. **365**: the days of the shared boxes both strategies have, under a year: not comparable (they are then not called related) |
| 5 | **Weights:** each strategy runs at 1 ÷ the number of strategies in its most crowded box, of its own size; fixed once (a risk factor was built and parked, 2026-12-02: decisions below) | on a day a coin is in one regime only, so strategies of different regimes never hold the same coin at once: their money is not split; strategies sharing a box are, so that a box never holds more than one full strategy | 1 ÷ n |
| 6 | **Judge:** the portfolio's daily return is, coin by coin, the weighted sum of its strategies' returns, then the mean over coins; step 6's measures on the folds; then the unseen coins (next steps 1u), compared once with two portfolios fixed now: (a) every strategy admitted by rules 2 and 4 at equal weight, (b) P10b's map (P10a's rule, without sides); then the sealed holdout, once, for the chosen version; every version tried stays listed | a choice judged on the data it was chosen on proves nothing; the list of versions shows any search | holds: Sharpe after costs above 0 |

**What keeps it from overfitting:** no number is chosen from results (10 % and 1 ÷ n are fixed on this card
before any portfolio is built; rule 4's 0.5 was too, and its 0.6 was read on results, which is why it stays provisional
until the unseen coins confirm it); no strategy is weighted or dropped by its result beyond step 5's and step 6's answers and the sign of its return in each box ; the
comparison with (a) and (b) is made once and recorded whatever it shows; the holdout is opened once.

**Where each rule lives in the code** (`helper/combine.py`): rules 2 and 4 in `choose`; rule 5 in `rule5`, on the boxes
of `boxes_of` (rule 1's placement read from boxes.csv's rows); under distinct_bets (`choose`'s `parts`, below) the
admission also takes `calmar_only`, rule 4 is `same_bet_graph` then `largest_set`, and the weights `erc_weights`
(`choose` computes `rule5`, then replaces it). `rule5` is called by `choose` and by the judge
(`../../reasoning/judge/helper/judge.py`) and the replay through it: one copy of the rule (since 2026-12-11). The
worst fall at the factors (`../../common/sizing.md`) is `helper/sizing.py`'s `fall_at_factors` / `worst_fall`, called by
`sizing.factors` and by the reasoning layer's `common/portfolio_book.py`.

**Shown, not ruled** (visibility): how often, coin-day by coin-day, the strategies' positions add up to more than one
full position (strategies in a wider regime, such as "agitated", overlap with a narrower one, such as "falling
agitated").

**The rules, by version** (2026-12-18, night of 2026-12-18 session A; the operator, 2026-12-17: ""keep the largest set
of really different bets" ok if we define properly and cleany the terms "set" and "bets"", "Ok for change"). The rules
are named sets (`helper/update.py`, `RULE_SETS`, `PARTS` and `IN_FORCE`); **since 2026-12-20 "distinct_bets" is the set
in force** (the operator's "yes"; `../../runs/A1220_NEXT_VERSION_RUN.md`): step 10 builds by it (v25). The rules of the
table above (v18 to v24) are the named set **"brief_order"**, which rebuilt v24 exactly on 2026-12-18
(`../../runs/NIGHT_20261218_PORTFOLIO_RULE_RUN.md`; no test pins it). **"distinct_bets"** changes three parts, each switchable on its own
(`combine.choose`'s `parts`), each with its business reason; the words are `../../common/distinct_bets.md`'s:
| Part | Today | distinct_bets | Business reason |
|---|---|---|---|
| 2 admit | paying on its own run (step 6's five checks) | paying, **or step 5 confirmed with step 6 failed on its Calmar alone** (`combine.calmar_only`) | step 6's Calmar is a strategy's return over **its own** worst fall: a property of the strategy run alone as a whole portfolio. In a portfolio of distinct bets a member's own fall is diluted; what the portfolio needs from a member is an edge (step 5 real; step 6's Sharpe, its margin over holding, its stability without one window). The other checks stay |
| 4 unrelated | brief order: the first found of a bet enters | **the largest set of distinct bets**; among the largest, the one whose strategies move together least (`combine.largest_set`, an exact integer program) | as many really different sources of return as possible, each once; the same answer whatever order the strategies were found in (the operator's objection to the timeline, topic 74). Rule 4's test of "the same bet" is unchanged (0.6 on 365 days of the shared boxes); under this rule the bar must not be loosened (at 0.7 near-copies fill the set) |
| 5 weights | 1 ÷ the strategies in its most crowded box | **equal risk contribution** (`combine.erc_weights`): each held strategy carries the same share of the portfolio's variance, on the records known | once the admission cannot see the years judged, the members' returns cannot be estimated; their risks can (they carry from one period to the next); each distinct bet then takes the same share of the risk, and a member that diversifies the others gets more money. No return is read |
**Why the three go together** (session 1, iterations 26, 29, 39): each part alone is at today's level or below; the
admission brings real bets that today's rules refuse, the largest set lets them in as **new** bets rather than as older
versions of bets already held, and equal risk keeps the many bets from being run by the few that move most.
A version built by another set than the one in force is asked by name (`update.py --rules brief_order --name NAME`),
under a name that does not start with "v" and a number, so it cannot be taken for the next version of the set in
force. A version built by distinct_bets (v25 on, and `a1218_distinct_bets`, `a1218_distinct_bets_full`) says
`rule_set` in its `portfolio.json`; one built by brief_order carries none (`a1218_today`): its `rules` text tells it
(`update.judge_rule_of`). Its judge: `../portfolio_rule_judge/card.md` (walk-forward, step 6 read
only on the past).

**Parked** (topic 53, option D): moving the money each day to the strategies that hold a position that day (more
capital used, weights changing every day).

## Versions by rule, on the common records (`../../common/data_use.md`, steps 10 to 12; built 2026-11-26)
Once `data_use.md` runs (a run whose `orchestration/loop/<run>/data_use.json` says `"version": 2`), no person builds
or judges a version: three rules do.

| Step | Rule | Where | Output |
|---|---|---|---|
| **10, a new version** | **when the list of candidates, the rules in force or a candidate's common record change** (the rules since 2026-12-02; the records since 2026-12-05: what the rules and measures read from a record, its daily chart file and step 5's answer, one sha256 per candidate in `portfolio.json`, `records_sha256`; a version without them counts as changed; `built_because` says what changed), the next version (`v<n+1>`) is built by the set in force (distinct_bets since 2026-12-20; the table above is brief_order's rules 1 to 5; rule 3 dropped; since 2026-12-02 rule 2 on the common record's step 5 and per box), each candidate read on its **common record** (all portfolio coins, the windows of `research_2016.json`; step 9) in place of its research record; rule 4's correlation on the common records' daily returns, on the days of the shared boxes | `helper/update.py`, called by `run_idea` at the end of an idea's run whenever its common record exists (version 2 runs only) and by `night_merge` at the end, after the register's rebuild | the version's folder and its INDEX line |
| **11, ready for the final test** | the version's daily Sharpe after costs on the portfolio coins **above** holding the same coins (equal weight, the coin-days it trades, the same days) | `update.py`, on every new version | `measures.json` (`portfolio_coins`, `ready`; the scale and the yearly return at a worst fall of 20 %, informative), the INDEX line; then the version's honest figure (`../portfolio_rule_judge/`, its own rules on the books made before it: `honest.json`, `honest.daily.csv.gz`, `honest.held.json.gz`, `figures` in `measures.json`, the INDEX column "Honest: 2018-2026") and its analysis (`../portfolio_analysis/`) |
| **12, the final test, once** | a ready version's strategies, unchanged, at its weights, on the **final coins** (`common/coins.py`, `FINAL`), over the windows of `research_2016.json` past each coin's first 90 days (the same windows and rule as step 9's common record: one kind of record for steps 11 and 12; the designer, 2026-11-26); each strategy's plan found as step 9 finds it; **a report** (below), the workflow's bar shown as information; **the operator decides go or no-go** (2026-12-02); **once per final group**; several versions may be compared in that one test event: the versions and their expected outcomes are fixed before the first run (2026-12-18, the designer: "one test event per group: the versions compared are fixed, with their expected outcomes, before the first run"; `--expected FILE`, written in the group's record; each strategy run once, each version reported apart in `final_tests/<group>/<version>/`; no version can be added after; **a test stopped before any result** (a machine restart) **is continued, not repeated** (`--resume`, 2026-12-18): only while its record is still "started", with the same versions in the same order, the same expected outcomes, no result in it and the same strategies and weights; for the operator's approval) | `helper/final_test.py VERSION [VERSION ...]`, by hand (the operator's act) | `final_tests/<group>.json` (the record, with the operator's decision filled by hand), `final_tests/<group>/` (the report), `measures.json` (`final_test`), the INDEX line |

- **A candidate:** a register book of kind `paying` (`books.json`; steps 5 and 6 answered), or, under distinct_bets, of
  kind `confirmed` with step 6 failed on the Calmar alone (`combine.calmar_only`; 290 candidates on 2026-12-21, 160 of
  them paying), with a common record: its
  chart file `04_backtest/<run>/common/backtests/<plan id>/chart_bars.csv.gz` and its result
  `orchestration/common_record/<run>/<plan id>.json` (both, the interface of step 9).
- **The list compared:** the sorted keys of the candidates, against `candidates` in the `portfolio.json` of the last
  version built this way (the INDEX's order).
- **The rules in force** (2026-12-02): one place names them, `RULES` in `helper/update.py` (`RULE_SETS[IN_FORCE]`:
  distinct_bets's text since 2026-12-20; the table above is `RULES_BRIEF_ORDER`): one line per rule, with its parameters (rule 1's 10 %, rule 4's bar and its 365 days, read from the code's constants, so a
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

## Which version trades: three questions, three tests (the operator, 2026-12-21)
**The question:** a new version exists; does it replace the one that trades? Each test answers one question, in this
order, and nothing after the third reopens the choice.
| # | Question | Test | What it can do |
|---|---|---|---|
| 1 | Which way of building is better? | the replay of the past without hindsight (`../portfolio_rule_judge/`), all its years | decides the rule in force |
| 2 | Is the new version better than the live one? | both as they would trade live (the live coins and account, the same accepted fall, measured costs and whole units), over all the years, the days since the last research window read with them | decides, only if 1 agrees |
| 3 | Does it still behave normally on data nobody used? | the final test: unused coins (step 12), or the days since the last research window (`../forward_record/`'s rule) when no coin is left | **can only stop it**: it must beat holding the same coins, and stay above the worst 10 % of its own past stretches of that length |

- **Never:** a choice between two versions on one short period (on 2026-12-21, 110 days were read as a choice; v8 leads v27 in 26 %
  of all such periods though v27 is the better over ten years); returns compared at different sizes.
- **The error is shown beside each result; it blocks nothing.** Question 2 is read on years the research saw: said each time.
- **The live preparation** (`live_preparation/00_plan.md`) comes after and does not judge the version: it asks whether
  the bot trades it as the backtest does, on the host. A failure there is a fault of the bot or the host to repair.
- **The switch itself** is the operator's go.
- **First use (v27, 2026-12-21): to be taken again.** v27 was chosen before it was asked whether each strategy can be
  traded live on every live coin; two gaps were found after (`../../runs/V8_AGAINST_V27_RUN.md`, "Correction").

## What a run adds to the portfolio (next steps A8, 2026-11-27; `helper/addition.py`)
**The question:** did this run, or this batch (a list of runs), make the portfolio better? A run is judged by the
final product, not by its count of confirmed and profitable strategies (night 9: 11 candidates, almost nothing added).

**The rule:** the portfolio is built twice by the rules in force (`update.IN_FORCE`, today "distinct_bets"; until
2026-12-21 it kept brief order and rule 5 of its own) on the common records, as step 10 builds it: **with** every
candidate, and **without** the candidates of the run or batch. Both are then measured on the **same coin-days** (the
coin-days on which both have a return), and the reading reports for both:
- Sharpe, yearly return, worst fall, and the yearly return at a worst fall of 20 % with its scale (A11);
- the same on each window (`../../common/period.md`, since 2026-11-30: windows named with their year, in place of the
  calendar years; the window's return at a 20 % fall uses the whole period's scale: one scale per
  portfolio, not one per year);
- which strategies entered the portfolio with the run, and which left it.

In the code (`addition.py`) both are built by brief_order (the paying candidates, brief order, rule 5), not by the set
in force (Open, below). It decides nothing and is in no rule: no version is built, nothing is written in `portfolios/`. It writes one small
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
| 2026-12-03 | **Rule 5 kept** (fixed: 1 ÷ the number of strategies in its most crowded box); **"box of the day" rejected**: on each coin-day, 1 ÷ the number of strategies placed in the box it trades that day (the coin's regime at the previous close, the side of the position held then; outside its boxes, its fixed weight) | the operator (the builder's recommendation; `../../runs/RULE5_BOX_OF_THE_DAY_RUN.md`) | no gain at equal risk: on v8's 15 strategies +77.4 % a year at a 20 % fall against +80.1 % (Sharpe 2.22 against 2.16), better in all 14 falling windows and worse in 15 of the 18 others, the same from 2022 (+38.1 % against +38.3 %); the money moved mostly to the short boxes (money in a short position x 1.52, long x 1.12). **Finding:** the long/short mix is the real question, a choice for the portfolio layer (topic 44; not built) | the rule as measured (its option was built, measured on commit 069bc3188bc, then removed: unused code is not kept); topic 53's option D (money moved to the strategies in a position that day) stays parked: box of the day was its smaller first step |
| 2026-12-04 | **No admission gain test**: a strategy is not refused because the portfolio does better without it (leave-one-out, or greedy removal while a removal gains); rules 1 to 5 stay as they are | the operator (the builder's recommendation; `../../runs/NIGHT_ADMISSION_GAIN_RUN.md`) | **out of sample it is worse than the rules**: chosen on windows 1-18, judged on windows 19-32 at equal risk (each at its own 20 %-fall scale), v8's candidates: leave-one-out +31.5 % a year at a 20 % fall against the rules' +38.3 %, better in 3 of 14 windows (luck 99 %); greedy +38.7 % but 6 of 14 and Sharpe 1.41 against 1.46; v10's: +35.3 % and +34.6 % against +39.5 % (4 and 5 of 14). A strategy's gain on one half says nothing of the other (rank correlation -0.07 and +0.01), and it would have refused 103-02, which helped on 19-32 (9 of 14) | the gain test in both forms (measured, never built into combine) |
| 2026-12-04 | **No admission by the Sharpe condition** ("a candidate enters only when its Sharpe on its common record exceeds its correlation with the portfolio of the others times that portfolio's Sharpe"); **nor the direction read on the recent half of the windows** | the operator (the builder's recommendation; `../../runs/NIGHT_TEST_ADMISSION_SHARPE_DIRECTION_RUN.md`, proposed by `NIGHT_LOOP_AIM_RUN.md`) | **out of sample it is worse than the rules**: read on windows 1-18, judged on windows 19-32, v8's candidates +35.7 % a year at a 20 % fall against +38.3 % (Sharpe 1.424 against 1.458), better in 5 of 14 windows (luck 91 %); v11's +35.7 % against +39.5 % (1.424 against 1.473), 3 of 14 (99 %); in sample it trades return at equal risk for Sharpe (v8: Sharpe 2.171 against 2.161, +77.4 % against +80.1 %). The recent-half direction predicts a box's help no better than every window (box level, rolling cuts: rho +0.16 against +0.12, both noise) | both options (built on branch `night-test-admission-sharpe-direction`, commit 7080e434551, measured, not brought: unused code is not kept) |
| 2026-12-05 | **Step 10 also builds when a candidate's common record changes** (its daily chart file or step 5's answer on it); each version keeps one sha256 per candidate's record and says what changed (`built_because`) | the operator ("Go for 1", on the designer's recommendation) | a version must match the records it is built from. Seen: the stable-bars rerun (topic 62, 2026-12-04) changed 17 records, one of them losing step 5 (047-01.b1), and no version was built because the list and the rules were the same: v15's stored numbers (Sharpe 2.173) stayed those of the earlier records (2.122 measured again) | a version only when the list or the rules change (the rule until then: a stale version stands); a hash of the whole result file (its time and seconds change on any rerun: identical versions) |
| 2026-12-06 | **Rule 2 on evidence** (topic 63): a book is not admitted when, in a box it is placed in, its return is shown negative (t ≤ -2, step 5's level), no longer when its mean is ≤ 0 | the operator ("Go for 1") | the intent of 2026-12-02 kept (a losing box costs the portfolio); "losing" claimed on evidence, as everywhere in the workflow; v16 had dropped 3 books on means within their noise (t -0.00, -0.02, -0.62). Measured, not chosen by it: 17 books, Sharpe 1.996 against 14 and 2.006 (`../../runs/topic63_rule2_evidence/`) | a band in bp (a number by hand); the sign (noise); "improves the portfolio's Sharpe" (chosen on the data it is judged on); no box condition (the intent lost) |
| 2026-12-21 | **Which version trades: three tests, one question each** ("Which version trades" above); **v27 replaces v8 live** once its live preparation is done | the operator ("We need a fair logic on which decision should be taken by which test"; "Yes") | two versions had been compared on 110 days while ten years were available | the live preparation as a fourth test: it judges the bot, not the version |

Built 2026-12-01 (`../../runs/COMBINE_RULES_BUILD_RUN.md`); versions v1 to v6 were built by the earlier rules and are
not rebuilt. Rule 2's two additions and step 10's rules trigger built 2026-12-02
(`../../runs/COMBINE_RULES_ADMISSION_WEIGHTS_RUN.md`); v1 to v7 are not rebuilt; the next `update.py` call builds v8,
the rules having changed.

## Input
The register (`../ideas_similarities_check/register/books.json`, each book's `side`), each book's records (steps 5
and 6; step 4's chart file: positions and value per coin and day), the coins' daily data, the unseen coins' results
(1u; read only by `judge_unseen.py`, for v1, v2, v2b).

## Output
`orchestration/combine/portfolios/<version>/`: `boxes.csv` (each strategy's presence and times the market per box, its
boxes, its return there), `portfolio.json` (the strategies, their boxes and weights, the commit), `measures.json`
(in-sample; then the unseen coins; the overlap shown); one line per version in `portfolios/INDEX.md`.
Versions by rule (steps 10 to 12): the same folder, `boxes.csv` read on the common records, `portfolio.json` with
`records: common`, `candidates` and `rules` (the rules in force that built it, since 2026-12-02), `rule_set` (a version built by distinct_bets), `records_sha256` and `built_because` (since 2026-12-05), `measures.json` with `portfolio_coins`, `ready` and, after step 12, `final_test`;
their lines in INDEX.md's second table ("Versions by rule"); `sizing.json`, the version's sizing factors on its coins (coin factors, correlation factor, max drawdown factor: `../../common/sizing.md`; `helper/sizing.py`, since 2026-12-07; `sizing.py VERSION --coins ... --accepted-fall ...` for another coin list or fall, as the live tool needs); `measured_again.json` when a version built before a
change of measure is measured again by the current one (`update.py --measure-again`: its strategies and weights as
stored, its `measures.json` untouched); `additions/<name>.md`, what a run or batch adds (A8);
`final_tests/<final group>.json`, one per final group (with the operator's decision, filled by hand), and
`final_tests/<final group>/` (`report.md`, `analysis/`: the report, "The final test" above);
`honest.json`, `honest.daily.csv.gz`, `honest.held.json.gz` (the version's honest figure, `../portfolio_rule_judge/`)
and `figures` in `measures.json`; a version asked by name with `--rules` (not in the v sequence; its INDEX line in the
same table);
the final records in `04_backtest/<run>/<final group>/backtests/<plan id>/` (per coin, made by step 9's runner
`common_record.backtest` with the final coins, joined 2026-11-27: one runner for steps 9 and 12), with the book's chart
file over the final coins.

## How to call it
```
VENV_PYTHON orchestration/combine/helper/boxes.py [--kind KIND] [--out FILE]   # each register book's presence by box (default: paying)
VENV_PYTHON orchestration/combine/helper/combine.py --version NAME    # a version, by the rules above
VENV_PYTHON orchestration/combine/helper/update.py                    # steps 10 and 11: a version if the list, the rules or a record changed, then its honest figure and its analysis (../portfolio_analysis/)
VENV_PYTHON orchestration/combine/helper/update.py --measure-again VERSION [VERSION ...]   # a built version, by today's measures
VENV_PYTHON orchestration/combine/helper/update.py --rules SET --name NAME   # one version by a named rule set
VENV_PYTHON orchestration/combine/helper/update.py --honest VERSION [VERSION ...]   # the honest figure of these versions
VENV_PYTHON orchestration/combine/helper/sizing.py VERSION [--coins C,...] [--accepted-fall F] [--write]   # the sizing factors
VENV_PYTHON orchestration/combine/helper/judge_unseen.py --version NAME   # the unseen coins, for v1, v2, v2b
VENV_PYTHON orchestration/combine/helper/addition.py --runs RUN [RUN ...] [--name NAME]    # A8: what a run or batch adds
python3 orchestration/combine/helper/final_test.py VERSION [VERSION ...] --python VENV_PYTHON [--expected FILE] [--resume]   # step 12, once per final group (several versions need --expected)
```
- The environment (`common/pinned_environment.md`, E16, 2026-12-02): the helpers run only on the pinned venv; `final_test.py`, started with another Python and `--python VENV_PYTHON`, starts again on the venv; the others take no `--python`: started with another Python, they refuse.
Why this cannot leak: it reads finished records after the fact; each day's regime uses closes up to that day.

## Done when
The box reader's tests pass (hand-made records whose boxes are known); rule 4 on the days of the shared boxes and
the two variants of one idea both entering: their tests pass (`helper/test_update.py`, 2026-12-01); on night 7's specialists it gives the regime
their idea names; a first version is built and judged on the unseen coins against (a) and (b).

Steps 10 to 12: their tests pass on hand-made records (`helper/test_update.py`: a changed list builds a version, an
unchanged one does not, ready and not ready against holding, the final test's refusals, its record before the run);
status 2026-11-26: met on hand-made records only; no common record exists yet, and no final test has been made
(`../../runs/BUILD_A4_PORTFOLIO.md`). On 2026-12-21: 291 register books have a common record; two final tests made,
`final_XLM-SOL-DASH-UNI-LINK-FET-SHIB` (v8, decision "go", 2026-12-03) and `final_ICP-CVX-QNT-MANA` (`a1218_today` and
`a1218_distinct_bets`, done, decision empty). Tests on 2026-12-21: `test_update.py` 31, `test_boxes.py` 5,
`test_sizing.py` 3, `test_addition.py` 2.

Holding from the data files (A10), the return at a 20 % fall (A11) and what a run adds (A8): their tests pass
(`helper/test_update.py`, `helper/test_addition.py`); v3 and v4 measured again, nights 7 to 9 read; status 2026-11-27:
built (`../../runs/BUILD_A8_A10.md`).

The final test's plan rule, refusal and report (2026-12-02, `helper/test_update.py`; the whole test end to end on
three portfolio coins standing in for the final group: `../../runs/FINAL_TEST_REPORT_BUILD_RUN.md`).

## Open
- Open (found 2026-12-21, not decided): `addition.py` builds "with" and "without" by brief_order (`up.candidates` and
  `up.select` without the parts in force), while step 10 builds by distinct_bets: what a run adds is measured on a
  portfolio that is not the one in force.
- Open (found 2026-12-21, not decided): the reasoning layer's judge (`../../reasoning/judge/helper/judge.py`) weighs an
  added or removed strategy by `rule5` and checks the file's weights against it (`rule5_check`); a distinct_bets
  version's weights are equal risk, so the check fails and the new weights are not those of the rules in force.
- Open (found 2026-12-21, not decided): a version built by brief_order carries no `rule_set` (`update.build`); only its
  `rules` text tells it.

## What this function does not do
It does not change a strategy, choose ideas (step 7 and `select_next` never read it), read the unseen results to
choose, move money by the day (parked), or trade (the portfolio layer, P5); decide go or no-go after the final test (the operator does); nor, after it, draw
the next final group (step 13) or restart the research.
