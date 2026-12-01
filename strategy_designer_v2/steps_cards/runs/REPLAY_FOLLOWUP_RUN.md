# REPLAY_FOLLOWUP (2026-12-01): do the replay's paying books, judged real and run on the common data, raise the portfolio on calendar days? (written before each part's numbers)

**The operator (2026-12-01, through the designer):** the go for the follow-up of the regime replay
(`REGIME_REPLAY_RUN.md`, its step back: "what decides is the portfolio"). Model calls: step 5 only, on the ideas of
part 2 (about 20 USD; stop at 30). No loop, no night run, no new portfolio version, no final coin.

## Purpose
One question: **do the books the replay found paying on the days of their regime, once judged real (step 5 under the
regime's contract) and run on the common data (25 coins), raise the portfolio's result on calendar days?**

Why: the replay found 78 of 466 past ideas paying when step 6 reads the days of their regime (45 paid before, 25 on the
calendar), the gain where the regime is narrow (choppy calm 0 → 21 of 39). Two readings were open: specialists the old
scoring hid, or a scoring generous to a narrow regime. Step 6 cannot separate them; the portfolio, judged on calendar
days, can.

## Method
Scripts in `runs/replay_followup/`; the workflow's own steps and functions, called unchanged.
- **The store.** The replayed ideas sit in the standard store as runs of their own, **one per source run**
  (`replay_<source run>`: `03_test_plan/.../plans/`, `04_backtest/.../backtests/`, `05_verification/.../verdicts/`,
  `06_profitability/.../checks/`; `make_store.py`). Why one per source run: a family (combine's rule 3) is a brief
  number within a run, and 8 brief numbers of the 78 repeat across source runs (035, 038, 047, 058, 059, 067, 074,
  077): one run for all would join unrelated briefs into one family. The plans and configs are the packs' bytes; the
  records are the packs', with one difference: `run.md`'s plan link points to the plan's new place.
- **Part 1, the contract on the kept records** (no engine time): `04_backtest/helper/write_regime.py` on each record,
  then step 6 (`check_profitability.py`) reading the columns, compared value by value with the replay's stored result
  (`compare_step6.py`).
- **Part 2, step 5 fresh** (one model call per idea, `make_verdict.py`, its default model) on the paying ideas' records
  in the store; `runs/regime_contract/check_program.py` on every program written; duplicates named by identical step
  6 numbers.
- **Part 3, the common data:** `orchestration/common_record/helper/common_record.py PLAN --run replay_<source run>`
  for each idea confirmed and paying (step 4 on the 25 portfolio coins and 32 windows, its regime columns, step 5 with
  `--measure` (the criterion of part 2), step 6); engine time timed on the first.
- **Part 4, the portfolio compared, nothing published:** (a) the two readers named by the contract
  (`analyse_portfolio.coin_regime`, `boxes.regimes`) pointed at the record's columns, proven on a fixed input;
  (b) the baseline: today's 133 candidates through `update.select` with the boxes of the regime in force; (c) the same
  plus part 3's books (their register-like rows built in memory: kind `paying`, side from their record, made at the
  replay); both measured by `update.measure` and by the portfolio's analysis, in memory (as
  `runs/b23_build/portfolio_new_boxes.py`).
Why this cannot leak: the columns use closes up to each bar's close; step 5 and 6 read finished records; the common
record is step 4 unchanged (warm-up, holdout guard); the portfolio reads finished records after the fact.

## Expected outcomes
**Part 1** (written after the first comparison of the 78 had been printed: 42 identical, 36 differing, 6 changing
status; see "During the run"):
| # | Outcome | Shown by | What it would mean |
|---|---|---|---|
| C1 | The columns give the replay's step 6 | 78 of 78 identical | the contract changes nothing for these records |
| C2 | They differ, for a reason outside the contract | differences explained by one cause, the same result from the columns and from step 4's in-memory calculation | the replay's stored numbers are to be replaced, and the paying set read again |

**Part 2** (before any verdict):
| # | Outcome | Shown by | What it would mean |
|---|---|---|---|
| R1 | Most are real | confirmed for more than half | the replay found specialists; part 3 has many books |
| R2 | Few are real | confirmed for under a quarter; most inconclusive or no effect | paying on the regime's days is mostly not an effect the plan's criterion can show |
| R3 | The criterion does not fit the contract | mismatches, or programs computing a regime | step 5's prompt or the plans are at fault: stop and say so |

**Part 3** (before any common record):
| # | Outcome | Shown by | What it would mean |
|---|---|---|---|
| D1 | They hold on the common data | most of part 2's books confirmed and paying on 25 coins | they become candidates as any other |
| D2 | They do not hold | most fail step 6 on 25 coins | the paying came from the run's own coins |

**Part 4** (before any portfolio number):
| # | Outcome | Shown by | What it would mean |
|---|---|---|---|
| P1 | The new books enter and the portfolio improves | at least one new book kept by rules 1 to 5; Sharpe and yearly return up, or the weak windows (w18, w28, w30, w32) better | the days-of-the-regime scoring finds what the portfolio lacks |
| P2 | They enter and it does not improve | new books kept; Sharpe and weak windows not better | the scoring is generous: books pass step 6 that add nothing on calendar days |
| P3 | They do not enter | none kept; the rule that leaves each out named | the portfolio's rules already see them as duplicates or losers in their boxes |

## During the run
- **The replay's step 6 ran under pandas 3.0.5, not the pinned 2.3.3.** `retest.py` calls each step with
  `sys.executable`: the replay's sessions ran it with the container's system Python (pandas 3.0.5), not the venv of
  `trading-bot/requirements.txt` (pandas 2.3.3). Under pandas 3.0.5, `pd.concat(..., axis=1, sort=True)` of the
  coins' daily returns in step 6 (`load`, `eq`) loses days: two indexes carrying a daily frequency (`<Day>`) are joined
  as if they were ranges (035-01, window 21: BTC 10 days and ETH 63 days join into 23 rows under pandas 3, 63 under
  2.3.3). The same record, the same code: 1.354 / 1.639 (Sharpe / Calmar) under pandas 3 (the replay's stored result,
  and the contract run's "seen, not asked"), 1.294 / 1.468 under the pinned venv (A18's numbers). On the 78: 42
  identical, 36 differing, 6 no longer paying (all on Calmar). So part 1 was widened, with no engine time and no model
  call: the columns written and step 6 rerun under the pinned venv on all 466 kept records (`step6_all.py`, results in
  `replay_followup/step6_pinned/`), and the paying set read again from them.

## Reading
(to be written)
