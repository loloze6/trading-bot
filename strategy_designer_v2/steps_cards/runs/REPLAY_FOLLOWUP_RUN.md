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

## Found during the run
**Step 6 gave different numbers under two pandas versions, and the replay's reading of 2026-12-01 morning used the
wrong one.** Step 6 makes a book's day by joining its coins' daily returns side by side. Under pandas 3.0.5 (the
containers' system Python) that join loses days when each coin's series holds only some days (the days of a regime):
on 035-01, window 21, BTC's 10 days and ETH's 63 days joined into 23 days, not 63. The project pins pandas 2.3.3
(`trading-bot/requirements.txt`), where the join is right. The replay's helper (`retest.py`) started each step with
the Python that ran it, the system's, so its stored step 6 is the pandas 3.0.5 one.
- **Fixed** (its own commit): step 6 now stacks the coins' returns and takes each day's mean (no side-by-side join).
  Proof: 6 records (035-01 among them), `result.json` identical in every value before and after the fix under the
  pinned venv, and after the fix under pandas 3.0.5 (`replay_followup/proof_step6_pandas.txt`); step 6's tests: 11
  passed under each.
- **Only results read on the days of a regime can be wrong.** Without the regime's days (every day of each window), the
  old join lost 0 days on the same 6 records under pandas 3.0.5. Every step 6 result stored in git outside this run
  reads every day: 0 of 2,120 step 6 results and 0 of 276 common records name a regime (the days-of-the-regime
  scoring dates from 2026-11-30). So the stored results of the candidates and of v6 are not touched by this fault;
  their step 6 cannot be recomputed here anyway (their windows' bars are not in git), and the replay's 466 original
  results neither (their records were not kept). Exposed: the replay (2026-12-01) and the contract run's step 6 proof (its 1.354 / 1.639 on 035-01 are pandas
  3.0.5's; A18's 1.29 / 1.47 are the pinned ones: the contract run's "seen, not asked" is this fault).
- **The same kind of join elsewhere**, run on fixed inputs under both versions (`replay_followup/exposure.py`,
  `exposure/`): combine's rules 1 to 5 on v6's 133 candidates (11 weights, the left-out list), `update.measure` on v6,
  the register's book returns on 12 candidates' common records (`book_returns`, the same join as step 6, every day),
  `ideas_similarities_check.compare` on 10 pairs, v6's whole analysis (5 files): **identical under both, every value,
  every file.** Not measured: `forward_record` (no forward record on this machine), step 5's programs (each written by
  the model; the runner itself joins nothing).
- **Which interpreter runs what, in the standard path:**

| Called by | The engine (step 4), step 5's program | The steps' own code (steps 3, 5, 6, chart files, 7, unseen test) |
|---|---|---|
| `run_idea` (and `loop`, `run_brief`, which start it with their own interpreter) | `--python` (the venv) | **the interpreter that started `run_idea`** (`sys.executable`: the system Python when started as CLAUDE.md writes it, `python3 ...`) |
| `common_record` | `--python` | the interpreter that started it |
| `update.py` (its analysis) | (no engine) | the interpreter that started it; `night_merge` starts it with `--python` |
Nothing forces the pinned versions on the steps' own code. Not changed (a rule for the operator: start the helpers
with the venv, or have them start their steps with `--python`): noted in `topics/NEXT_STEPS.md`.

**The table of the replay's reading, corrected** (`replay_followup/read_pinned.md`; "before" and "11-29" read every
calendar day, so the fault does not touch them):
| Ideas naming | Ideas | Paid before (old rule, calendar) | New regime, calendar (11-29) | Replay as read on 12-01 (pandas 3.0.5) | **Now, corrected (pinned venv)** |
|---|---|---|---|---|---|
| **all** | 466 | 45 | 25 | 78 | **74** |
| agitated | 32 | 5 | 1 | 0 | 0 |
| calm | 24 | 4 | 3 | 7 | 7 |
| choppy | 58 | 0 | 1 | 2 | 2 |
| choppy agitated | 49 | 0 | 3 | 5 | 5 |
| choppy calm | 39 | 0 | 1 | 21 | **23** |
| falling | 57 | 9 | 9 | 9 | **4** |
| falling agitated | 100 | 15 | 1 | 10 | 10 |
| falling calm | 64 | 1 | 0 | 8 | **7** |
| rising | 18 | 7 | 4 | 9 | 9 |
| rising agitated | 9 | 0 | 0 | 1 | 1 |
| rising calm | 16 | 4 | 2 | 6 | 6 |
The replay's conclusion stands in kind (scoring on the regime's days brings back more than the old rule's 45) with 74
in place of 78; 69 distinct books, not 73.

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

