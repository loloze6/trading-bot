# Night of 2026-12-18, session A: the portfolio rule

## State (updated at each stage; read first when resumed)
**2026-12-18 05:58 UTC** (resumed 05:48 after the usage limit, 03:37 to 05:40, and a fresh container). Branch
`night20261218-portfolio-rule`, now with session E's branch to `6f6d8b2400f` (merged at `4835cb8e280`: 8 of the 10
Calmar-only common records). Venv `/home/user/venv`; judge cache
`PORTFOLIO_RULE_JUDGE_CACHE=/tmp/claude-0/s/609300344799/scratchpad/judge_cache`. **Done:** stages 1 to 5 (see the
table of stages); the designer's question 2. **Running:** question 1 (`q1_2026_by_strategy.py`, tracked task). **Next:**
question 1's reading; the judge on `today` and `distinct_bets` with the 8 new records; at 07:15 the third version
`a1218_distinct_bets_full` with the records that exist then; **the final message to the designer at 08:00 UTC** (the
designer, 05:47). The cards' tests: 441 passed, 1 failed (`common/test_portfolio_book.py::test_reproduces_the_reference_daily_return`:
the live v8's reference, session E's finding: 001-01's record rerun on 2026-12-15; not touched here); run with `-x`, so
the tests after it were not run.

## The result in brief (06:47 UTC; the tables are in the stages below)
**Warnings first:** session 1 tried about 90 rule variants on these years (the luck figures count one comparison
each); step 5's verdicts, the ideas and the rules' design still read all years; 2026 (2 windows, 8 months) goes
against the new rule; the final draw is weak evidence.
| | today's rules | the new rule ("distinct bets") |
|---|---|---|
| **honest, same 25 coins and windows, 2018-2026, at a 20 % worst fall (stage 4)** | +41.4 % (Sharpe 1.56) | **+59.6 % (2.02)**; 17 of 24 windows (luck 3.2 %); 20 of 20 drawn tie-breaks above |
| 2018-21 / 2022-25 / 2026 at one scale | +76.2 / +24.3 / **+2.0 %** | +105.9 / +41.0 / **-6.3 %** |
| at the same money in the market (41 % of capital on average) | +41.4 % | +57.1 %; return per dollar 1.39 against 1.00 |
| final test, ICP, CVX, QNT, MANA (2021-01 to 2026-08) | Sharpe 0.64 (holding 0.69); +8.3 % at a 20 % fall | Sharpe 0.70; +12.4 %; 10 of 17 windows (luck 31 %): cannot tell them apart |
| each part alone (admission / largest set / equal risk) | | +42.4 / +24.3 / +42.5 %: only the three together carry |
| with E's 10 records / with the direction run's 7 too | +38.1 / +39.0 % | +59.9 / +70.5 % (the 7's part not out of sample) |
| the live v8, honest (its own rules, the books before it) | +26.3 % (1.40) against +68.2 % stored | |
**Ready and proven:** the definitions card (`common/distinct_bets.md`); the judge (`orchestration/portfolio_rule_judge/`,
session 1's numbers exactly); the rules by version in `combine` (today's rebuild v24 exactly); two figures per
version (v8 onward); the final test of several versions in one test event, with `--resume`. **Not proven:** the new
rule on 2026 and on a strong new draw; the direction run's strategies on unseen years; the cards' tests after the one
known failure (run with `-x`).
**For the operator** (each for approval): (1) adopt "distinct_bets" as the rules in force, or keep today's: the main
evidence (stage 4) says adopt, the draw cannot tell, 2026 says caution (its loss comes from the equal-risk weights:
question 1); (2) the honest figure beside every version (INDEX column, `measures.json`), and step 10 running the judge
after each version; (3) the final test's two changes: several versions in one test event (versions and expected
outcomes fixed before the first run) and the narrow `--resume` after a machine stop; (4) merge into master: nothing
tonight.

## The need (re-read at each stage)
**Make the live trading (the portfolio and its coins) stronger: a higher yearly return at the accepted worst fall, on
years not used to choose.**

