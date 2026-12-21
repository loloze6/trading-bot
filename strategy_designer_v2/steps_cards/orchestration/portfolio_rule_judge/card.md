# portfolio_rule_judge: is a rule of portfolio creation better on years not used to choose it?

**Status: built and proven 2026-12-18 (night of 2026-12-18, session A, `../../runs/NIGHT_20261218_PORTFOLIO_RULE_RUN.md`),
its proof below; called by `../combine/helper/update.py --honest`, and by `update.py` after every new version (step 10,
so through `run_idea` and `night_merge`), with `--made-before` the version's `made_utc` (two figures per version); for the operator's review.** Function card (`../../HOW_WE_DESIGN_A_CARD.md`); no model call, so the AI
section says why it has none. It makes standard the method of the night of 2026-12-17 (session 1,
`../../runs/NIGHT_20261217_PORTFOLIO_CREATION_RUN.md`, iterations 28 to 43) and adds nothing of its own to it but the
named rules and one file per judgement.

## Business objective, one question
**If this rule had built the portfolio from what was known at each date, and the portfolio had then run until the next
date, how much would it have earned at the accepted worst fall, and more or less than another rule, whatever its own
tie-breaks?**
Why: every portfolio figure stored until 2026-12-17 was read on the years the strategies' admission had seen (step 6
reads the research records of 2018-2025): today's rules showed +61.0 % a year at a 20 % fall with the admission read
on all years, +41.4 % with it read only on the past (session 1, iteration 28). A rule compared on the inflated figure
can win by its lookahead. One judge, one frame, the same for every rule.

## Input
- **One or more rules by name** (`RULES` in `helper/judge_rule.py`: 11 names; combine's brief_order is the judge's
  `today`, with `today_sign` and `today_in_sample`; `update.judge_rule_of` maps a version's rules to a name), each three parts, the words of
  `../../common/distinct_bets.md` and the rules of `../combine/card.md`:
  | Part | Values | Meaning |
  |---|---|---|
  | `admit` | `paying`, `paying_or_calmar_only`; `register_paying`, `register_paying_or_calmar_only` | step 6's five checks passed at the date / all but the Calmar; the `register_*` forms read the register's kind (the whole research record: the in-sample reference, with the lookahead) |
  | `box` | `t`, `sign` | rule 2's box exclusion: not shown to lose (t above -2, since 2026-12-06) / the return above 0 in each box (v8 to v17) |
  | `choose` (`tie`) | `brief`; `largest` with `least_together` or `related_strength` | rule 4: brief order / the largest set of distinct bets, its tie-break the card's (least moving together) or session 1's |
  | `weights` | `rule5`, `erc` | 1 ÷ the strategies in its most crowded box / equal risk contribution |
  Every rule also asks step 5 confirmed on the book's common record (the portfolio coins).
- **The universe:** every register book with a common record (the 25 portfolio coins, `04_backtest/<run>/common/`)
  and a research record with a chart file (so step 6 can be recomputed); `--made-before UTC` keeps the books made
  before a date (a version's era). The same universe for every rule judged together: **only the rule changes.**
- `--draws N`: N random tie-breaks per rule (for brief order, N random orders; for the largest set, N random second
  weights), drawn with the same seeds for every rule, so draw i of one rule is paired with draw i of the other.
- `--against NAME`: the rule the others are compared with, window by window.
- `--workers N` (default 3): parallel steps; `--without-run RUN` (repeatable): the books of that run left out.

## Output
One file (`--out FILE.json`), the daily out-of-sample series beside it (`FILE.daily.csv.gz`) and the strategies held at each step (`FILE.held.json.gz`), and one line per rule
on the screen. Per rule: its parts; the strategies held and admitted (mean over the steps) and the held strategies by
step; whether every set was solved to optimality; **the figures** (below); with `--draws`, the spread of the drawn
tie-breaks (10 / 50 / 90 %) and the own tie-break's percentile; with `--against`, the windows won (2018-2026 and by
sub-period, with the luck of a coin toss), the draws above the other's paired draws, and whether the own figure is
above the other's 90th percentile. The file also records `made_before` and `without_runs`.

## What an honest judgement is (the definition, before any field)
**Walk-forward:** for every step k from 8 to 31 (windows 1..k known), the rule builds a portfolio from what was known
at the last day of common window k, and that portfolio runs window k+1. What the rule reads at step k:
- step 6's five checks (`06_profitability/helper/rule.yaml`, its own measures) recomputed on each book's **research
  record cut at the last day of window k**, on the days of the idea's regime (the admission's lookahead removed);