- **The store holds the 74 ideas that pay under the pinned venv** (the 78 less 6, plus 2), not the 78.
- **Part 4 (a) was built before part 3** (it needs no part 3 result): the readers' change and its proof, while the
  engine ran.

## Reading
(parts 1 and 2: 2026-12-01, about 09:10 Paris; `replay_followup/read_pinned.md`, `read_step5.md`,
`proof_boxes.txt`, `proof_analysis_v6_after/`)

### Part 1: the contract on the kept records. Outcome: C2.
| | Count |
|---|---|
| Records given their columns by `write_regime.py` (the 466, the 78 among them) | 466 of 466, 0 failed; 0 bar without a price row |
| Step 6 from the columns (pinned venv) identical in every value to the replay's stored step 6 | **223 of 466** (42 of the 78) |
| Differing | 243; **8 change status**: 6 pay no more (all on Calmar), 2 pay now |
| One cause | the same record under the system Python (pandas 3.0.5) gives the stored values; under the pinned venv, the in-memory path (no columns) and the columns give the same values: the difference is pandas, not the contract (035-01, `During the run`) |
| **Paying, pinned venv** | **74** (69 distinct books by their five measures; 5 duplicates in 4 groups) |

| Ideas naming | Ideas | Pay, stored (pandas 3.0.5) | Pay, pinned venv |
|---|---|---|---|
| all | 466 | 78 | **74** |
| falling | 57 | 9 | 4 |
| falling calm | 64 | 8 | 7 |
| choppy calm | 39 | 21 | 23 |
| every other regime | 306 | 40 | 40 |

### Part 2: are they real (fresh step 5 under the contract). Outcome: between R1 and R2 (a third confirmed); not R3.
74 calls, 1 attempt each, **14.51 USD** (and 0.0006 USD for one call checking that the model's command worked).
| Ideas naming | Paying | Confirmed | Inconclusive | No effect |
|---|---|---|---|---|
| **all** | 74 | **25** | 35 | 14 |
| choppy calm | 23 | **1** | 10 | 12 |
| falling agitated | 10 | 2 | 8 | 0 |
| rising | 9 | 6 | 2 | 1 |
| calm | 7 | 1 | 6 | 0 |
| falling calm | 7 | 5 | 2 | 0 |
| rising calm | 6 | 5 | 1 | 0 |
| choppy agitated | 5 | 3 | 2 | 0 |
| falling | 4 | 2 | 1 | 1 |
| choppy | 2 | 0 | 2 | 0 |
| rising agitated | 1 | 0 | 1 | 0 |
- No mismatch, no "not observable". The regime part of the situation check, by code from the columns: 74 of 74
  passed, 100 % of the active bars in the plan's regime in every one.
- `check_program.py`: 17 of 74 flagged; **none computes a regime**: 16 for the word "profile" only (names such as
  `in_profile`, strings; the plans still say "profile"), 1 for a `rolling(60)` that rebuilds the forecast's own
  standardisation (035-01.b1, rangefail). 16 read the columns.
- Against the stored step 5 (the old rule, each night's own run): 16 confirmed both times, 9 newly confirmed, 12
  confirmed before and inconclusive now, 1 confirmed before and no effect now.
- The duplicates (4 groups) got the same status inside each group.
- **The largest group of the replay is mostly not real:** choppy calm, 0 → 23 paying, 1 confirmed and 12 "no effect".

### Part 3: the common data
(to be written)

### Part 4: the portfolio compared
**(a) The readers on the record's columns** (`boxes.day_regimes`, the one place; `analyse_portfolio.prev_regime`):
cards' tests of `combine`, `portfolio_analysis` and `common`: 72 passed. Proof on a fixed input (v6's 133 candidates
and v6's analysis):
| Output | Same | Different, and why |
|---|---|---|
| The box reader on the 133 candidates (every cell: presence, market share, times the market, return, days; boxes; days held) | 108 | **25, exactly the 25 hourly and four-hour books**: their regime is now read at their own bar size at each day's last bar (the contract's rule for other bar sizes), not from the daily price file |
| v6's analysis: `periods.csv`, `supply.csv` | 2 of 2 files byte for byte | |
| v6's analysis: `contributions.csv.gz` (2,490 rows before, 2,489 after) | every row of the 10 daily books | 212 rows differ (before and after joined), all of the one hourly book in v6 (retest_weekend 026-03, 1h); "no box" 30 % → 33 % of the coin-days, +73.2 → +73.6 points; weak windows (w18, w28, w30, w32) and direction (falling calm, long) unchanged |
v6's committed analysis is left as it was; the files made after the change are in `proof_analysis_v6_after/`.