**This session's own need:** the portfolio's new rule made standard and tested cleanly: its words defined (a bet, the
same bet, a set of distinct bets, the largest set, a share of the portfolio's risk); the honest judge a standard tool;
the rule a version of the portfolio's rules; today's rules and the new rule compared on the same coins and windows,
only the rule of creation changing; then both on a new final draw.

**Session 1's warnings, in front of every table:** about 90 rule variants were tried on these years
(`NIGHT_20261217_PORTFOLIO_CREATION_RUN.md`), so a luck figure understates chance; on 2026, the one span no step-6
verdict saw, the new rule is below today's (8 months).

## The operator's decisions (2026-12-17, verbatim)
- Two figures per version, rules judged year by year on the past only: "you suggestion sounds ok".
- The rule: ""keep the largest set of really different bets" ok if we define properly and cleany the terms "set" and
  "bets" meaning busines definition and card."
- Its test: "ok but we still need to compare the versions of portfolio on same coin and window to take only the
  variable "rule of creation". Still ok to test it also on new draw as well. Ok for change."

## Stages
| # | Stage | Status |
|---|---|---|
| 1 | the definitions card (`common/distinct_bets.md`) | done 23:42 |
| 2 | the honest judge, a standard tool; two figures per version | done 02:14 |
| 3 | the new rule as a version of the rules (`update.RULES`); v24 rebuilt exactly; the Calmar-only books' common records | rules by version built; v24 rebuilt exactly 00:05; 10 common records: running |
| 4 | today's rules against the new rule, same coins and windows, by the honest judge | done 01:44 (without the 10) |
| 5 | the final test of both versions on the new final draw (session E's) | done 03:11: F2 leaning F1 |
| 6 | the night before's finds (E's 10, the direction run's 7) | done 06:45 (the 7's gain not out of sample) |

## Stage 1 (23:35 to 23:42 UTC): the definitions, before any code
**Written:** `common/distinct_bets.md` (and its line in `common/README.md`): a bet, the same bet, a set of distinct bets,
the largest set, a share of the portfolio's risk, each with its reason and a real example
(`night_20261218/portfolio_rule/definitions_examples.py`, `definitions_examples2.py`, their `.json`).
**Where the card departs from the designer's draft, and why:**
| Draft | Card | Why |
|---|---|---|
| a bet: "a situation in a coin's bars and the move it expects after it" | the same, **as it shows in the days it gains and loses**: read from what it earns, not from its idea's words | two ideas written differently catch the same move: 035-02 ("wide swing, low close, rebounds") and 036-01.g1.b1 ("scaled fall rebound") correlate 0.87 on the 1,191 days of their shared box |
| the same bet: "returns move together on the days of the boxes they share" | the same, **in size (or exactly against each other), at or above 0.6, on at least 365 such days**: rule 4's test, named | a mirror is one bet taken both ways; under a year of shared days, not comparable |
| the largest set, tie: "the one whose strategies move together least" | kept, made exact: the lowest sum of the correlations (in size) over the held pairs that share a box; then by key | **this departs from session 1's tie-break** (each held strategy's correlations with the strategies it is related to: no business reason of its own). Today both hold 34, share 25; the sum 86.8 against 91.3. Exact by integer program in 33 s on 202 strategies |
| (none) | a share of the portfolio's risk: weight x covariance with the portfolio / its variance; equal risk contribution = each 1/n | the new rule's weights need the word |
**Measured for the card:** a plain correlation over all days would miss **1,988 of the 6,059** same-bet pairs (33 %)
among the 202 admitted today (the pair above: 0.87 on its box's days, 0.27 over all days): the boxes' days are why
rule 4 is read there. v24's 18 are a set of distinct bets (largest correlation among them 0.595). With rule 5's weights
the largest set's risk shares run from 9.4 % to about 0; with equal risk contribution each carries 2.9 %.
**The rules checked against the definitions:** today's rule 4 (brief order) gives a set of distinct bets, not the
largest; today's rule 5 shares money by crowding, not risk; the new rule's three parts each match one word (admission:
"admitted"; rule 4: "the largest set"; weights: "a share of the portfolio's risk", equal). **A word clash noted:**
`common/bets.py` calls one entry "a bet"; the card says so (one strategy, one bet, many occasions); renaming it is left
to the clean-up.
**Consequence for the rest of the night:** the new rule's tie-break is the card's (least moving together), not session
1's; the judge reports the rule over random tie-breaks too, so the verdict does not hang on either.

## Stage 4, written before its numbers (23:55 UTC): the comparison the operator asked
**The need, re-read.** A higher yearly return at the accepted worst fall, on years not used to choose.
**What changes, and only that:** the rule of creation. The same coins (the 25 portfolio coins' common records), the
same windows (walk-forward, built on windows 1..k, run on k+1, k = 8..31), the same universe of books (every register
book with a common record and a research chart: session 1's 197, plus the Calmar-only books whose common records are
made in stage 3), the same honest admission (step 6 read only on the past), the same judge.
**Rules judged:** `today` (today's rules) and `distinct_bets` (the new rule, the card's tie-break), with 20 drawn
tie-breaks each (random orders for today's, random second weights for the new rule), paired by draw; and each part
alone or by two: `today_plus_admission`, `today_plus_largest`, `today_plus_erc`, `admission_and_largest` (rule 5).
**Expected outcomes:**
| # | Outcome | Reading |
|---|---|---|
| O4a | distinct_bets above today's over 2018-2026 at a 20 % fall, in most windows (luck at or under 5 %), above on most paired draws and its median above today's 90th percentile | the new rule carries on the same coins and windows; to the final draw |
| O4b | above over 2018-2026 but not in most windows, or not over the draws | the gain is a draw of the tie-break or one stretch; not proposed on this test alone |
| O4c | not above | today's rules stay |
| O4d | each part alone at or below today's; together above | session 1's "one rule, three parts" holds with the card's tie-break |
**My expectation:** O4a over 2018-2026, 2018-21 and 2022-25, with the new rule below today's on 2026 (session 1:
+68.3 % against +41.4 % with its own tie-break; its random tie-breaks +54.9 to +63.8 %; I expect the card's tie-break
inside that spread, not at its top). O4d.

## Stage 2 (23:43 to 00:05 UTC): the honest judge, a standard tool
**Built:** `orchestration/portfolio_rule_judge/` (card, `helper/judge_rule.py`, `helper/test_judge_rule.py`, 4 tests
passing). A rule is named by its parts (admission, box exclusion, rule 4 and its tie-break, weights); the judge rebuilds
it at every window's end from what was known then (step 6 recomputed on the research records cut at that date; boxes,
"the same bet" and covariances on common windows 1..k), runs the next window, and judges 2018-2026 at one scale, by
sub-period, window by window against another rule, and over the rule's own tie-breaks (paired by draw). The largest set
and equal risk contribution are **one copy**, in `combine.py` (`largest_set`, `erc`), called by the judge and by the
version builder.
**Proof: session 1's numbers on fixed inputs** (the 197 books with a research chart, today's records;
`night_20261218/portfolio_rule/proof_judge.json`; 9 min 24 s, 3 workers):
| Rule (judge's name) | Session 1 (iteration 37) | The judge | 2018-21 / 2022-25 / 2026 (own scale): session 1 → judge |
|---|---|---|---|
| today's rules, honest (`today`) | +41.4 % (1.56) | **+41.4 % (1.563)** | +103.2 / +26.4 / +1.5 → +103.2 / +26.4 / +1.5 % |
| today's rules, register kinds (`today_in_sample`) | +61.0 % (1.85) | **+61.0 % (1.851)** | +162.7 / +42.2 / +10.2 → +162.7 / +42.3 / +10.2 % |
| C2, rule 5 (`distinct_bets_session1_tie_rule5`) | +48.4 % (1.85) | **+48.4 % (1.848)** | +140.4 / +35.3 / -3.3 → +140.4 / +35.3 / -3.3 % |
| C2 + ERC (`distinct_bets_session1_tie`) | +68.3 % (2.09) | **+68.3 % (2.088)** | +176.5 / +42.7 / -4.6 → +176.5 / +42.7 / -4.6 % |
Held on average 19.2 and 26.4 strategies, as session 1. Every set solved to optimality. **Held.**
**The card's tie-break, first reading** (not yet the comparison: stage 4 adds the draws and the 10 new records):
`distinct_bets` (least moving together, ERC) **+59.6 % (Sharpe 2.02)**, 17 of 24 windows above today's (luck 3.2 %);
inside session 1's random tie-break spread with ERC (+54.9 / +57.3 / +63.8 %), as I expected. With rule 5 the card's
tie-break gives +28.6 % (1.70), at the bottom of session 1's rule-5 spread (+27.5 / +35.8 / +41.3 %): with rule 5 the
tie-break decides a great deal, with ERC little (session 1's iteration 36 again).
**What stays uncorrected** (on every judgement, in the card): step 5's verdicts (common and research records), the
ideas (explored on 2018-21), the rules' own design; 62 books without a research chart are out of the universe.
**Two figures per version:** `update.py --honest VERSION ...` runs the judge on the version's own rules (`today` for
v18 onward, `today_sign` for v8 to v17: rule 2 by the sign), on the books made before the version, and writes
`honest.json`, `measures.json`'s `figures` (in sample, honest, uncorrected) and the INDEX's new column; step 10 now does
it after each new version (recorded, not a gate). v1 to v7: "not judged" (rules not recorded, or built on the research
records). Running after stage 3's records.

## Stage 3 (23:50 to 00:05 UTC, records running): the new rule as a version of the rules
**Built** (`combine.py`, `update.py`, the combine card's section "The rules, by version"): the rules are named sets,
`RULE_SETS` (text) and `PARTS` (the switchable parts): `today` (in force; step 10 builds by it, unchanged) and
`distinct_bets` (admission paying or Calmar-only, `combine.calmar_only`; rule 4 the largest set, `combine.largest_set`,
the card's tie-break; weights `combine.erc_weights`). `combine.choose(..., parts=)` switches each part alone. A version
by another set is asked by name, `update.py --rules NAME --name NAME`, and refused under a name "v" + a number. The
combine tests pass (38).
**Proof by rebuild:** `update.py --rules today --name a1218_today` gives **v24's 18 books, the same weights, the same
boxes, the same box counts and the same "left out" lines** (`portfolio.json` compared field by field: only `version`,
`made_utc`, `commit`, `built_because` and one `records_sha256` differ). The one record that differs is 001-01's
trend-continuation book, remade on 2026-12-15 after v24 (commit `6d3e53f3110`); its boxes.csv rows differ for that
reason. **v24's own books and weights measured on today's records give `a1218_today`'s measures exactly** (Sharpe
1.939, +54.8 % at a 20 % fall, against v24's stored 2.006 and +58.5 %: the record's change, not the code). **Held.**
**The Calmar-only books' common records** (session 1's improvement 6): of 322 confirmed books in the register, 121 failed
step 6 on the Calmar alone; 111 had a common record (made for A2, 2026-11-29); **10 had none** (all from
`loop20261203b_r02/r03/r10` and one `night20261210_c2b`, each with a research chart):
`night_20261218/portfolio_rule/calmar_only_without_common_record.json`. Made by the standard tool
(`common_record.py --register --keys-file`, engine time, no model call). **The 10, by register key:**
- `loop20261203b_r02_run__103-01.g1.b2_range-multiple-three-day-lift_1d`
- `loop20261203b_r02_run__103-01.g2_wide-cluster-short-lift_1d`
- `loop20261203b_r02_run__103-02.g1_calm-chop-width-graded-rise_1d`
- `loop20261203b_r03_run__103-02.d1.e1.d1_wide-day-with-strong-momentum_1d`
- `loop20261203b_r03_run__103-02.d1.e1_wide-day-three-day-rise_1d`
- `loop20261203b_r03_run__103-02_range-over-return-swing-rise_1d`
- `loop20261203b_r03_run__104-02_three-day-range-over-swing-rise_1d`
- `loop20261203b_r10_run__103-01.g2.d1.e1.e1.d1_unusually-wide-low-close-lift_1d`
- `loop20261203b_r10_run__103-01.g2.d1.e1.e1_calm-chop-wide-low-close-lift_1d`
- `night20261210_c2b_run__122-02_concentrated-fall-share-rebound_1d`
**How a common record is made** (the standard tool, unchanged; its card `orchestration/common_record/card.md`): from `strategy_designer_v2/steps_cards/`, `/home/user/venv/bin/python orchestration/common_record/helper/common_record.py --register --keys-file runs/night_20261218/portfolio_rule/calmar_only_without_common_record.json --shard 1/1 --python /home/user/venv/bin/python` (each book's plan and step 5's `measure.py` found as step 9 finds them; the 25 portfolio coins, the windows of `research_2016.json`; it writes `04_backtest/<run>/common/backtests/<id>/`, `orchestration/common_record/<run>/<id>.json`, steps 5 and 6 on it, its INDEX line; a book whose result exists is not run again). Started here 23:58, stopped 00:08 for the final test (no record finished, the partial one deleted). **Session E makes them on its branch** (the designer, 00:53); I merge its commits and build a third version with them.

**The new rule's version** (00:15 UTC): `update.py --rules distinct_bets --name a1218_distinct_bets` (5 min): 259
candidates (148 paying + 111 Calmar-only with a common record), **34 strategies** (13 shared with `a1218_today`), ready
(Sharpe 2.408 against holding 1.064; in sample, all windows: +84.4 % a year at a 20 % fall, against today's +54.8 %).
Its scale (x 9.7 against x 2.4) is not comparable: equal-risk weights add up to 1, rule 5's to about 2.1. Largest
weights: 026-04's Calmar-only version 14.6 %, 077-01.b1 11.8 %, 074-01.b1.d2 (short) 9.8 %, 122-02.d1 6.8 %.
**The 10 Calmar-only records:** the first ran 9 minutes for 6 of 25 coins (about 25 to 30 minutes a book, 4 to 5 hours
for 10); stopped at 00:08 to give the engine to the final test (the operator's one independent check); the tool
resumes them. Neither version holds them; the record says so wherever it matters.

## Stage 5 (00:10 UTC): the final test on the new draw
Session E's draw (the designer, 00:05): ICP, CVX, QNT, MANA (seed 20261218); merged at `b4194f26507`. The designer's
three points: (1) "one test event per group: the versions compared are fixed, with their expected outcomes, before the
first run": done in the code (`final_test.py VERSION [VERSION ...] --expected FILE`, `final_test_versions`; its test) and
the combine card; (2) the draw is weak evidence: said before reading it (below and in the expected outcomes); (3) stage
4 stays the main evidence.
**Written before the first run** (`night_20261218/portfolio_rule/final_test_expected.md`, also in the group's record):
the two versions, why the draw is weak (4 coins, 2022-2026 only, about 42 coin-windows per strategy against 106 for the
old group, v8's books already read on these coins outside the workflow; fair between the two, weak for both; about 12
windows: 10 won needed for a 2 % luck), and the expected outcomes F1 (the new rule above, most windows), F2 (equal
within 0.3 of Sharpe: expected), F3 (clearly below), F4 (both below holding or 0). My expectation: F2 leaning to F1 on
Sharpe; F4 possible for both on 2026. **Started 00:13:04 UTC** (39 strategies on 4 coins).
**Stopped by a container restart at about 00:13:30**, its record written, its first strategy (030-03...d1) partly run,
no result. The rule "one test per group; a run that fails does not give the group back" would have lost the draw
to a machine stop. **Resume, added** (`final_test.py ... --resume`, `final_test.resumable`, its test): allowed only
while the record is still "started", names the same versions in the same order and the same expected outcomes, and
holds no result; the versions' strategies and weights must equal the record's. The partial record of the strategy
that was running was deleted (step 4 skips a record that has one window run). Resumed 00:15:37 (`resumed_utc` in the
record). Told the designer.

## Stage 4 (01:27 UTC): the comparison, the main pair
**Warnings first:** about 90 rule variants were tried by session 1 on these years (the luck figures count one
comparison each); **the new rule is tested WITHOUT the 10 Calmar-only books that had no common record** (the new rule
on the present pool, not on its full pool); step 5's verdicts, the ideas and the rules' design still read all years;
2026 goes against the new rule.
**The frame:** the 197 books with a common record and a research chart, the 25 portfolio coins, walk-forward k = 8..31
(windows 9-32, 2018-04 to 2026-08), step 6 read only on the past; only the rule changes. 20 drawn tie-breaks per rule,
paired by draw (`night_20261218/portfolio_rule/stage4_main.json`, 39 min, 2 workers; table by `stage4_table.py`).
| Rule | held | 2018-2026 at a 20 % fall (Sharpe) | windows above today's (luck) | 2018-21 at one scale (Sharpe) | 2022-25 | 2026 | 20 drawn tie-breaks 10 / 50 / 90 % |
|---|---|---|---|---|---|---|---|
| today's rules | 19.2 | +41.4 % (1.56) | | +76.2 % (2.36) | +24.3 % (1.03) | **+2.0 %** (0.20) | +26.2 / +31.7 / +36.3 % (brief order above all 20) |
| **distinct_bets** | 26.4 | **+59.2 % (2.01)** | **17 of 24 (3.2 %)** | +105.9 % (2.70); 7 of 10 | +40.4 % (1.62); 9 of 12 (7.3 %) | **-6.3 %** (-0.33); 1 of 2 | **+54.4 / +58.9 / +66.5 %**; 20 of 20 above today's paired draw; its own at the 55th percentile |
(Worst fall at the one scale: today's 16.0 / 18.4 / 10.6 % by sub-period; the new rule's 16.7 / 18.8 / 14.5 %.)
**Reading: O4a on 2018-2026, 2018-21 and 2022-25; 2026 against.** The new rule is above today's over 2018-2026 by
17.8 points, in 17 of 24 windows, and above today's whatever the tie-break of either (every drawn new-rule set above
every drawn order of today's but today's own brief order, which is above all 20 of its draws: brief order is lucky).
On 2026 (8 months, 2 windows; the only span no step-6 verdict saw) it is 8.3 points below. **The card's tie-break**
(least moving together) gives +59.2 %, the median of its draws; session 1's tie-break gave +68.3 % on the same
frame (its 95th percentile: luck). The definitions card's choice costs nothing against a typical draw and drops a
lucky one: the honest number for the new rule is about +59 %, not +68 %.
**Not proven to optimality:** at 2 of the 24 steps (k = 22, 23) the tie-break's second stage stopped at its 5-minute
limit and the best set found was used (the size is exact). The figure +59.2 % against +59.6 % in the proof run (where
the last tie-break was by brief order, before it was set to the key's name) shows how little that changes.

**The exact figure is +59.6 %:** the parts run (below, lighter load) solved every set to optimality and reads the new
rule at **+59.6 % (2.02), 17 of 24 windows**; the main run's +59.2 % came from its 2 time-limited steps. The solver's
limit is raised to 15 minutes (`combine.largest_set`), so the answer does not depend on the machine's load.

## Stage 4: what each part adds (01:44 UTC)
(`night_20261218/portfolio_rule/stage4_parts.json`; the same frame; each rule's own tie-break; WITHOUT the 10.)
| Rule | admission | rule 4 | weights | held | 2018-2026 at a 20 % fall (Sharpe) | windows above today's (luck) | 2018-21 / 2022-25 / 2026 at one scale |
|---|---|---|---|---|---|---|---|
| today's rules | paying | brief order | rule 5 | 19.2 | +41.4 % (1.56) | | +76.2 / +24.3 / +2.0 % |
| + the admission alone | + Calmar-only | brief order | rule 5 | 23.4 | +42.4 % (1.70) | 13 of 24 (42 %) | +78.8 / +26.4 / -6.9 % |
| + the largest set alone | paying | largest set | rule 5 | 20.7 | +24.3 % (1.59) | 6 of 24 | +45.8 / +14.0 / -5.7 % |
| + equal risk alone | paying | brief order | ERC | 19.2 | +42.5 % (1.72) | 12 of 24 (58 %) | +76.9 / +26.8 / -2.7 % |
| admission + largest set | + Calmar-only | largest set | rule 5 | 26.4 | +28.6 % (1.70) | 8 of 24 | +49.1 / +19.0 / -2.1 % |
| **all three (distinct_bets)** | + Calmar-only | largest set | ERC | 26.4 | **+59.6 % (2.02)** | **17 of 24 (3.2 %)** | +105.9 / +41.0 / -6.3 % |
**Reading: O4d holds.** No part alone beats today's beyond noise; the largest set with rule 5's weights is below
today's (rule 5 gives a strategy alone in a box a full place: with many distinct bets the money goes to the ones alone
in their box, whatever their risk); with equal risk contribution the many distinct bets carry the gain. One rule, three
parts, as session 1 found; here with the definitions card's tie-break and the judge as a standard tool. Every part
with the Calmar-only books is below today's on 2026.

## Stage 2, the two figures per version (02:14 UTC)
`update.py --honest a1218_today a1218_distinct_bets v24 v8 v18 v9 ... v23 v3 ... v7` (`honest_versions_log.txt`, 28
min): each version's own rules, on the books made before it (with a common record and a research chart), step 6 read
only on the past; `honest.json` (with its daily series and held names) in the version's folder, `measures.json`'s
`figures`, the INDEX's new column. **The in-sample figure is the one the INDEX showed** (its `measured_again.json` when
the version was measured again: v3, v4, v8, v15; else as built).
| Version | its rules | in sample: yearly at a 20 % fall (Sharpe) | **honest: 2018-2026 at a 20 % fall (Sharpe)** | gap |
|---|---|---|---|---|
| **v8 (live)** | rule 2 by the sign, brief order, rule 5 | +68.2 % (2.08) | **+26.3 % (1.40)** | -41.9 |
| v9 to v14 | the same | +78.7 to +80.4 % | +25.7 to +27.0 % | about -53 |
| v15 to v17 | the same | +65.5 to +66.7 % | +27.0 % (1.43) | about -39 |
| v18 to v20 | rule 2 by evidence (t), brief order, rule 5 | +57.3 % (1.99) | +33.9 % (1.53) | -23.4 |
| v21, v22, v23 | the same | +57.3 % | +34.7 / +43.4 / +41.4 % | |
| v24 (today's rules) | the same | +58.5 % (2.01) | **+41.4 % (1.56)** | -17.1 |
| a1218_today (= v24's books, today's records) | the same | +54.8 % (1.94) | +41.4 % (1.56) | -13.4 |
| **a1218_distinct_bets** | the new rule | +84.4 % (2.41) | **+59.6 % (2.02)** | -24.8 |
| v3 to v7 | not recorded (v1, v2 on the research records) | +47.9 to +60.8 % | not judged | |
**Reading.** Every version's stored figure is far above its honest one, and the gap is largest for the versions of
rule 2 "by the sign" (v8 to v17: the honest level is about +26 %, half of rule 2 "by evidence"'s about +34 to +41 %).
**The live v8's honest expectation is about +26 % a year at a 20 % worst fall (Sharpe 1.4), not +68 %.** Session 1's
+33.6 % for "v8's list" was today's rules (rule 2 by evidence) on v8's books and A2's; this is v8's own rule on the
books made before v8. The honest figures read **today's records** (001-01's common record rerun on 2026-12-15, session
E's finding on v8's reference tests): the stored v8 figure reads the older one. Uncorrected in every honest figure:
step 5's verdicts, the ideas, the rules' design. The new rule's honest figure is the highest of every version.

## Stage 5's reading (03:12 UTC): the final test on ICP, CVX, QNT, MANA
**Said before reading (the expected outcomes file):** weak evidence: 4 coins, short history, v8's books already read
on these coins outside the workflow; fair between the two versions, little power. **The new rule is tested without the
10 Calmar-only books** (the present pool). About 90 variants were tried by session 1 on the research years; this draw
is the one check none of that search saw.
Done 03:11 UTC (the record `orchestration/combine/final_tests/final_ICP-CVX-QNT-MANA.json`, the reports
`final_ICP-CVX-QNT-MANA/<version>/report.md`; the reading `night_20261218/portfolio_rule/final_test_reading.py`, `.json`).
The coins have data from 2021-01 (17 windows, w16 to w32), not only from 2022.
| On the final coins, 2021-01 to 2026-08 | today's rules (`a1218_today` = v24) | the new rule (`a1218_distinct_bets`) |
|---|---|---|
| strategies | 18 | 34 |
| Sharpe after costs (holding the same coins 0.688) | 0.642 (below holding: the workflow's bar not met) | **0.703** (above holding by 0.015: met) |
| yearly return / worst fall, as built | +12.1 % / 28.5 % | +5.3 % / **8.7 %** |
| yearly at a 20 % worst fall (scale) | +8.3 % (x 0.67) | **+12.4 %** (x 2.43) |
| windows above the other, each at its own scale | | **10 of 17** (luck 31 %) |
| Sharpe by year 2021 / 22 / 23 / 24 / 25 / 26 | 1.70 / -0.21 / 1.80 / 0.67 / -1.31 / **-2.19** | 1.55 / 1.07 / 0.97 / 0.92 / -0.03 / **-2.85** |
**Reading: F2, leaning to F1, as expected; F4 for today's rules.** The draw cannot tell the two apart (Sharpe within
0.06; 10 of 17 windows, luck 31 %). What leans to the new rule: a fall three times shallower as built, so more return
at the accepted fall (+12.4 % against +8.3 %), and better years 2022, 2024, 2025. Against it: **2026 again** (Sharpe
-2.85 against -2.19), the same sign as on the research years. Both earn far less here than on the portfolio coins
(Sharpe 0.6 to 0.7 against 1.6 to 2.0 honest): new coins, a short and hard span, and v8's earlier reading of these
coins was weak too.

## The designer's question 2 (03:25 UTC): the final coins' low figures: the coins or the dates?
Both rules earn about +8 to +12 % a year at a 20 % fall on the four final coins against +41 to +60 % on the 25 research
coins. The same two versions on the research coins **over the final test's own dates** (2021-01-02 to 2026-08-31,
2,052 days) separate the two (`night_20261218/portfolio_rule/q2_like_for_like.py`, `.json`; each figure at its own
scale on its span; the new rule WITHOUT the 10):
| Yearly at a 20 % fall (Sharpe) | research coins, 2016-2026, as built | research coins, 2018-2026, honest | **research coins, 2021-01 to 2026-08, honest** | research coins, 2021-01 to 2026-08, as built | **final coins, 2021-01 to 2026-08** |
|---|---|---|---|---|---|
| today's rules | +54.8 % (1.94) | +41.4 % (1.56) | **+30.9 % (1.30)** | +38.2 % (1.62) | **+8.3 % (0.64)** |
| the new rule | +84.3 % (2.41) | +59.6 % (2.02) | **+40.6 % (1.69)** | +56.5 % (2.03) | **+12.4 % (0.70)** |
| holding the coins (Sharpe) | | | 0.62 | 0.62 | 0.69 |
**Reading.** Like for like (honest, the same dates), the drop from the research coins to the final coins is about 23
points for today's rules (+30.9 to +8.3 %) and 28 for the new rule (+40.6 to +12.4 %); the dates (2021-26 against
2018-26) explain about 10 and 19 points before that. **Most of the gap is the coins, not a worse market:** holding the
final coins did as well as holding the research coins on these dates (Sharpe 0.69 against 0.62). The strategies earn
less on coins no step chose them on: the final test's very purpose. The new rule keeps its lead in both readings
(+9.7 points honest on the research coins, +4.1 on the final coins, at the same dates).

## The designer's question 1 (06:10 UTC): where 2026's difference between the two rules comes from
**2026 is 2 windows of the 24 judged (w31 and w32, 2026-01 to 2026-08: 8 months of about 8 years).** For each step
k = 18..31, each rule's held strategies and weights were rebuilt (the judge's own functions) and each strategy's
contribution to the portfolio's return in window k+1 read (`common/contribution.md`: weight x return on a coin-day /
the coins of that day), at the rule's own one scale (`night_20261218/portfolio_rule/q1_2026_by_strategy.py`, `.json`;
WITHOUT the 10). Sums of daily contributions, in points of return; 2022-25 as the control.
| | today's rules | the new rule | today's + equal risk only |
|---|---|---|---|
| 2026: all held strategies | **+2.2** | **-3.5** | -1.0 |
| 2026: strategies held by both rules | +0.6 | **-5.2** | |
| 2026: strategies held by one rule only | +1.5 | +1.7 | |
| 2026: the Calmar-only strategies (the new admission) | | -0.2 | |
| 2026: losing strategies (of those held); the worst 3's share of the losses | 7; 86 % | 15; 53 % | 6; 90 % |
| 2022-25 (control): all held / held by both / one rule only | +97.7 / +60.1 / +37.7 | +146.4 / +82.0 / +64.4 | +103.9 |
**The strategies that carry 2026's loss** (new rule, points): 074-01.b1.d2 (the short "run-break fade") -3.9 (today's
-2.0), 031-01.g1.g1.g2 (volatile weekends) -3.1 (-2.4), 011-01's Calmar-only weekend version -1.9, 031-01.g1 (weekly
gains into Saturday) -1.9 (-1.6), 017-01.g2 -1.8; the winners 122-02.d1 +2.5, 031-01.g1.d3 +2.3.
**Reading.** The difference is **the weights, not the admission nor the set**: the strategies only one rule holds
cancel out in 2026 (+1.5 against +1.7), the Calmar-only strategies add -0.2, and the strategies both rules hold turn
from +0.6 to -5.2. Equal risk contribution gives the quiet strategies more money and the portfolio a larger scale to
reach the same 20 % fall (x 7.8 against x 2.9); the short 074-01.b1.d2 holds 12 % of the money against 9 to 10 % under
today's, and the weekend 031-01 books keep their share at the larger scale; in 2026 they lost. Today's rules with
equal risk alone show the same turn (+2.2 to -1.0). It is spread (15 losers; the worst 3 are half the losses), not one
strategy. In the control years the same mechanism is the gain (+82.0 against +60.1 on the shared strategies). **It is
the price of equal risk on a stretch where the quiet strategies and the short lose together;** 2 windows cannot tell
whether that is a change or a draw.

