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
(paying pool kept).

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

## Reading
(to be written after the measure)
