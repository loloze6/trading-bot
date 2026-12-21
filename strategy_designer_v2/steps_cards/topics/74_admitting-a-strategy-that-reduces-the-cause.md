# Topic 74: admitting a strategy that reduces the portfolio's cause of loss, and a step back on portfolio creation

Status: **closed 2026-12-20: the rule "distinct bets" in force (`../common/distinct_bets.md`)**. Before: **reopened 2026-12-16 (the operator: "Yes. With a real step back on what we have today in portfolio creation,
and seeing if mechanical or agentic step could be necessary. Under which rule. Today finding timeline impacts portfolio
creation that makes no sense")**; for the operator's decision  
Where: the portfolio's rules (`orchestration/combine/card.md`, rules 1 to 6)  
Opened: 2026-12-16, by the designer, from the operator's review of the night (`runs/REASONING_E2E_NIGHT_RUN.md`): the
judge answers only "does this idea reduce the cause?"; making the portfolio stronger is portfolio creation's question,
"IF portfolio creation is taking correctly the strategy" (the operator).

## Question
**Which strategies, with which weights, make the portfolio's return at the accepted fall highest on years not used to
choose them, and can a strategy that reduces the portfolio's cause of loss enter it?**

## 1. Portfolio creation today (`combine`, measured 2026-12-16)
Its question (its card): "which portfolio uses, in each kind of market, the strategies that trade there, **without any
choice tuned on results**". Its rules:
| # | Rule | Its business reason | What it measures |
|---|---|---|---|
| 1 | Place: a strategy goes in every box where it holds a position on 10 % of its days | used where it trades | a strategy's own presence |
| 2 | Admit: step 5 real **and step 6 profitable enough alone** (a register book of kind `paying`); step 5 real on its common record; not shown to lose in any of its boxes (t <= -2) | a proven strategy that earns where it is placed | the strategy alone |
| 4 | Unrelated: strategies taken **in brief order (the time each was made)**; one enters if its correlation with every strategy already in, on the days of a shared box, is under 0.6 | two related strategies are one bet twice | the order of discovery, then a correlation |
| 5 | Weights: 1 / the number of strategies in its most crowded box | a box never holds more than one full strategy | crowding |
| 6 | Judge: the version on the folds, then the unseen coins, then the holdout | a choice judged on data it was not chosen on | the portfolio |
Decided before, and kept in mind here: **choosing strategies by their result was measured and was worse out of sample**
(2026-12-04: leave-one-out, greedy removal, the Sharpe condition; chosen on windows 1-18, judged on 19-32).

## 2. What it does to the 18 strategies that reduce the cause (2026-12-16)
The judge's 18 (`reasoning/check/v8coins_run/register.md`: they reduce the loss in v8's worst falls in 2016-2021 and
after), against the latest version, v24: **none can enter.**
| Why it is out | How many | Which | What adding it does to v8 (marginal 0.05, all years / 2016-2021) |
|---|---|---|---|
| not profitable enough alone (rule 2: not even a candidate) | 10 | 022-04.b1, 031-01.g1, 031-02.g1.b2, 031-01.g1.g1.g2, 011-01.b2 variants (4), 017-01.g2, 026-03.d3 | 022-04.b1 +2.2 / +3.2; 031-01.g1 +2.2 / +2.2; 011-01.b2.b2 +2.2 / +4.4 |
| **related to a strategy found earlier** (rule 4, brief order) | 3 | 076-02.b1 (to 077-01.b1), 031-01.g1.d1 and .d3 (to 030-03) | 031-01.g1.d3 +2.6 / +1.7; .d1 +2.4 / +0.9 |
| not confirmed real on the portfolio's coins (rule 2) | 5 | 102-03, 031-01.g1.d2, 005-02.g1, 070-01, 077-03.d1 | 031-01.g1.d2 +2.7 / +0.5; 005-02.g1 -0.3 / -13.7 |
(`runs/reasoning_e2e/premise_test.jsonl`.) The night's long run: its three finds related to the held 001-01 were refused
by rule 4 for the same reason: 001-01 was found first.

