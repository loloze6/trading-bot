# Night of 2026-12-17, session 1: portfolio creation (measures only)

Branch `night20261217-portfolio-creation`. The night's plan: `NIGHT_20261217_RUN.md` (session 1). Scripts and outputs:
`night_20261217/portfolio_creation/`. Nothing changed in `orchestration/combine/` nor in `trading-bot/`; no trial
ledger; the final coins never read (only the common records, 25 portfolio coins).

## The need (re-read at the start of every iteration)
**Make the live trading (the portfolio and its coins) stronger: a higher yearly return at the accepted worst fall, on
years not used to choose.**

**This session's own need:** a rule of portfolio creation (which strategies enter, at what weight) that has a clear
business reason, is standard (one rule for every case, a known and explicit mechanism rather than logic written for a
situation), clean, and beats today's rules on years not used to choose. The operator: "the portfolio creation where we
did not find the good logic that would have a strong rationale. Standard. Clean. And justified"; on rule 4: "finding
timeline impacts portfolio creation that makes no sense".
The business question (topic 74): which strategies, with which weights, make the portfolio's return at the accepted
fall highest on years not used to choose them?

## The frame of every measure (`frame.py`)
- **Pool:** v24's candidates (148 register books of kind `paying` with a common record); where a rule widens it, the 111
  of kind `confirmed` with a common record are added (259).
- **Fair test:** every input a rule reads that can be read on part of the record is read on **windows 1-18
  (2016-2021)** only: rule 1's placement (10 % of the days held), rule 2's t per box, rule 4's correlation on the days
  of the shared boxes, and any new input (a volatility, a cluster, a Sharpe). **Still read on the whole record:** the
  register's kind (`paying` = step 6 on the book's own research run) and step 5's answer on the common record (they
  are a run's verdicts, not recomputed here). The portfolio is then judged on **windows 19-32 (2022-2026)**, and also
  on the whole period and on windows 1-18 (in sample, for the picture).
- **Today's rules built the same way** (the base, "T18"): rules 1, 2, 4, 5 with their inputs on windows 1-18.
- **The measure:** the yearly return at a 20 % worst fall, each portfolio at its own scale on the span judged
  (`update.at_fall`); Sharpe beside it; **windows beaten**: each window's return at each portfolio's own scale,
  compared; **luck**: the chance of that many or more by a coin toss.
- **Proof of the frame:** today's rules on all windows rebuild v24's 18 books and weights exactly, and give the numbers
  of 2026-12-16 (+54.8 % / +101.6 % / +26.8 %).

## Iteration 1 (00:15 UTC): the v14 to v18 drop, strategy by strategy
**Step back.** INDEX.md shows +80.4 % (v14, 17 books) then +57.3 % (v18) and +58.5 % (v24): read as "the rules took a
wrong turn". Word by word: *which strategies* changed, and did the *measure* (the records) change?
**Hypothesis, before the measure.** v14 and v15 hold the same 17 books at the same weights (their portfolio.json), yet
v15 reads +66.6 %: the stable-bars rerun (topic 62, 2026-12-04) changed 17 common records. So part of the drop is the
records, not the rules. The rules' part: v18 = v14 minus 047-01.b1 (lost step 5 on its rerun record: "inconclusive")
plus 028-04 (admitted when rule 2 moved from the sign to the evidence, 2026-12-06).
**Expected:** (a) on today's records v14 and v18 are close (the drop is the records); (b) one of the two swaps carries
the difference.
**Numbers** (each version as stored, on today's common records; `iter1_v14_v18.py`, `iter1_output.txt`):
| Portfolio | Books | Yearly at a 20 % fall: whole / 1-18 / 19-32 | Sharpe whole | Beats v24 in 19-32 (luck) |
|---|---|---|---|---|
| v14 (= v12, v15) | 17 | +59.6 % / +101.1 % / +32.4 % | 1.99 | 13 of 14 (0.1 %) |
| v16, v17 (rule 2 by the sign) | 14 | +60.9 % / +95.2 % / +30.3 % | 1.91 | 11 of 14 (3 %) |
| v18 | 17 | +53.6 % / +100.6 % / +25.6 % | 1.92 | 2 of 14 |
| v24 | 18 | +54.8 % / +101.6 % / +26.8 % | 1.94 | |
| v14 minus 047-01.b1 | 16 | +60.7 % / +99.3 % / +32.2 % | 1.97 | 11 of 14 |
| v14 plus 028-04 | 18 | +53.0 % / +101.7 % / +25.9 % | 1.93 | 5 of 14 |
| v18 minus 028-04 | 16 | +60.7 % / +99.3 % / +32.2 % | 1.97 | 11 of 14 |
028-04 (`quiet dip in uptrend`, long, placed in 5 boxes): alone +19.1 % at a 20 % fall on 1-18, **-3.8 % on 19-32**
(Sharpe -0.81); its boxes' t on windows 1-18: +0.85, +1.47, -0.53, +0.17 (none shown to earn, none shown to lose);
on the whole record: -0.22, +0.87, +0.25, -0.42, -0.01.
**Reading.** Both expected outcomes happened.
1. **+80.4 → +57.3 is mostly not the rules:** on today's records v14 reads +59.6 % (the stored +80.4 % was read on the
   records before the stable-bars rerun, and on the days holding also has). The records' change is a correction of the
   data, not a choice.
2. **The rules' own part is 6 points, all of it 028-04's entry** (v14 → v18: -6.0 whole, -6.8 on 2022-2026; v18 without
   028-04 = v14 without 047-01.b1). 047-01.b1's exit costs nothing (+1.1 whole).
