# Order-free admission: today's portfolio rules against the topic 74 proposal (2026-12-16; written before the measure)

Asked by: the operator ("Let's do test and try"), on topic 74's revised proposal (P2 and P3 replaced: the marginal
effect depends on the portfolio held, so admitting one strategy at a time by it is order dependent, the circle the
operator named). MEASURE ONLY: finished common records (25 portfolio coins), no backtest, no model call, no rule
changed in `combine`, nothing written in `orchestration/combine/portfolios/`, the final coins never read.
Script and outputs: `order_free_admission/`, run with the pinned venv.

## Purpose
Portfolio creation today depends on two properties that are not about the portfolio: a strategy must **pay alone**
(rule 2, step 6 on its own run), and of two related strategies **the one found first** enters (rule 4, brief order).
The proposal removes both and adds no choice by result:
| | Today (A) | Proposal (D) |
|---|---|---|
| Pool | paying alone, step 5 confirmed on its common record, not shown to lose in a box | step 5 confirmed on its common record, not shown to lose in a box (paying alone or not) |
| Related strategies (correlation >= 0.6 on >= 365 days of a shared box) | brief order: the first found enters, the others are out | **they share one place**: the related strategies form one group (linked pairs, whatever order); rule 5 counts the group as one strategy, and its weight is split equally among its members |
| Weights | rule 5 | rule 5 (on groups) |
Two more portfolios separate the two changes: **B** = A with the wider pool (brief order kept), **C** = A with groups
(paying pool kept). Added after C showed its groups chain (below), the simplest order-free rule: rule 4 dropped, rule 5's
crowding alone shares the weight (**E** paying pool, **F** wider pool).

## The words
- **Pool:** v24's candidates (148 paying books with a common record) for A and C; the same plus every register book of
  kind `confirmed` (step 5 real, not paying alone) with a common record (111) for B and D. Rules 1 and 2's "step 5
  confirmed on its common record" and "not shown to lose in a box" apply to all.
- **Group:** two admitted strategies are linked when they share a box and rule 4 calls them related there; a group is
  a set connected by links (the same whatever the order of the list).
- **Return at a 20 % fall:** each portfolio's daily returns scaled so its worst fall over the span read is 20 %
  (`update.at_fall`), the yearly return of the scaled returns.
- **Halves:** windows 1-18 (2016-2021) and 19-32 (2022-2026), as 2026-12-04. Windows beaten: each window's return at
  each portfolio's own scale on that half, compared; luck = the chance of that many or more by a coin toss.
- None of the four chooses by a result read on the portfolio. Their rule inputs (step 5's answer, a box's t, the
  correlation) are read on the whole common record, in all four alike, as in the 2026-12-04 test. The halves read
  whether the difference is stable across time, not whether a choice was fitted.

## Proof before the reading
A rebuilt by this script gives v24's books and weights exactly (the script's choice with both changes off = `combine.choose`).

## Expected outcomes (before the numbers)
| # | Outcome | Meaning | Leads to |
|---|---|---|---|
| O1 | D above A at a 20 % fall on both halves, and beats it in clearly most windows of 2022-2026 (luck <= 5 %) | "alone" and "first found" cost the portfolio | propose the change to `combine` (the operator's go; shared rule) |
| O2 | D about A (within a few points, windows about half, luck > 20 %) | the two properties cost nothing measurable; the order-free rule is still right in principle (same answer whatever the history) | propose C's grouping for its principle; the pool widening only if B is not below A |
| O3 | D below A on both halves | paying alone protects the portfolio, or grouping dilutes it | keep today's rules; B and C say which change costs |
What I expect: **O2**. 92 more strategies spread rule 5's weights thinner; strategies that do not pay alone add
little return, and their help in falls is small at 1 / n (the premise test: +2 to +5 points for the best, alone).
I do not know the sign for B.

## Reading (v24's pool; 25 portfolio coins; first half windows 1-18, second half 19-32)
**Proof:** A rebuilt = v24's 18 strategies and weights exactly (`proof: A rebuilt = the version`: true). Its measures
here (Sharpe 1.939, +54.8 %) differ a little from v24's stored ones (2.006, +58.5 %): the stored ones are read on the
days holding also has (`update.measure`); here every day of the portfolio, the same for all six.

| Portfolio | Strategies (groups) | Sharpe whole / 1st / 2nd | Yearly at a 20 % fall whole / 1st / 2nd | Beats A: 1st half | Beats A: 2nd half (luck) |
|---|---|---|---|---|---|
| A today | 18 | 1.94 / 2.41 / 1.23 | **+54.8 % / +101.6 % / +26.8 %** | | |
| B wider pool | 28 | 1.86 / 2.35 / 1.08 | +42.3 % / +64.6 % / +18.9 % | 4 of 18 | 4 of 14 (97 %) |
| C groups | 116 (9; the largest 104) | 2.04 / 2.45 / 1.38 | +45.8 % / +87.3 % / +22.0 % | 8 of 18 | 6 of 14 (79 %) |
| D proposal | 202 (11; the largest 163) | 2.12 / 2.64 / 1.33 | +41.3 % / +97.3 % / +20.5 % | 10 of 18 | 6 of 14 (79 %) |
| E paying, no rule 4 | 116 | 1.82 / 2.28 / 1.02 | +46.2 % / +74.0 % / +22.3 % | 3 of 18 | 6 of 14 (79 %) |
| F wider pool, no rule 4 | 202 | 1.70 / 2.24 / 0.79 | +35.5 % / +76.6 % / +13.6 % | 4 of 18 | 1 of 14 (100 %) |
(`result_v24.json`, `output.txt`.)

**A defect of the proposal's definition:** linking related pairs chains them: A like B and B like C puts A with C, so
104 of C's 116 strategies fall in one group (163 of D's 202). A group made so is not "one bet".

## Which outcome happened
**O3.** Every alternative is below today's rules at a 20 % fall, on both halves; none beats A in more than half of the
2022-2026 windows. C and D raise the Sharpe (one large averaged group is smoother) but not the return at the accepted
fall. What each change does:
- **"Pays alone" carries information:** widening the pool costs on both halves (B -12.5 points whole, -7.9 on 2022+;
  F against E -10.7 and -8.7). Strategies that do not pay alone add their costs more than their protection.
- **Keeping one strategy per related set carries information:** dropping it (E) or spreading weight over the set (C)
  costs (-8.6 to -9.0 points whole). Which one of the set is kept (the first found) was not measured against another
  choice made without results.

## Step back
- The two properties the step back called "not about the portfolio" measure better than their order-free replacements.
  The objection to brief order stands as a principle (the answer depends on history) but its cost is not measured: the
  measured gain is in keeping **one** of a related set, not in which one.
- The 18 strategies that reduce v8's cause stay out by today's rules, and the measure supports those rules.
- What a practitioner would do: keep rules 2 and 4; if the principle matters, test whether brief order beats another
  choice made without results (for example, several random orders of the same pool: if brief order sits inside their
  spread, the timeline costs nothing, and only an order-free tie-break remains to choose). Not done: noted in topic 74.

## Recommendation
**Today's rules stay** (rules 2 and 4 as they are). Topic 74's proposal is rejected on this measure.
