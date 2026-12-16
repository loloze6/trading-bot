# Step card: the judge (folder `check/`)

Status: **defined with the operator 2026-12-16 (the review of the night, point 12, and its answers), built and
unit-tested the same day; this card for the operator's approval.** The last step of the loss-remediation workflow
(`../README.md`, "Scope"): why → need → direction → (the research run) → **the judge**. Not to be confused with
`../judge/` (built 2026-12-10): that tool judges any change to the live portfolio (add, modify, remove) on its return at
the accepted fall; it stays a tool for the operator. The old content of this folder (the night's provisional check: the
judge's add plus the need's gap) is replaced.

## 1. Business objective, one question
**Does this idea reduce the cause the reasoning found?** (the operator: "Main outcome is the answer --> this idea is
reducing the cause the reasoning found".)
Why only that: making the portfolio stronger is portfolio creation's question. An idea that reduces the cause should
make the portfolio stronger if portfolio creation takes it correctly; how it is taken (its weight, its admission) is not
the judge's (topic 74 holds the admission question).

## 2. Input
| Input | What | Where |
|---|---|---|
| The idea | a backtested idea whose effect step 5 confirmed (a register book: confirmed or paying; paying alone is not required: a strategy that reduces a loss in the falls may not pay alone) | its common record's daily file (`04_backtest/<run>/common/backtests/<id>/chart_bars.csv.gz`) |
| The need | its metric's falls (the five deepest of 2016-2021, with their dates) and the coins the why named | `need/<campaign>_run/need.json` |
| The why's cuts | the cut of each coin characteristic (the median the why grouped by) | `why/<campaign>_run/chain.json`, "on which coins", `thresholds` |
| The market and the portfolio's falls outside | the coins' daily closes; the portfolio's common records from 2022 on | `trading-bot/local_data/`, `common/portfolio_book.py` |
Never read: the final coins. First try (the operator): ideas step 5 confirmed; watch whether step 5 filters out too much.

## 3. Output
`check/<campaign>_run/check.json` and `check.md`: one row per idea: its points in the window (total, days held in the
falls, on each coin group named), its points outside, "reduces the cause" (yes/no), "confirmed outside" (yes/no, or
none when it held nothing there).

## 4. What a judgement is
**The idea's own side points on the days of the portfolio's worst falls, per unit of weight: its mean position over its
coins each day (held from the previous close) x the market's move, summed.** Above 0: the idea gains when the portfolio
loses; it reduces the cause.
- **Why this is the marginal effect (the review, point 7):** the need's metric adds up: the portfolio's loss in its
  worst falls plus w x the idea's own result there, the held strategies unchanged. The sign is the same for every small
  weight w; no weight is chosen, so no weight can flip the answer. The size is per unit of weight.
- **Two windows (the review, point 9):** in the window the layer reasoned on (2016-2021, the need's falls): the
  answer; outside it (2022 on, the portfolio's own five deepest falls there): the check that the answer is not fitted
  to the window.
- **On the coins the why named:** the same measure on the coin-days of each group, grouped with the why's own cuts at
  the previous close; it says whether the idea acts where the loss sits.

## 5. Rules
| # | Rule | Why |
|---|---|---|
| 1 | One question: does the idea reduce the cause (the need's metric)? | the operator, point 12: the portfolio's strength is portfolio creation's |
| 2 | The measure is the need's metric on the idea's own record, per unit of weight; its sign is the answer | the marginal effect: independent of any weight (point 7) |
| 3 | Reduces the cause: above 0 in the window. Being out in the falls (0) does not reduce it | absent is not protecting |
| 4 | Confirmed outside: above 0 on the portfolio's five deepest falls from 2022 | robustness against fitting (point 9) |
| 5 | Read on every coin group the why named; reported, not a condition | where the loss sits; the answer stays the total |
| 6 | Input: ideas step 5 confirmed; never the final coins | the operator's first try; the data use |

## 6. Who uses it, and how (decision criteria)
| User | What it takes | Decision |
|---|---|---|
| **Portfolio candidates** (first user) | the ideas that reduce the cause | a candidate when it reduces the cause in the window and is confirmed outside; how it enters is portfolio creation's (topic 74) |
| **The research run** (second user; built 2026-12-16: `helper/in_run.py`) | the answer for every backtested idea of a run that serves a need (`run_brief --need C`), right after its backtest, whatever steps 5 and 6 say | line 7.d's repair keeps the reduction; select_next puts the follow-ups of an idea that reduces the cause right after the brief's own ideas; the other lines do not read it. A run without a need: nothing judged (no need's metric to judge against) |
| The reasoning layer | not now | back with the ranking step |

## 7. Logic (`helper/check.py`)
`coins_read`, `market`, `positions`, `side_points`, `window_falls`, `outside_falls`, `groups`, `judge`, `markdown`,
`run`. Tests: `helper/test_check.py` (a short in the falls reduces the cause, a long adds to it; being out does not
reduce it; the sign does not depend on the weight).

## 8. First run (2026-12-16, v8, `v8coins_run/`)
The long run's eight finds and v14's two additions: **none reduces the cause**; every find loses in the window (-9.6 to
-40.8 per unit of weight; on coins moving on their own -5.6 to -31.2) and outside (-2.4 to -20.0). 047-01 is almost
absent in the window's falls (-0.1, held 10 days) and gains outside (+21.9): not a candidate (rule 3).

## 9. Limits
- Per unit of weight: the idea's mean position over its own coins, not the portfolio's scale; the sign is the answer,
  the size compares ideas with each other.
- The parts of the idea's decision (signal, holding period) are not read: its common record has the position only.
- The falls outside are the portfolio's as it is today (v8 on its common records).