## 3. The step back, rule by rule
| Rule | What is wrong, against the question | Evidence |
|---|---|---|
| 2, "profitable enough alone" | it asks a strategy to be a portfolio on its own; a strategy that protects the portfolio in its falls and costs a little the rest of the time (a hedge) is refused by design | 10 of the 18; the short run's 26 ideas all failed the same 5 standalone checks; 2026-12-02: the strict step 6 dropped the shorts that helped in falling windows |
| 4, brief order | **which of two related strategies enters depends on which was found first**: a fact of the research's history, not of the strategies. The operator: "finding timeline impacts portfolio creation that makes no sense" | 3 of the 18; the night's 3 finds against 001-01 |
| 2, "not shown to lose in a box" | judged alone in each box, not on what it does to the portfolio | (not measured on the 18) |
| 2, "real on the portfolio's coins" | sound: the guard against luck on the coins it will trade | 5 of the 18 (005-02.g1 among them, which hurts v8 in 2016-2021) |
| 5, weights by crowding | the weight changes the answer: the same strategy helps at a small weight and hurts at rule 5's | 7 of 44 comparisons flip sign (017-01.g2: -6.9 with rule 5, +0.7 marginal, 2016-2021) |
| the card's "no choice tuned on results" | right as a principle (2026-12-04), but today it is kept by using **properties unrelated to the objective** (alone, first found) instead of a result read on data the choice did not see | |

## 4. Mechanical or agentic?
**Mechanical.** Portfolio creation decides numbers (in or out, a weight) from measures; each decision must be the same
for the same inputs, auditable, and judged out of sample. An agent choosing strategies is a choice by result with no
written rule: the overfitting 2026-12-04 measured, and not reproducible.
**An agentic step only where a decision needs what no measure holds**, and nothing here does: "are two strategies the
same bet" is a correlation; "does it make the portfolio stronger" is the judge's frame. If a case appears that the rules
cannot decide (two measures pointing opposite ways), the standard answer is to show it to the operator, not to let an
agent decide.

## 5. Proposal (revised 2026-12-16 after the operator's challenge; nothing built)
**The challenge** (the operator): "we are finding weakness given a portfolio version (so history). And here we are
rechallenging portfolio so modifying potential weakness - we are turning in circle no ? Marginal effect is portfolio
based - no ?" **Agreed.** A strategy's marginal effect depends on what the portfolio already holds, so admitting one
strategy at a time by it makes the answer depend on the order of admission: the same timeline fault as rule 4's brief
order. Two loops, kept apart:
| Loop | Relative to the current version? | |
|---|---|---|
| The reasoning layer and its judge ("which weakness next?") | yes, by design | rerun on each version; mechanical and cheap |
| Portfolio creation ("which strategies, which weights") | must not be | the same answer whatever the order the strategies were found in |
The first proposal's P2 (admit by marginal effect) and P3 (the larger marginal effect wins) are withdrawn. The
order-free proposal:
| # | Rule | Replaces |
|---|---|---|
| P1 | The pool: step 5 confirmed on its common record, not shown to lose in a box (paying alone or not) | rule 2's "profitable enough alone" |
| P3' | Related strategies (rule 4's test: correlation >= 0.6 on >= 365 days of a shared box) form one group, whatever their order; rule 5 counts the group as one strategy and splits its weight equally among its members | rule 4's brief order (topic 73's option C) |
| P4 | Weights: rule 5 (on groups); a separate question | |
No rule reads the portfolio's result: nothing to fit.

## 6. The test (`runs/ORDER_FREE_ADMISSION_RUN.md`)
Four portfolios on the common records: A today's rules (rebuilt = v24), B the wider pool only, C the groups only,
D the proposal; whole period and the 2026-12-04 halves (windows 1-18, 19-32), at equal risk (each at its own 20 %-fall
scale). The expected outcomes are written in the run file before the measure.

## 7. Result (2026-12-16, `runs/ORDER_FREE_ADMISSION_RUN.md`)
Every alternative is below today's rules at a 20 % fall on both halves (A +54.8 % whole, +26.8 % on 2022+; D the
proposal +41.3 %, +20.5 %, better in 6 of 14 windows of 2022+; the simplest order-free rule, rule 4 dropped, +46.2 %
and +22.3 %). "Pays alone" and "one strategy per related set" both carry value. The proposal's groups chain (104 of 116
strategies in one group). Untested: whether **which** strategy of a related set is kept matters (brief order against
random orders of the same pool).

## Decisions
| Date | Decision | By | Why | Rejected, and why |
|---|---|---|---|---|

## Status and next
The order-free proposal measured worse than today's rules (section 7); the designer recommends keeping rules 2 and 4. For the operator's decision; the random-order test is the one open measure.

## Links
`orchestration/combine/card.md`; `reasoning/check/card.md`; topic 72; topic 73 (a variant replaces its parent: the same
rule P3 answers it); `runs/reasoning_e2e/premise_test.jsonl`; `runs/REASONING_E2E_NIGHT_RUN.md`.
