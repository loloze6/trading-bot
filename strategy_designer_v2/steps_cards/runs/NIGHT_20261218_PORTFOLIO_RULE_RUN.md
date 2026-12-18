# Night of 2026-12-18, session A: the portfolio rule

## State (updated at each stage; read first when resumed)
**2026-12-17 23:53 UTC.** Branch `night20261218-portfolio-rule` = `night20261217-portfolio-creation` + the working
branch `ccr-6624e33e-aakrpv` (merged at `5bd8a80d07a`). Venv `/home/user/venv` (the pinned versions); caches in the
scratchpad (`PORTFOLIO_RULE_JUDGE_CACHE=/tmp/claude-0/s/609300344799/scratchpad/judge_cache`; session 1's `PC_CACHE`,
`PC_RCACHE`). **Done:** stage 1 (`common/distinct_bets.md`); session 1's iteration 37 reproduced exactly here (same
daily series). **Written, not yet proven:** the judge (`orchestration/portfolio_rule_judge/`: card, helper, 4 tests
passing); the rules by version in `combine.py` / `update.py` (`RULE_SETS`, `PARTS`, `--rules NAME --name NAME`; the
combine tests pass, 38); the combine card's section "The rules, by version"; stage 4's expected outcomes. **Running:**
the judge's proof (6 rules, `runs/night_20261218/portfolio_rule/proof_judge.json`). **Next:** read the proof; the 10
Calmar-only books' common records (`calmar_only_without_common_record.json`, `common_record.py --register --keys-file`);
v24 rebuilt by `--rules today`; the version by `--rules distinct_bets`; the honest figure of every version.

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
| 2 | the honest judge, a standard tool; two figures per version | judge built and proven 23:57; the figures per version: running |
| 3 | the new rule as a version of the rules (`update.RULES`); v24 rebuilt exactly; the Calmar-only books' common records | rules by version built; v24 rebuilt exactly 00:05; 10 common records: running |
| 4 | today's rules against the new rule, same coins and windows, by the honest judge | to do |
| 5 | the final test of both versions on the new final draw (session E's) | waits for E |
| 6 | the night before's finds, if the designer passes them | waits |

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
(`common_record.py --register --keys-file`, engine time, no model call): running (log `common_records_log.txt`).