## The third version, with every Calmar-only common record (06:20 UTC)
Merged: session E's 10 records (`c212313c424`; 7 confirmed, 3 inconclusive on the common record: 103-02.g1, 103-02,
104-02) and the direction run's 7 (`v8coins_direction_run` at `fba1150ecfb`; merged whole at `c4a44d987cf`: 6 of them
confirmed with step 6 failed on the Calmar alone on their own run, 135-02.b1 inconclusive on the common record; 2 more
of its register books have no common record). **No special case:** every book goes through the rule's own admission.
**`a1218_distinct_bets_full`** (`update.py --rules distinct_bets --name a1218_distinct_bets_full`): 275 candidates
(148 paying + 127 Calmar-only with a common record), **36 strategies**, ready (Sharpe 2.432 against holding 1.064).
Against `a1218_distinct_bets` (34): 29 kept, 7 in, 5 out.
| Book | What the rule did | Weight |
|---|---|---|
| E's 103-02.g1, 103-02, 104-02 | not admitted: step 5 inconclusive on the common record | |
| E's 103-01.g1.b2, 103-01.g2, 103-02.d1.e1 | the same bet as 006-04.g1 (held) | |
| E's 103-02.d1.e1.d1 | the same bet as 022-02.b1 (held) | |
| E's 103-01.g2.d1.e1.e1 | the same bet as 018-05.b1 (held) | |
| **E's 103-01.g2.d1.e1.e1.d1** | **in** (and 103-02.g1.d1.b1.g2, the same bet, out) | 3.2 % |
| **E's 122-02 (Calmar-only)** | **in**, in place of 122-02.d1 (paying), the same bet | 6.1 % |
| the direction run's 135-02.b1 | not admitted: step 5 inconclusive on the common record | |
| **the direction run's 134-01.g1.g1.g1.b1.b1.d1** ("the sharpest unrecovered fall continues") | **in** | 4.9 % |
| the direction run's other 5 (134-01.g1.b1.g1, .g1.b1.g1.d1, .g1.g1.g1.b1.b1, .b1.b1.d1.d1, .b1.b2) | the same bet as 134-01...b1.b1.d1 | |
| others moved by the new graph | in: 034-01.d1, 011-01.b2 (another version), 026-04.b2 (another version), 016-03.g1; out: 031-01.g1.g1.g1.g3, 011-01.b2, 026-04.b2 | |
**The honest judge with E's 10** (the pool 207 = 197 + 10; `with_10_calmar_only.json`): today's rules **+38.1 %**
(1.54; two of the 10, 103-01.g1.b2 and 122-02, pass all five checks of step 6 at some dates and today's honest
admission takes them then), the new rule **+59.9 %** (2.01; 20 of 24 windows above today's, luck 0.08 %); 2026: +2.0
against -6.7 %. With the 10, the new rule moves +0.3 point; today's rules -3.3.

## The designer's question 3 (06:32 UTC): the scale x7.8 against x2.9: more return per dollar, or more dollars?
For each rule, walk-forward as stage 4 (the 197 books; the same daily series as stage 4, to 1e-16), each day's **money
in the market as a share of capital**: rule 6 gives each coin of the day an equal share of capital, in which each held
strategy puts its weight x |its position at the previous close| (long and short both counted); the day's gross is the
mean over the day's coins (`night_20261218/portfolio_rule/exposure.py`, `.json`; WITHOUT the 10).
| | today's rules | the new rule |
|---|---|---|
| scale at a 20 % worst fall | x 2.93 | x 7.83 |
| **money in the market at that scale, share of capital: mean / 95th percentile / largest day** | **41 % / 85 % / 176 %** | **43 % / 90 % / 194 %** |
| the largest single coin's share of capital: mean / largest day | 6.8 % / 40 % | 7.2 % / 52 % |
| yearly at a 20 % fall; per unit of mean money in the market | +41.4 %; 1.00 | +59.6 %; **1.39** |
| **at the same money (the new rule scaled to today's mean, 41 %)**: yearly, worst fall | +41.4 %, 20.0 % | **+57.1 %, 19.3 %**; 17 of 24 windows above (luck 3.2 %) |
| at most 100 % of capital on any day: scale, mean money, yearly, worst fall | x 1.67, 24 %, +22.6 %, 11.7 % | x 4.03, 22 %, **+28.1 %, 10.6 %**; 15 of 24 windows (luck 15 %) |
**Reading, in plain words: the new rule earns more per dollar put in the market; it does not put more dollars in.** The
scale x7.8 looks large only because equal-risk weights add up to 1 across about 26 strategies (each a small share),
while rule 5's add up to about 2: in money actually in the market the two rules are the same (43 % against 41 % of
capital on average). At the same money the new rule keeps most of its lead (+57.1 % against +41.4 %). **Borrowed
money:** at the 20 %-fall scale both rules are under 100 % of capital on 95 % of days and above it on their busiest
days (up to 1.8 and 1.9 times capital): the same size of borrowing for both (its cost is not counted: funding is out of
scope tonight). Capped at 100 % of capital on every day, both earn about half as much and the new rule stays ahead
(+28.1 % against +22.6 %, with a shallower fall).

## Stage 6 (06:45 UTC): what each rule does with the 17 records
**Warning before the table:** the direction run's need was v8's side-loss in its five deepest falls (2016-2021,
`orchestration/loop/v8coins_direction_run/need.json`), and its 7 were kept as "real AND reduces the cause in both
windows": in 2016-2021 **and outside it**, so their choice read every year judged here, 2026 included. Step 6 is read
honestly at each date, but **the choice of these 7 among the run's 36 ideas is not out of sample**: their part of the
figures below is not evidence on years not used to choose. E's 10 carry no such choice (they are every Calmar-only book
of the register that lacked a record).
**By each rule's own admission, no special case** (built today, all windows: the third version; and walk-forward, the
judge; the same 25 coins and windows; `with_10_calmar_only.json`, `with_17.json`):
| | today's rules | the new rule |
|---|---|---|
| built today: of E's 10 | none (not paying on their own run) | 2 in (103-01.g2.d1.e1.e1.d1 3.2 %; 122-02's Calmar-only version 6.1 %, in place of 122-02.d1); 3 refused (step 5 inconclusive); 5 the same bet as a held strategy |
| built today: of the direction run's 7 | none | 1 in (134-01.g1.g1.g1.b1.b1.d1, 4.9 %); 135-02.b1 refused (step 5 inconclusive); 5 the same bet as it |
| walk-forward: held at some step | 103-01.g1.b2, 122-02 (when they pass all of step 6 at that date); 134-01.g1.b1.g1 at 17 steps | E's 4; the direction run's 6, one or two at a time (134-01.g1.b1.g1.d1 at 15 steps) |
| **honest, 2018-2026 at a 20 % fall (Sharpe)**: without the 17 (197 books) | +41.4 % (1.56) | +59.6 % (2.02) |
| with E's 10 (207) | +38.1 % (1.54) | +59.9 % (2.01); 20 of 24 windows above |
| **with the 17 (214)** | +39.0 % (1.54) | **+70.5 % (2.06)**; 21 of 24 windows above (luck 0.01 %) |
| with the 17: 2018-21 / 2022-25 / 2026 (each at its own scale) | +102.7 / +24.7 / +1.5 % | +143.2 / +47.3 / **+13.4 %** |
**Reading.** Today's rules cannot take the direction run's strategies when built on all years (they do not pay alone),
though the honest walk-forward lets one in at dates where it still passed all of step 6; the new rule takes one of
each bet. With E's 10 the new rule barely moves (+0.3 point); with the direction run's 7 it gains 10.6 points and its
2026 turns from -6.3 % to +13.4 % (today's rules +1.5 %). **The business point:** the strategies that reduce v8's
cause but do not pay alone are refused by today's rule and taken by the new one, and the portfolio is better for it;
**but this gain is not proven on unseen years**, because those 7 were chosen for reducing v8's loss on all years. The
honest reading stays stage 4's (+59.6 % against +41.4 %); the next clean check of the direction run's strategies is a
final draw or the months after 2026-08.