3. **Why 028-04 entered:** rule 2 asks "not shown to lose in a box" (t above -2). 028-04 is shown neither to lose nor
   to earn in any of its 5 boxes: it passes by absence of evidence. It is placed in 5 boxes, where it dilutes 9 other
   long strategies by rule 5 (their weight 0.10 → 0.091), and it lost on 2022-2026.
4. Leave-one-out on v18 is unstable between halves (018-05 +3.8 then -4.6 points; 074-01 +1.7 then -5.1), as
   2026-12-04 found: no rule should read it.
**Step back.** The question this raises is a word of the business question, *which strategies*: rule 2 lets in a
strategy with **no evidence that it earns where it is placed**. Step 6 (`paying`) says it earned on its own research
run (its own coins); step 5 on the common record says its signal is real; nothing asks that it earns **in the boxes
where the portfolio will run it, on the coins it will trade**. A practitioner admits a strategy for its expected
return, with evidence; "not shown to lose" is a bar for exclusion, not for admission. Next: the fair base (inputs on
windows 1-18), then rule 2's bar measured that way.

## Iteration 2 (00:50 UTC): the fair base, and rule 2's bar ("shown to earn" against "not shown to lose")
**The need, re-read.** A higher yearly return at the accepted fall on years not used to choose.
**Step back.** Iteration 1: the rules' one wrong turn admitted a strategy with no evidence that it earns where it is
placed. Word: *which strategies*.
**Hypothesis (business reason).** A strategy earns its place by its expected return where the portfolio runs it: the
portfolio's return is the sum of its members'; a member that does not earn adds only variance and, through rule 5,
takes weight from the members of its boxes that do. So admission asks for **evidence of earning**, at the workflow's
one level of evidence (|t| >= 2, step 5's), on the days the portfolio will run it: its days in a position inside its
boxes, on the portfolio coins, read on windows 1-18. Exclusion stays as today (not shown to lose in any box).
**Standard mechanism:** a one-sided test of the mean (t of the mean return of its in-box coin-days >= 2), the same
reader as rule 2's box t (`boxes.t_of`).
**Variants measured (fixed before the numbers):** E = today's rule 2 plus "shown to earn in its boxes" (pooled, t >=
2); E-wide = the same on the wider pool (paying alone or not: does "shown to earn on the portfolio coins" replace
"pays alone"?); S = rule 2 by the sign in every box (v16's form), read on 1-18, for reference.
**Expected outcomes:**
| # | Outcome | Meaning |
|---|---|---|
| O2a | E beats T18 on 19-32 at a 20 % fall and in most windows (luck <= 5 %) | evidence of earning is the admission bar |
| O2b | E about T18 (windows about half) | the bar changes little: few books differ |
| O2c | E below T18 | too strict: it drops members that earn little alone and protect the portfolio |
| O2d | E-wide about E or above | "pays alone" was a proxy for "earns on the coins and boxes where it runs" |
My expectation: O2a or O2b (I do not know which); O2d unsure.
**Numbers** (`iter2_admission.py`, `iter2_output.txt`; yearly at a 20 % fall whole / 1-18 / 19-32; windows of 19-32
beaten against T18):
| Portfolio | Books | At a 20 % fall | Sharpe whole / 19-32 | Beats T18 on 19-32 (luck) |
|---|---|---|---|---|
| T_all: today's rules, inputs on all windows (= v24; it saw 2022-2026) | 18 | +54.8 / +101.6 / +26.8 % | 1.94 / 1.23 | 10 of 14 (9 %) |
| **T18: today's rules, inputs on 1-18 (the fair base)** | 19 | **+45.2 / +87.5 / +21.0 %** | 1.80 / 1.03 | |
| E: T18 + shown to earn in its boxes (t >= 2) | 16 | +44.6 / +83.8 / +20.2 % | 1.80 / 1.00 | 6 of 14 (79 %) |
| E-wide: E on paying + confirmed | 23 | +45.1 / +88.1 / +20.3 % | 1.97 / 1.11 | 6 of 14 (79 %) |
| S: T18 + every box's sign above 0 (v16's form) | 15 | +52.8 / +80.4 / +25.5 % | 1.75 / 1.05 | 9 of 14 (21 %) |
T18 differs from v24 by three books: 005-02.d2 and 036-01.g1.b1 in (their boxes did not yet show a loss on 1-18),
067-02.b1.b1.d3 out. E drops 028-04 (pooled t 1.14) but also 026-04 (a short, 1.76), 103-02.g1.d1.b1 (1.13) and one
011-01.
**Reading.** **O2b/O2c: the evidence bar does not help** (-0.8 points on 2022-2026, 6 of 14 windows). It removes
028-04, and with it a short and 103-02, which earned on 2022-2026 (2026-12-04's finding). **O2d holds:** asking
"shown to earn on the portfolio coins, in its boxes" in place of "pays alone" gives the same result (+20.3 % against
+20.2 %) with other books: the value of "pays alone" is that of evidence of earning, not of step 6 itself. The sign rule
(S) is the only one above the base (+4.5 points, 9 of 14, luck 21 %: within noise), and it drops both shorts (074-01,
026-04).
Two facts for the rest of the night: (1) **the fair base is 5.8 points below v24 on 2022-2026**: reading the rules'
inputs only on 2016-2021 costs that much (the boxes' t and correlations seen through 2026 helped v24); every variant
is compared with T18, never with v24's figures. (2) **Differences of +-5 points and 6 to 9 windows of 14 are noise**
here: a rule must do clearly better than that to be called better.
**Step back.** Admission by a strategy's own evidence moves the result within noise, whichever bar. What remains
unmeasured: *which one* of a related set enters (the timeline), *how "one bet" is defined* (rule 4's order against a
standard clustering), and *the weights*. Next: the timeline and "one bet".