- rule 1's boxes, rule 2's box evidence, rule 4's "same bet" and the weights' covariances on the **common records'
  windows 1..k**.
The out-of-sample days of windows 9 to 32 (2018-04 to 2026-08), joined, are one series: what the rule would have
earned had it rebuilt the portfolio at each window's end.
**The figures:** the yearly return at a 20 % worst fall at **one scale** (the one that gives a 20 % worst fall over
2018-2026: the same money for the whole span, as live keeps it); the same scale's yearly return, worst fall and Sharpe
in each sub-period (2018-21, 2022-25, 2026); each sub-period also at its own scale (session 1's tables). **Windows
won:** each rule at its own one scale, window by window. **The rule's own tie-breaks:** a rule whose choice has
ties (an order, a set among several of the largest size) is judged on its own tie-break and on N drawn ones, so that a
lucky tie-break is not read as the rule.

**What stays uncorrected (said on every judgement):** step 5's verdict on the common record (read on all 32 windows:
its measure needs window files not on this machine); step 5's verdict on the research record (it defines which books
exist in the register); the ideas themselves (step 7 explored 2018-2021); the rules' own design (chosen after reading
these years). Books without a research chart (62 of 259 on 2026-12-18; 62 of 291 books with a common record on 2026-12-21) are out
of the universe.

## Storage and naming
`orchestration/portfolio_rule_judge/helper/judge_rule.py` (the judge), `test_judge_rule.py` (its tests). A judgement is
written where its caller says (`--out`): a version's honest figure in the version's folder
(`../combine/portfolios/<v>/honest.json`), a comparison in its run's folder. The per-book cache (pickles of each
record's coin-days) is outside the repository (`PORTFOLIO_RULE_JUDGE_CACHE`, default `/tmp/portfolio_rule_judge_cache`).

## How to call it
```
VENV_PYTHON orchestration/portfolio_rule_judge/helper/judge_rule.py --rule today --rule distinct_bets --against today --draws 20 --out RESULT.json
```
About 4 minutes for the cache the first time, then about 1 to 3 minutes per rule (24 steps, 3 workers), more with draws.

## The AI
None: the judge computes. A model would add nothing a rule cannot state.

## Quality criteria, and its proof (2026-12-18)
- **It gives session 1's numbers on fixed inputs** (the 197 books, the records of 2026-12-17; the record, stage 2;
  `runs/night_20261218/portfolio_rule/proof_judge.json`): today's rules +41.4 % (Sharpe 1.563), with the register's
  kinds +61.0 % (1.851), session 1's C2 +48.4 % (1.848), C2 + ERC +68.3 % (2.088), every sub-period equal to session
  1's iteration 37. **Held.**
- **Exact where it says so:** every set solved to optimality, or said otherwise (`all_solved_to_optimality`); under a
  heavy load a 5-minute limit stopped 2 of 24 sets once (+59.2 % against +59.6 % exact): the limit is now 15 minutes.
- **A stopped run continues:** each walk-forward step's result is kept (`$PORTFOLIO_RULE_JUDGE_CACHE/steps/`, keyed by
  the step, the universe, the rules and the draws), so the same command after a restart starts where it stopped.
- Its own mechanisms tested: the largest set beats brief order on a path graph; the tie-break; random tie-breaks keep
  the size; equal risk contribution gives equal shares (`test_judge_rule.py`).

## Done when
The proof holds (done: the record, stage 2); every version's measures carry its honest figure beside the in-sample one
(2026-12-21: v8 to v27 and the three named versions do; v3 to v7 carry "not judged" (rules not recorded); v1, v2, v2b
carry no `figures`).

## What this function does not do
It builds no version and changes no rule (`../combine/`); it does not judge a change to the live book
(`../../reasoning/judge/`); it reads no final coin.
