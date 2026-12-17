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

## The result in brief (the Summary at the end has the tables)
1. **Every portfolio figure is inflated by the admission's lookahead:** step 6's "pays alone" is read on 2018-2025 and
   the tests judged those years. Removed, the return at a 20 % fall falls by about 17-20 points (today's rules +61.0 %
   → +41.4 %; on v8's list +50.9 % → +33.6 %). Expect live about +35 to +40 % at a 20 % fall, not +55 to +68 %.
2. **Recommended: C2 + ERC.** Admit on step 6 without its Calmar check; rule 4 holds the largest set of strategies no
   two of which are the same bet (order-free); weights by equal risk contribution. Honest walk-forward 2018-2026:
   +68.3 % against +41.4 % (20 of 24 windows), above today's spread on every tie-break, on two universes and an older
   list. Risks: found by search (~90 variants), below today's on 2026 (8 months), a large change to the live set.
3. Today's rules: "one strategy per bet", the boxes and step 6 carry; brief order has no reason and was lucky; the
   v14 → v18 drop was the records' rerun plus 028-04.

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

## Iteration 1 (00:10 UTC): the v14 to v18 drop, strategy by strategy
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

## Iteration 2 (00:13 UTC): the fair base, and rule 2's bar ("shown to earn" against "not shown to lose")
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

## Iteration 3 (00:16 UTC): the timeline and "one bet"
**The need, re-read.** A higher yearly return at the accepted fall on years not used to choose.
**Step back.** Admission by a book's own evidence moves the result within noise (iteration 2). 2026-12-16 measured
that keeping one strategy per related set carries value, but not whether *which one* matters, nor whether "related
set" is well defined (linked pairs chain: 104 of 116 in one group). Words: *which strategies* (which one of a set).
**Hypotheses (business reasons).**
- H3a, the timeline: which member of a related set enters matters little, because related members are by definition
  close substitutes (correlation >= 0.6 on the days they compete). Test: brief order against 100 random orders of
  the same admitted books (rule 4 then rule 5, inputs on 1-18). If brief order sits inside their spread, the
  timeline costs nothing measurable and only a clean, order-free tie-break remains to choose.
- H3b, "one bet" by a standard clustering: the portfolio's diversification is in its number of independent bets. The
  standard way to group items by similarity without an order is hierarchical clustering; **complete linkage** cut at
  rule 4's bar (distance 1 - |correlation| <= 0.4) makes a group in which **every pair** is related (no chain: A like
  B and B like C does not put A with C unless A is like C). The distance is rule 4's own measure (on the days of the
  boxes the pair shares, >= 365 days; otherwise unrelated, distance 1), on windows 1-18. Three ways to fill one bet's
  place: **K-med** the medoid (the member most correlated with the others: the most typical version of the bet;
  no result read); **K-split** every member at an equal share of the bet's place (rule 5 counts the bet once, on the
  union of its members' boxes); **K-best** the member with the best Sharpe on windows 1-18 (a choice by its own
  result, as a reference; it also answers A37: is a variant better on 1-18 better on 19-32?). Also **G-best**: rule
  4's greedy pass in order of the Sharpe on 1-18 (best first) instead of brief order.
**Expected outcomes:**
| # | Outcome | Meaning |
|---|---|---|
| O3a | brief order inside the random orders' middle 80 % on 19-32 | the timeline costs nothing measurable; an order-free tie-break replaces it at no cost |
| O3b | brief order in the top or bottom 10 % | the timeline matters: it must be replaced by a rule with a reason |
| O3c | a clustering (K-med or K-split) at or above T18 on 19-32, windows at least half | "one bet" defined order-free, by a standard method, with no loss: the clean replacement of rule 4 |
| O3d | K-best / G-best above T18 on 19-32 with luck <= 5 % | the better-proven variant should be kept |
My expectation: O3a, and O3c for K-med (about T18); K-best and G-best within noise (a book's Sharpe on one half says
little of the other, as 2026-12-04).
**Numbers** (`iter3_one_bet.py`, `iter3_output.txt`; 118 books admitted by rules 1-2 on 1-18; yearly at a 20 % fall
whole / 1-18 / 19-32; windows of 19-32 beaten against T18):
| Portfolio | Books (bets) | At a 20 % fall | Sharpe 19-32 | Beats T18 on 19-32 (luck) |
|---|---|---|---|---|
| T18, brief order | 19 | +45.2 / +87.5 / +21.0 % | 1.03 | |
| 100 random orders: 10 % / median / 90 % | 18-21 | whole +44.5 / +50.3 / +60.3; 19-32 **+18.5 / +23.0 / +28.8 %** | 0.92 / 1.05 / 1.19 | median 8 of 14 |
| G-best: rule 4 greedy, best Sharpe on 1-18 first | 19 | +46.9 / +110.1 / **+16.6 %** | 0.87 | 4 of 14 (97 %) |
| G-worst (reference) | 20 | +39.3 / +57.8 / +19.7 % | 0.96 | 7 of 14 |
| K-medoid, complete linkage | 26 (26) | +48.4 / +74.5 / +23.0 % | 1.04 | 8 of 14 (40 %) |
| **K-split, complete linkage** | 118 (26) | **+56.0 / +88.6 / +23.2 %** | 1.06 | 7 of 14 (61 %) |
| K-best, complete linkage | 26 (26) | +61.4 / +98.7 / +26.1 % | 1.15 | 8 of 14 (40 %) |
| K-split, average linkage | 118 (19; largest 86) | +57.8 / +117.1 / +25.6 % | 1.13 | 10 of 14 (9 %) |
| K-best, average linkage | 19 (19) | +67.3 / +129.8 / +28.3 % | 1.18 | 10 of 14 (9 %) |
| K-split, single linkage (the chain of 2026-12-16) | 118 (11; largest 104) | +51.7 / +95.3 / +27.5 % | 1.34 | 9 of 14 (21 %) |
Brief order's place among the 100 random orders: above 15 % of them on the whole period, 37 % on 1-18, 30 % on 19-32.
Complete linkage: 26 bets, the largest 29 and 20 books (every pair inside related at >= 0.6).
**Reading.**
- **O3a: the timeline costs nothing measurable.** Brief order sits at the 30th percentile of random orders on
  2022-2026, inside their middle 80 %. The objection to it is one of principle (the same books found in another order
  give another portfolio), not of measured cost.
- **The order alone moves the result by +-5 points on 2022-2026** (+18.5 % to +28.8 %, 10 to 90 %). This is the noise
  floor of any rule that keeps one of a related set: a selection rule that moves the result by less is not
  distinguishable from an arbitrary order.
- **O3d does not hold: the variant better on 1-18 is not better on 19-32.** G-best is the best on 1-18 (+110 %) and
  the worst on 19-32 (+16.6 %, 4 of 14). K-best's higher figures are inside the same noise. Topic 73 / A37 answered on
  this pool: no.
- **O3c holds for K-split (complete linkage):** order-free, every pair of a bet related, no chain, no result read; it
  equals the median random order on 2022-2026 (+23.2 % against +23.0 %) and is above T18 on the whole period
  (+56.0 % against +45.2 %). It is what "the expected value of keeping one at random" becomes when made a rule: all
  members, sharing one place.
**Step back.** *Which strategies* (iterations 2 and 3): every admission or tie-break rule lands inside the noise of
an arbitrary order. The words not yet measured: **which weights**, and **the accepted fall** (where the risk is read).
A practitioner, facing returns that do not carry from one period to the next (2026-12-04; G-best here) and risks
that do (STRATEGY_TRAITS: exposure 0.97, share of the falls 0.84), stops estimating returns and allocates by risk.
Next: weights by risk, on bets.

## Iteration 4 (00:17 UTC): which weights, by risk
**The need, re-read.** A higher yearly return at the accepted fall on years not used to choose.
**Step back.** Selection moves the result within the noise of an arbitrary order (iteration 3). Words left: *which
weights*; *the accepted fall*. Rule 5 weights by crowding (1 / the strategies in its most crowded box): a capital rule
(a box never holds more than one full strategy), blind to how much each strategy moves and to how they move together.
**Hypothesis (business reason).** Returns do not carry from one period to the next (2026-12-04; G-best, iteration 3);
risks do (STRATEGY_TRAITS_RUN: exposure 0.97, share of the falls 0.84). The textbook answer when returns cannot be
estimated is to **allocate by risk only**: each bet carries an equal share of the portfolio's risk (risk parity:
Qian 2005; Maillard, Roncalli and Teiletche 2010, "equal risk contribution"). A bet that moves more gets less money, a
bet that diversifies the others gets more, and no return is read. Because the operator's measure reads risk as the
worst fall, the risk can also be read in the tail: each bet's share of the portfolio's worst days (expected shortfall
contributions), the same principle on the measure the operator uses.
**Standard mechanisms, all fixed before the numbers, all estimated on windows 1-18:** each book's daily series x (rule
6 on it alone: the mean over the coins of its return, so the portfolio is the weighted sum of the x's).
- On T18's own 19 books (the weights alone change): **EQ** equal weights; **IV** inverse volatility of x; **ERC** equal
  risk contribution on the covariance of the x's; **ES** equal contribution to the expected shortfall (the portfolio's
  worst 5 % days); **ES20** the same on 20-day sums (closer to a fall).
- On the bets (complete linkage, every member at an equal share of its bet: K-split of iteration 3, 118 books, 26
  bets): **B-ERC** equal risk contribution across bets; **B-ES20**; and **HRP** (López de Prado 2016: the standard
  hierarchical risk parity on the 118 books, single-linkage tree on the correlation distance, recursive bisection
  with inverse variance).
**Expected outcomes:**
| # | Outcome | Meaning |
|---|---|---|
| O4a | a risk weighting beats T18 on 19-32 at a 20 % fall, in clearly most windows (luck <= 5 %) | allocating by risk is the missing rule |
| O4b | within noise (+-5 points, luck > 20 %) | rule 5's crowding is as good as a risk weighting on these books |
| O4c | below | rule 5 carries something a risk weighting loses (capital per box) |
| O4d | the tail-read (ES, ES20) above the variance-read (ERC) | the operator's measure is better served by reading risk where it reads it |
My expectation: ERC and ES20 at or a little above T18 on 19-32 (O4b, perhaps O4a on the bets); IV below (the rare
traders' trap of 2026-12-02).
**Numbers** (`iter4_weights.py`, `iter4_output.txt`; yearly at a 20 % fall whole / 1-18 / 19-32; windows of 19-32
beaten against T18):
| Weights (inputs on 1-18) | Books | At a 20 % fall | Sharpe 19-32 | Beats T18 on 19-32 (luck) | whole (luck) |
|---|---|---|---|---|---|
| T18: rule 5 | 19 | +45.2 / +87.5 / +21.0 % | 1.03 | | |
| EQ, equal | 19 | +41.8 / +84.0 / +17.2 % | 0.97 | 6 of 14 (79 %) | 16 of 32 |
| **IV, inverse volatility** | 19 | **+48.9 / +90.2 / +28.0 %** | 1.23 | **10 of 14 (9 %)** | 21 of 32 (5.5 %) |
| ERC, equal risk contribution | 19 | +44.8 / +75.6 / +29.2 % | 1.24 | 6 of 14 (79 %) | 13 of 32 |
| ES, ES20 (tail parity) | 19 | +13.8 / ... ; +7.8 / ... | | | |
| B-EQ, 26 bets equal | 118 | +51.8 / +83.5 / +19.2 % | 1.00 | 5 of 14 | 14 of 32 |
| B-ERC, 26 bets | 118 | +52.1 / +110.4 / +30.7 % | 1.26 | 7 of 14 (61 %) | 17 of 32 |
| B-ES20 | 118 | +42.2 / +66.9 / +29.0 % | 1.12 | 6 of 14 | 13 of 32 |
| HRP, 118 books | 118 | +33.6 / +97.0 / +24.9 % | 1.08 | 6 of 14 | 12 of 32 |
| HRP, T18's books | 19 | +30.5 / +55.5 / +28.4 % | 1.05 | 6 of 14 | 11 of 32 |
**A defect, not a finding:** the tail parity (ES, ES20) is ill-posed when a member hedges the portfolio (its
contribution to the tail is negative); my multiplicative algorithm then gave 0.98 of the weight to one short (026-04).
Its numbers say nothing about the idea; tail parity is set aside as built.
**Reading.**
- **O4b for most, a lead for IV.** Every risk weighting raises the return at a 20 % fall on 2022-2026 (+3.9 to +9.7
  points; Sharpe 1.05 to 1.26 against 1.03), but most beat T18 in only 6 or 7 of the 14 windows: the gain sits in the
  worst fall (one event), not across the windows. **IV is the only one better on both halves and on most windows**
  (19-32: 10 of 14, luck 9 %; whole: 21 of 32, luck 5.5 %; 1-18: +90.2 % against +87.5 %).
- ERC and B-ERC tilt toward the shorts (ERC: 026-04 0.28, 074-01 0.09; the long books 0.007 to 0.04): they trade
  return in the rising half (ERC 1-18: +75.6 % against +87.5 %) for the falling half. A bet on the period, not a gain.
- HRP: below on the whole period; its single-linkage tree is the chain problem again.
- The rare traders' trap of 2026-12-02 (a rolling 365-day volatility over every day) did not appear with a volatility
  fixed once on 1-18.
**Step back.** One reading of 14 windows cannot tell a weighting rule from luck: each portfolio here is one draw of
the admitted set (brief order). The standard way to separate the rule from the set is a **paired test over many sets**:
the same weighting compared with rule 5 on each of the 100 random orders of iteration 3, and in **both directions**
(inputs on 1-18 judged on 19-32, and inputs on 19-32 judged on 1-18). Next.

## Iteration 5 (00:19 UTC): the weighting rules in a paired test over 100 admitted sets, both directions
**The need, re-read.** A higher yearly return at the accepted fall on years not used to choose.
**Step back.** Iteration 4's single comparison mixes the weighting rule with one draw of the set. Word: *which
weights*, separated from *which strategies*.
**Hypothesis.** If inverse volatility (or ERC) is a better rule than rule 5 for the reason given (allocate by the
risk that carries, not by a count of strategies per box), it beats rule 5 on most of the 100 admitted sets (the 100
random orders), on the half not used, **in both directions**: inputs on 1-18 judged on 19-32, and inputs on 19-32
judged on 1-18 (every rule input then read on 19-32: boxes, t, correlations, volatilities).
**Variants (fixed before the numbers):** R5 (rule 5), EQ, IV (inverse volatility of each book's daily series, all its
days), IVin (inverse volatility on its days in a position only: its risk per day it trades, the form the card names
for "a future risk weight"), ERC.
**Expected outcomes:**
| # | Outcome | Meaning |
|---|---|---|
| O5a | IV (or another) beats R5 at a 20 % fall in >= 70 % of the sets in both directions, and the pooled windows beaten clearly above half | a weighting rule that carries: proposed |
| O5b | it beats R5 in one direction only | it fits the period (a regime bet), not a rule |
| O5c | about half the sets | no weighting rule beats rule 5 measurably |
My expectation: IV beats R5 in most sets 1-18 → 19-32; I do not know the other direction. IVin: about R5.
**Numbers** (`iter5_paired.py`, `iter5_output.txt`, `iter5_sets_*.csv`; 101 sets = brief order + 100 random orders;
each weighting against rule 5 on the same set, at each one's own 20 %-fall scale on the half judged):
| Weighting | 1-18 → 19-32: sets where it beats R5 | mean difference | Sharpe above R5 | windows won, pooled | 19-32 → 1-18: sets where it beats R5 | mean difference | Sharpe above R5 | windows won, pooled |
|---|---|---|---|---|---|---|---|---|
| EQ | 1 of 101 | -3.9 points | 3 | 618 of 1,414 (44 %) | 11 of 101 | -2.3 | 0 | 691 of 1,818 (38 %) |
| IV | **101 of 101** | **+7.8** | 101 | **1,011 of 1,414 (72 %)** | **6 of 101** | **-12.0** | 30 | 623 of 1,818 (34 %) |
| IVin | 19 of 101 | -1.6 | 43 | 588 (42 %) | 2 of 101 | -15.0 | 5 | 305 (17 %) |
| ERC | 101 of 101 | +9.3 | 101 | 731 (52 %) | 25 of 101 | -4.6 | 74 | 1,035 (57 %) |
Rule 5's mean at a 20 % fall over the sets: +23.4 % on 19-32, +72.1 % on 1-18.
**Reading: O5b.** Inverse volatility and ERC beat rule 5 in every set when fixed on 2016-2021 and judged on
2022-2026, and lose in most sets the other way (IV in 95 of 101). **They fit the period, they are not a better rule:**
a weighting by risk moves money away from the books that move most (the long books that are in the market most
days) toward the quiet ones and the shorts; it pays in the falling half and costs in the rising half. Which half comes
next is not known, so it is a bet on the market, not a rule. (The sets overlap a great deal: 101 of 101 is not 101
independent proofs; the reversal is what decides.)
**What carries in both directions: rule 5 against equal weights** (EQ below R5 in 100 of 101 sets one way and 90 of
101 the other, Sharpe below in nearly all). That is the first measured justification of rule 5 in both directions.
**Why rule 5 beats equal weights (its business reason, as the numbers show it):** rule 5 gives a strategy alone in a
box (a specialist of a market state: 122-02, 036-01, 077-01) a large weight and a strategy placed in five long boxes
(a generalist, in the market most days) a small one. It spreads the money across **market states**, not across
strategies: each state the research found an edge in gets its own money. Equal weights let the many generalist longs
dominate, and with them the market's own direction.
**Step back.** The test that tells a rule from a fit to the period is now set: **paired over the admitted sets, in
both directions**. Applied to today's rules, it can justify each of them or show which costs. Next: today's other
rules (pays alone, one per related set, the box evidence) and the order-free K-split through the same test.

## Iteration 6 (00:24 UTC): today's rules, each through the two-direction test; the order-free "one bet"
**The need, re-read.** A higher yearly return at the accepted fall on years not used to choose.
**Step back.** Iteration 5 set the test that separates a rule from a fit to the period. The operator's need asks for
rules "justified": today's rules have been measured only on one direction (2026-12-04, 2026-12-16 with inputs on the
whole record). Words: *which strategies* (pays alone; one per related set; the box evidence), measured both ways.
**Hypotheses (each a business reason):**
- "Pays alone" (rule 2) carries because it is evidence that the strategy earns (iteration 2): dropping it lets in
  books that add their costs. Expected: the wider pool below today's in both directions.
- "One per related set" (rule 4) carries because rule 5 counts strategies, not bets: without it, a bet found in many
  versions takes many places. Expected: no rule 4 below today's in both directions.
- "Not shown to lose in a box" (rule 2) carries little (a weak bar). Expected: about equal without it.
- K-split (complete-linkage bets, members equal, rule 5 on bets; no order, no result) is at or above the middle of
  today's random orders in both directions: the clean replacement of brief order.
**Variants (fixed before the numbers; each over 101 orders where an order exists):** T (today), W (wider pool:
paying + confirmed), N4 (no rule 4: every admitted book, rule 5), NB (no box exclusion), K-split and K-medoid (complete
linkage), K-split-own (each member keeps its own boxes; rule 5 counts the bets present in a box; a member's weight is
its bet's place split among the bet's members).
**Expected outcomes:** O6a the three of today's rules carry in both directions (each removal below in both); O6b one
carries in one direction only (a fit); O6c K-split at or above the median random order in both directions (then
recommended for its principle, at no cost); O6d K-split below in one direction.
**Numbers** (`iter6_rules_both_ways.py`, `iter6_output.txt`; yearly at a 20 % fall on the half judged; T's 101 orders
= brief + 100 random):
| | 1-18 → 19-32 | 19-32 → 1-18 |
|---|---|---|
| T today: admitted; brief order; random 10 / 50 / 90 % | 118; +21.0 %; +18.5 / +23.0 / +28.8 % | 110; **+87.1 %** (its 89th percentile); +57.1 / +70.7 / +90.7 % |
| **W wider pool (paying + confirmed), same order index** | 207 admitted; mean +24.6 % against +23.5 %; **above T in 65 of 101 orders**; windows 779 of 1,414 (55 %) | 178; mean +80.0 % against +71.9 %; **above T in 75 of 101**; windows 1,120 of 1,818 (62 %) |
| NB no box exclusion | identical to T (on 1-18 no admitted book is shown to lose in a box) | 118 admitted; above T in 33 of 101; windows 656 of 1,818 (36 %) |
| N4 no rule 4 (every admitted book, rule 5) | +23.3 %, T's 52nd percentile | +74.0 %, 61st |
| K-split, complete linkage | +23.2 %, 51st (26 bets) | +67.0 %, 38th (28 bets) |
| K-medoid, complete linkage | +23.0 %, 50th | +73.2 %, 57th |
| K-split-own (members keep their boxes) | +23.2 %, 51st | +66.5 %, 35th |
**Reading.**
- **O6a does not hold as expected; the picture changes on "pays alone".** With the rules' inputs read on one half and
  over 101 orders, **the wider pool is above today's in both directions** (65 and 75 of 101 orders; windows 55 % and
  62 %). 2026-12-16's opposite reading (B -12.5 points) was one order (brief) with inputs read on the whole record.
  Its business reading: topic 74's objection was right in kind: "pays alone" asks a strategy to be a portfolio on its
  own, and refuses strategies that are real (step 5 on the common record), not shown to lose where they are placed,
  and earn little alone; through rule 5 they bring money to market states the paying books do not cover. To check
  order-free before it is called a finding (next).
- **The box exclusion carries in one direction and costs nothing in the other**: justified as it is.
- **Rule 4 (one per related set) is not measurably better than no rule 4**, nor than the order-free bets, over the
  random orders (all between the 35th and 61st percentile in both directions): which of them is used does not show in
  the result. 2026-12-16's "one per related set carries value" was again one order (brief) on whole-record inputs.
- **Brief order itself is lucky in direction 2** (89th percentile): one draw.
**Step back.** Every past verdict on these rules rested on one order and inputs read on the whole record; across
orders and in both directions only two facts stand: rule 5 beats equal weights; the pool should perhaps not require
"pays alone". Next, the pool order-free (no order to draw), and a third split that removes the regime confound.

## Iteration 7 (00:29 UTC): the pool, order-free, on four splits
**The need, re-read.** A higher yearly return at the accepted fall on years not used to choose.
**Step back.** Iteration 6: the wider pool beat "pays alone" over random orders in both directions. An order is a
draw; to call it a finding it must hold where no order is drawn, and not be a fit to the halves' regimes (2016-2021
rising, 2022-2026 falling: iteration 5 showed how a rule can win one way by tilting to the period).
**Hypothesis (business reason).** A real strategy (step 5 confirmed on the portfolio coins), not shown to lose where
it is placed, adds to the portfolio even if it does not pay alone, because the portfolio's return at its accepted
fall depends on covering more market states with an edge, not on each member being a portfolio by itself (topic 74's
"a hedge is refused by design").
**Test (fixed before the numbers).** Pool P (paying) against pool Wd (paying + confirmed), with three order-free
structures: N4 (every admitted book, rule 5), K-split and K-medoid (complete-linkage bets); on four splits: inputs on
1-18 judged on 19-32; on 19-32 judged on 1-18; on the odd windows judged on the even; on the even judged on the odd
(alternating windows of about four months: each side holds rising and falling years, so a tilt to one regime cannot
win both ways).
**Expected outcomes:** O7a Wd above P for most structures on all four splits (windows above half): the wider pool is
the rule; O7b Wd above P on the halves but not on the alternating splits: a regime effect; O7c no consistent sign: the
pool's effect is noise.
**Numbers** (`iter7_pool.py`, `iter7_output.txt`; yearly at a 20 % fall on the windows judged, pool P / pool Wd;
windows won by Wd):
| Split | Admitted P / Wd | N4 | K-split | K-medoid |
|---|---|---|---|---|
| 1-18 → 19-32 | 118 / 207 | +23.3 / +12.6 %; Wd 4 of 14 | +23.2 / +17.7 %; 4 of 14 | +23.0 / +22.8 %; 9 of 14 |
| 19-32 → 1-18 | 110 / 178 | +74.0 / +77.6 %; 11 of 18 | +67.0 / +77.3 %; 14 of 18 | +73.2 / +68.3 %; 8 of 18 |
| odd → even | 112 / 199 | +33.9 / +31.1 %; 7 of 16 | +34.3 / +31.7 %; 7 of 16 | +32.5 / +32.4 %; 8 of 16 |
| even → odd | 112 / 178 | +56.4 / +47.5 %; 6 of 16 | +82.0 / +51.6 %; 0 of 16 | +85.5 / +59.7 %; 2 of 16 |
**Reading: O7c leaning to P — the wider pool does not carry; "pays alone" does.** Order-free, P is at or above Wd in 9
of 12 comparisons, and in all six on the alternating splits, where no regime tilt can win both ways. Iteration 6's
reading (W above T over random orders) came from rule 4's greedy pass drawing among 207 books, not from the pool:
**not a finding**, and no note was sent. 2026-12-16's "pays alone carries value" stands, now on four splits.
Its business reason, as measured: step 6's verdict is evidence of earning drawn from more data than the box t on half
the portfolio coins (the book's own research run). **Caveat:** that verdict is read on the whole research run, which
overlaps the windows judged; this is the one input of the test that is not split (as in every test since 2026-12-04).
**Step back.** Today's rules so far: rule 5 (both directions), pays alone (four splits), the box exclusion (one
direction, no cost the other) carry. Rule 4 and its order were indistinguishable from the order-free structures on
the halves. Next: the structure question ("one bet") and the risk weightings on the alternating splits too, paired
over the orders: then each of today's rules has its two-way, four-split justification, or its replacement.

## Iteration 8 (00:32 UTC): the structure and the weights on all four splits, paired over the orders
**The need, re-read.** A higher yearly return at the accepted fall on years not used to choose.
**Step back.** Two questions left half-measured: (1) "one bet": rule 4 (an order), no rule 4, K-split, K-medoid were
indistinguishable on the halves; (2) the risk weightings fitted the halves' regimes. The alternating splits remove
that confound.
**Hypotheses.** H8a: the "one bet" structures stay indistinguishable on the alternating splits (then the cleanest,
order-free one replaces rule 4's order at no cost). H8b: IV and ERC do not beat rule 5 on both alternating splits
(they are a tilt, not a rule); if they did, the halves' asymmetry would be the regime, and they would deserve a second
look.
**Test.** The paying pool, every input on the estimation windows; 101 orders (brief + 100 random) on each of the four
splits; per order: rule 5 against EQ, IV, ERC (paired); per split: N4, K-split, K-medoid placed among T's 101 orders.
**Expected outcomes:** O8a H8a and H8b hold; O8b a structure is above T's 70th percentile on all four splits (then it
is better, not only cleaner); O8c IV or ERC beats rule 5 in most orders on all four splits.
**Numbers** (`iter8_four_splits.py`, `iter8_output.txt`). Weights against rule 5, paired over 101 orders: orders where
it is above R5 at a 20 % fall / mean difference in points / windows won pooled:
| Split | EQ | IV | ERC |
|---|---|---|---|
| 1-18 → 19-32 | 1 / -3.9 / 44 % | 101 / +7.8 / 72 % | 101 / +9.3 / 52 % |
| 19-32 → 1-18 | 11 / -2.3 / 38 % | 6 / -12.0 / 34 % | 25 / -4.6 / 57 % |
| odd → even | 2 / -1.7 / 29 % | 15 / -2.5 / 57 % | 52 / +0.1 / 66 % |
| even → odd | 50 / -0.1 / 41 % | 95 / +12.8 / 64 % | 96 / +11.8 / 64 % |
Structures placed among rule 4's 100 random orders (percentile at a 20 % fall; windows won against the 101, pooled):
| Split | rule 4's random 10 / 50 / 90 % | N4 | K-split | K-medoid |
|---|---|---|---|---|
| 1-18 → 19-32 | +18.5 / +23.0 / +28.8 % | 52th; 44 % | 51th; 44 % | 50th; 42 % |
| 19-32 → 1-18 | +57.1 / +70.7 / +90.7 % | 61th; 39 % | 38th; 35 % | 57th; 42 % |
| odd → even | +28.7 / +35.1 / +41.1 % | 43th; 40 % | 44th; 42 % | 29th; 39 % |
| even → odd | +55.3 / +64.4 / +76.5 % | 13th; 34 % | 97th; 61 % | 100th; 74 % |
**Reading.**
- **Rule 5 against equal weights carries on all four splits** (EQ never above in most orders; windows 29 to 44 %).
- **IV is a tilt** (wins two splits, loses two): H8b holds for IV.
- **ERC is the nearest to a rule that carries, and does not pass the bar set in iteration 5:** at a 20 % fall it is
  above rule 5 in 101, 25, 52 and 96 of 101 orders (mean +4.2 points over the four splits), windows above half on all
  four (52 to 66 %); it loses where its covariances are read on 2022-2026 alone (the shorts then get large weights,
  which cost in the rising years). In live the weights would be read on all the years (mixed regimes), which the
  alternating splits imitate; there it ties once and wins once. Not proposed; noted as a lead with its condition.
- **H8a holds: the "one bet" structures are indistinguishable from rule 4's orders** on three splits and above them on
  the fourth (K-split 97th, K-medoid 100th on even → odd). No structure is above the 70th percentile on all four
  (O8b does not hold). **So the timeline can be replaced at no measurable cost** by an order-free definition of one
  bet. Of the three: N4 (no rule 4) is simplest but keeps every copy of a bet (118 strategies live, a bet found in many
  versions crowds its boxes); K-split keeps them all too; **K-medoid keeps rule 4's intent (one strategy per bet,
  26 live) and replaces "the first found" by "the most typical member of the bet"** (no result read, no order).
**Step back.** *Which strategies* and *which weights* are now measured on four splits: today's rules 2 and 5 are
justified, rule 4's order costs nothing and has a clean replacement, no weighting is a clear gain. The word left
untouched is **the accepted fall itself**: every portfolio so far is a fixed mix, and its worst fall is one event in a
turbulent stretch. Next: the portfolio's exposure over time.

## Iteration 9 (00:40 UTC): the accepted fall — the portfolio's exposure over time
**The need, re-read.** A higher yearly return **at the accepted worst fall** on years not used to choose.
**Step back.** Every portfolio so far is a fixed mix: its worst fall is one event, a turbulent stretch. What controls
risk today (`common/sizing.md`): factor 1 scales every position to its coin's own volatility at every bar (60 bars);
factors 2 to 4 are fixed numbers. **Nothing reacts when the positions start to move together** (in a crash the coins
and the strategies' bets become one bet: the correlation factor, fixed, then overstates the diversification).
Word: *the accepted fall*.
**Hypothesis (business reason).** Losses cluster in time (volatility clustering: the most robust fact of market
returns; Mandelbrot 1963, Engle 1982). The portfolio's deepest fall is made in a stretch where its own volatility is
high. Scaling the portfolio by its own recent volatility (a volatility target, the standard mechanism: Moreira and
Muir 2017; Harvey et al. 2018) keeps its risk steady: it cuts the deepest falls more than the return, so at the same
accepted fall it can carry more money on average. It reads no return and chooses nothing; it is factor 1's rule
applied once more, to the whole portfolio.
**Mechanism (fixed before the numbers):** exposure on day d = min(2, sigma_ref / sigma_60(d)), sigma_60(d) the standard
deviation of the portfolio's daily returns over the 60 days before d (through d-1's close; at least 20 days, else
exposure 1), sigma_ref its standard deviation on the estimation windows; 60 bars and the cap of 2 are factor 1's own.
The fixed mix's weights are unchanged (rule 5). A band of 20 and 120 days is shown, not chosen.
**Test.** T's 101 orders on each of the four splits (inputs on the estimation windows), each fixed mix against the
same mix with the target, paired.
**Expected outcomes:** O9a the target raises the return at a 20 % fall in most orders on all four splits (windows
about half or above: it acts on the falls, not on every window): proposed for the sizing layer; O9b on some splits
only; O9c it lowers it (the portfolio's volatility does not lead its falls: the falls come as jumps).
**Why this cannot leak:** sigma_60 at day d reads returns up to d-1's close only (what the live bot would know);
sigma_ref is read on the estimation windows; no return is used to choose.
**Numbers** (`iter9_vol_target.py`, `iter9_output.txt`; the target against the fixed mix, paired over 101 orders:
orders above / mean difference in points / windows won pooled):
| Split | 60 days (fixed before) | 20 days (band) | 120 days (band) | mean exposure (60); days at the cap |
|---|---|---|---|---|
| 1-18 → 19-32 | 6 / -3.0 / 38 % | 0 / -8.1 / 35 % | 54 / +0.1 / 46 % | 1.38; 19 % |
| 19-32 → 1-18 | 79 / **+25.8** / 67 % | 48 / +2.9 / 54 % | 97 / +30.0 / 66 % | 1.00; 11 % |
| odd → even | 48 / -0.6 / 47 % | 9 / -8.8 / 37 % | 88 / +5.1 / 53 % | 1.29; 20 % |
| even → odd | 51 / -1.0 / 55 % | 12 / -8.7 / 45 % | 0 / -14.6 / 30 % | 1.34; 21 % |
**Reading: O9b.** The target helps a great deal on 2016-2021 (+25.8 points: its falls, 2018 and the crashes of 2020
and 2021, came after the portfolio's volatility had risen) and not on the other splits (2022-2026's falls came as
jumps: the target, levered up to its cap in the quiet months before them, made them worse). The band is not even
(20 days loses everywhere; 120 days flips sign between the alternating splits). **Not proposed.** The portfolio's
recent volatility does not lead its falls reliably on these records.
**Step back.** Every test so far fixes the rules on one block of years. The portfolio is not built that way: a
version is rebuilt on all the records so far and runs forward. The standard test of an allocation rule as it is used
is **walk-forward**: rebuild on windows 1..k, run window k+1, for every k. It also answers the condition left on ERC
(estimated on mixed years, as in live). Next.

## Iteration 10 (00:42 UTC): walk-forward, the rules as a version is built
**The need, re-read.** A higher yearly return at the accepted fall on years not used to choose.
**Step back.** The splits fix the rules on one block of years; production rebuilds a version on all the records so
far and runs it forward. Word: *years not used to choose*, read as production reads it.
**Hypothesis.** The verdicts of iterations 5 to 8 hold walk-forward: rule 5 above equal weights; K-medoid and N4 about
T; ERC (read on all past years, mixed regimes) at or above rule 5 (its condition from iteration 8).
**Test (fixed before the numbers).** For k = 8 to 31: every rule input read on windows 1..k (boxes, box t,
correlations, bets, covariances), the weights fixed, window k+1 run. The out-of-sample series is windows 9 to 32
joined (about 8 years). Rules: T (today's, brief order), K-medoid, N4, EQ (T's books at equal weights), IV and ERC
(T's books), and 20 random orders of rule 4 for T's spread. Judged: the yearly return at a 20 % fall on windows 9-32,
on 9-18 and on 19-32; windows won against T; Sharpe.
**Expected outcomes:** O10a the verdicts hold (rule 5 > EQ; K-medoid, N4 inside T's random spread; IV/ERC within
noise or below); O10b ERC above T and above T's random spread, windows clearly above half: then ERC's condition is met
and it is proposed; O10c something else.
**Numbers** (`iter10_walk_forward.py`, `iter10_output.txt`; 24 steps, 99 to 118 books admitted, T 17 to 27 books;
yearly at a 20 % fall on the out-of-sample windows; windows won against T):
| Rule | 9-32 (8 years) | 9-18 | 19-32 | Sharpe 9-32 | won vs T: 9-32 / 9-18 / 19-32 |
|---|---|---|---|---|---|
| T (rule 4 brief order, rule 5) | +50.2 % (35th pct of random orders) | +143.1 % (85th) | +22.6 % (45th) | 1.68 | |
| rule 4's 20 random orders, 10 / 50 / 90 % | +43.9 / +50.7 / +62.3 % | +103.3 / +119.9 / +155.6 % | +19.0 / +22.8 / +28.8 % | | |
| EQ (T's books) | +41.3 % | +129.1 % | +22.7 % | 1.58 | 14 / 3 of 10 / 12 of 14 |
| **IV (T's books)** | **+52.1 %** | **+186.8 %** | **+32.8 %** | **1.79** | 16 of 24 / **9 of 10 / 13 of 14** |
| ERC (T's books) | +50.7 % | +144.9 % | +32.2 % | 1.84 | 12 / 5 / 8 |
| N4 (no rule 4) | +38.1 % (5th pct) | +64.8 % (0th) | +22.7 % (50th) | 1.43 | 8 / 1 / 6 |
| K-medoid | +46.1 % (15th) | +86.8 % (**0th**) | +24.6 % (60th) | 1.63 | 7 / 2 / 6 |
**Reading.**
- **Rule 5 against equal weights holds walk-forward** (+50.2 % against +41.3 %; on 2022-2026 equal).
- **Keeping one strategy per related set carries walk-forward:** N4 is at the 5th percentile of rule 4's orders (0th on
  9-18). Rule 4's purpose (one bet, one place) is justified when the rule is rebuilt on fewer years; the halves hid it.
- **K-medoid fails on 9-18 (0th percentile).** Its choice, "the member most correlated with the others", has a reason
  I had not seen: the member most like all the others is the one most like **the market** (the long in the market
  most days correlates with every long). It picks the most exposed version of each bet. To check (next), but K-medoid
  is withdrawn as the order-free replacement.
- **IV is above T on both sub-periods walk-forward** (9 of 10 and 13 of 14 windows; Sharpe 1.79 against 1.68), the
  production-like test, after winning 2 of the 4 splits and losing 2. ERC: higher Sharpe, the same return at the fall.
  One walk-forward path is one draw of the set: to be paired over the orders before any reading (next).
**Step back.** The walk-forward test is the one that reads "years not used to choose" as production does: from now on
it is the main test, the four splits the robustness check. Next: IV, ERC and EQ paired against rule 5 over 21
walk-forward paths (brief + 20 random orders); the medoid's exposure; K-split walk-forward.

## Iteration 11 (00:46 UTC): walk-forward, paired over 21 paths; the medoid's exposure; K-split
**The need, re-read.** A higher yearly return at the accepted fall on years not used to choose.
**Step back.** Iteration 10's IV gain is one path (brief order at every step). Words: *which weights* (IV, ERC, EQ
against rule 5), *which strategies* (the order-free bet).
**Hypotheses.** H11a: if IV is a better rule, it beats rule 5 on most of 21 walk-forward paths (brief + 20 random
orders at every step), on 9-32 and on both sub-periods. H11b: the medoid is the most market-exposed member of its bet
(its days in a position above its bet's median). H11c: K-split (every member of a bet at an equal share) avoids the
medoid's bias and stays inside rule 4's walk-forward spread.
**Expected outcomes:** O11a IV above rule 5 in >= 15 of 21 paths on 9-32 and on each sub-period: proposed as rule 5's
replacement, with its business reason; O11b IV above on one sub-period only: a tilt again; O11c below. For the bets:
O11d K-split inside the spread on both sub-periods: the order-free replacement; O11e below: rule 4's order stays, with
an order-free tie-break still to find.
**Numbers** (`iter11_wf_paired.py`, `iter11_output.txt`; 21 walk-forward paths; each weighting against rule 5 on the
same books at every step; paths above R5 at a 20 % fall / mean difference / Sharpe above / windows won pooled):
| Out-of-sample span | R5 paths 10 / 50 / 90 % | EQ | IV | ERC | K-split (percentile among R5 paths) |
|---|---|---|---|---|---|
| **9-32, one scale (8 years: the live reading)** | +44.0 / +50.5 / +62.0 % | 0 / -12.0 / 0 / 43 % | **1 / -7.2** / 20 / 54 % | **3 / -7.7** / 21 / 43 % | +51.2 % (57th) |
| 9-18 alone | +103.5 / +120.2 / +155.3 % | 0 / -20.1 / 0 / 31 % | 21 / +36.7 / 14 / 76 % | 18 / +17.1 / 21 / 70 % | +98.5 % (5th) |
| 19-32 alone | +19.2 / +22.7 / +28.4 % | 5 / -1.6 / 6 / 60 % | 20 / +5.6 / 21 / 71 % | 20 / +5.0 / 21 / 53 % | +25.4 % (62nd) |
The medoid: in 234 bets of 3 or more over the 24 steps, above its bet's median days in a position in 91 (39 %); mean
0.319 against 0.355. **H11b is false: iteration 10's explanation of K-medoid's failure was wrong** (corrected here).
**Reading.**
- **O11c on the live reading: rule 5 beats IV, ERC and EQ walk-forward over 8 years at the accepted fall, in 20, 18
  and 21 of 21 paths.** IV and ERC are better on each sub-period and on the Sharpe (20 and 21 of 21 paths), and worse
  over the whole span at one scale.
- **Correction, checked after writing** (`check11_fall_dates.py`, brief path): I first wrote that their worst fall
  straddles windows 18-19. **False:** the worst fall of R5, IV and ERC over 9-32 is the same stretch, 2025-05/07 to
  2026-02-02 (windows 29 to 31). What differs is the rest: at one scale, set by that 2025-26 fall, **rule 5 earns more
  in 2018-2021 per unit of that fall**; each sub-period read alone gets its own scale and hides it. So rule 5's edge on
  the live reading comes from its higher return in the rising years (its generalist longs), not from a shallower fall;
  whether that lasts (the market's drift) or belongs to the period, these records cannot tell. On a measure that does
  not depend on one fall (the Sharpe) IV and ERC are higher. The operator's measure, read as live reads it, keeps
  rule 5; the "concentration limit per market state" I first wrote as its reason is not shown by these numbers and is
  withdrawn.
- **K-split: 57th percentile over 9-32, 5th on 9-18.** No order-free structure tried keeps rule 4's result early
  (N4 5th, K-medoid 15th, K-split 57th on 9-32; all at the bottom on 9-18). One difference is structural: rule 4's
  greedy pass yields an **independent set** (no two held strategies related); one representative per complete-linkage
  cluster does not (two clusters' members can be related), and N4 and K-split hold every copy.
**Step back.** Today's rules 2, 4 (its purpose: an independent set of bets) and 5 are now justified on the live-like
test. What is left of the operator's objection is the order of rule 4. The standard order-free way to choose an
independent set with a reason is the **minimum-degree greedy** (a textbook heuristic for the largest independent
set): take first the strategy related to the fewest others, so that as many distinct bets as possible enter. Next.

## Iteration 12 (01:00 UTC): the order of rule 4, replaced by the minimum-degree rule
**The need, re-read.** A higher yearly return at the accepted fall on years not used to choose.
**Step back.** Rules 2, 4 and 5 are justified walk-forward; rule 4's result must be an independent set (no two held
strategies related: N4 and the cluster representatives lost early). Only its order (the time each was found) is left
without a reason. Word: *which strategies*, which one of a related set.
**Hypothesis (business reason).** Of several strategies that are the same bet, the portfolio should keep the one that
leaves room for the most other bets: take first the strategy related to the fewest others (its degree in the graph of
rule 4's relations), so that the held set holds as many distinct bets as possible. This is the **minimum-degree
greedy**, the textbook heuristic for the largest independent set: deterministic, order-free (the degree is a property
of the pool, not of the history), and it reads no result. A tie (same degree) goes to the lower sum of its
correlations with its related strategies (less like the others), then the key.
**Control (fixed before):** the maximum-degree greedy (the most connected first): if degree matters, the two should
bracket the random orders.
**Test.** Walk-forward (k = 8..31; 9-32 at one scale, 9-18, 19-32), placed among rule 4's 21 paths (brief + 20 random);
and the four splits, placed among rule 4's 101 orders. Rule 5 on the set; inputs on the estimation windows.
**Expected outcomes:** O12a the minimum-degree rule at or above the median of rule 4's orders on the walk-forward and
on most splits, with more books held: the order-free replacement of brief order, with a reason; O12b inside the
spread but below the median: free of the timeline at a small, unmeasurable cost (the same reading as brief order);
O12c at the bottom: degree is the wrong reason.
**Numbers** (`iter12_min_degree.py`, `iter12_output.txt`; percentile among rule 4's orders, yearly at a 20 % fall):
| Test | rule 4's orders 10 / 50 / 90 % | brief | **min-degree** | max-degree (control) |
|---|---|---|---|---|
| walk-forward 9-32, one scale | +44.0 / +50.5 / +62.0 % | +50.2 % (35th) | **+52.1 % (57th)**, Sharpe 1.67 | +42.1 % (5th) |
| walk-forward 9-18 | +103.5 / +120.2 / +155.3 % | +143.1 % | +135.8 % (71st) | +150.5 % (86th) |
| walk-forward 19-32 | +19.2 / +22.7 / +28.4 % | +22.6 % | +24.2 % (62nd) | +15.5 % (5th) |
| books held, mean over the 24 steps | 21.3 | | **23.8** | 18.9 |
| split 1-18 → 19-32 | +18.5 / +23.0 / +28.8 % | | +26.0 % (75th) | +22.3 % (43rd) |
| split 19-32 → 1-18 | +57.1 / +70.7 / +90.7 % | | +69.8 % (46th) | +62.2 % (22nd) |
| split odd → even | +28.7 / +35.1 / +41.1 % | | +33.1 % (36th) | +39.4 % (83rd) |
| split even → odd | +55.3 / +64.4 / +76.5 % | | +63.9 % (48th) | +61.6 % (34th) |
The relation graph is dense: on the splits a strategy is related to 50 to 60 of the 110 to 118 admitted on average.
**Reading: O12b, at the edge of O12a.** The minimum-degree order sits in the middle of rule 4's orders everywhere
(36th to 75th percentile; above the median on the three walk-forward readings, 57th on the live reading) and holds
more strategies (23.8 against 21.3: the distinct bets it was built to keep). It does not beat today's rules beyond
the noise of an order; it **removes the timeline at no measurable cost, with a reason and a standard mechanism**. The
control (most connected first) is at the 5th percentile on the live reading: the degree is not neutral, and taking the
least connected first is the right side of it.
**Step back.** The rule set is now: rule 2 (pays alone; real on the portfolio coins; not shown to lose in a box), rule
4 as an independent set taken in minimum-degree order, rule 5. Each has been through the live-like test except two
parts measured only on the splits: "pays alone" and the box exclusion; and rule 4's provisional bar (0.6, "to be
confirmed": topic of the card) has never been read out of sample. Next: those three, walk-forward, with the
minimum-degree order (no order to draw).

## Iteration 13 (01:01 UTC): pays alone, the box exclusion and rule 4's bar, walk-forward
**The need, re-read.** A higher yearly return at the accepted fall on years not used to choose.
**Step back.** Three parts of the rule set have no live-like reading: "pays alone" and the box exclusion (four splits
only), rule 4's bar 0.6 (provisional since 2026-12-01, "to be confirmed"; 0.5 the fallback). With the minimum-degree
order there is no order to draw: one path each.
**Hypotheses.** "Pays alone" carries walk-forward (as on the four splits: evidence of earning); the box exclusion
costs nothing; rule 4's bar: I do not know (0.6 was read in sample on the whole period; 0.5 gave fewer weak windows).
**Variants (fixed before):** MD (rule 2, rule 4 at 0.6 in minimum-degree order, rule 5); MD-W (pool paying +
confirmed); MD-NB (no box exclusion); MD-0.5 and MD-0.7 (rule 4's bar).
**Expected outcomes:** O13a MD above MD-W and MD-NB at or about it: today's rule 2 confirmed live-like; O13b MD-W
above: "pays alone" to be reopened; for the bar: whichever is best is reported, not chosen (a number read on results,
the card's rule), and the bar stays the operator's decision.
**Numbers** (`iter13_wf_parts.py`, `iter13_output.txt`; one path each (no order); yearly at a 20 % fall; windows won
against MD; first run killed for lack of memory (the per-window caches grew), rerun with the caches cleared per step):
| Variant | Held / admitted (mean) | 9-32, one scale | Sharpe 9-32 | won vs MD 9-32 | 9-18 | 19-32 |
|---|---|---|---|---|---|---|
| MD (rule 2, rule 4 at 0.6 minimum-degree, rule 5) | 23.8 / 115.7 | +52.1 % | 1.67 | | +135.8 % | +24.2 % |
| **MD-W: wider pool (paying + confirmed)** | 36.8 / 204.2 | **+62.0 %** | 1.79 | **16 of 24** | +143.4 % (7 of 10) | +30.2 % (9 of 14) |
| MD-NB: no box exclusion | 24.5 / 118.0 | +47.4 % | 1.63 | 8 of 24 | +98.1 % (2 of 10) | +22.4 % (5 of 14) |
| **MD-0.5: rule 4's bar 0.5** | 20.7 / 115.7 | **+62.4 %** | 1.74 | **18 of 24** | +132.5 % (5 of 10) | +27.3 % (10 of 14) |
| MD-0.7 | 32.9 / 115.7 | +47.3 % | 1.65 | 8 of 24 | +117.8 % (2 of 10) | +23.6 % (6 of 14) |
**Reading (provisional until the robustness check).**
- **The box exclusion carries walk-forward** (without it -4.7 points, 8 of 24): justified.
- **Rule 4's bar: 0.5 above 0.6, 0.7 below** (a monotone picture: the stricter the bar for "the same bet", the fewer
  and more distinct the held strategies, the higher the return at the accepted fall: 0.5 +62.4 %, 0.6 +52.1 %, 0.7
  +47.3 %). The card fixed 0.5 before any portfolio was built; 0.6 was read in sample and is provisional with the
  condition "if it does not hold [out of sample], 0.5 stays". This is the first out-of-sample reading of that
  condition, and it says 0.5.
- **The wider pool is above walk-forward** (+9.9 points, 16 of 24 windows, both sub-periods), against iteration 7
  (order-free structures on the splits: P at or above Wd in 9 of 12). The two disagree; the structure differs
  (iteration 7 had no independent set). Not a finding until the four splits agree.
**Step back.** Two candidates, each with a reason written before the numbers: the bar 0.5 (the card's own fallback)
and the wider pool (topic 74's objection to "pays alone"). Picking the best of five variants on one walk-forward path
would be a choice read on results; the robustness test is the four splits, where neither was chosen. Next.

## Iteration 14 (01:20 UTC): robustness of the two candidates (bar 0.5; the wider pool)
**The need, re-read.** A higher yearly return at the accepted fall on years not used to choose.
**Step back.** Iteration 13 found two candidates on one walk-forward path. Word: *years not used to choose*: a
candidate must also hold where it was not found.
**Hypotheses.** H14a, bar 0.5: two strategies explaining 25 % or more of each other's moves on their shared days
(|correlation| >= 0.5) are already one bet; at 0.6 pairs between 0.5 and 0.6 count as two bets, so the portfolio holds
the same bet twice and believes it is diversified. Expected: 0.5 at or above 0.6 on most of the four splits, and on
most of the 21 walk-forward paths paired by order (the same order, only the bar changes: the bar's effect alone).
H14b, wider pool: expected to disagree between tests (iteration 7 against 13); if it holds on most splits too, "pays
alone" is reopened.
**Test (fixed before).** (A) Four splits, order-free (minimum-degree): MD, MD-W, MD-0.5, MD-W-0.5, MD-0.7; at a 20 %
fall on the windows judged, windows won against MD. (B) Walk-forward, 21 paths (brief + 20 random orders at every
step, the same as iteration 11), rule 4 at 0.5 against 0.6 on the same order. (C) Walk-forward MD-W-0.5.
**Expected outcomes:** O14a 0.5 above 0.6 on at least 3 of 4 splits and on >= 15 of 21 paths (9-32, one scale): the
condition of the card is met, the bar returns to 0.5; O14b mixed: 0.6 stays provisional, the reading noted; O14c the
wider pool above MD on >= 3 of 4 splits: "pays alone" reopened for the operator; else it stays.
**Numbers.** (A) Four splits, minimum-degree order (`iter14_A_output.txt`; yearly at a 20 % fall on the windows judged
/ Sharpe / books; windows won against MD):
| Split | MD | **MD-W (wider pool)** | MD-0.5 | MD-W-0.5 | MD-0.7 |
|---|---|---|---|---|---|
| 1-18 → 19-32 | +26.0 % / 1.09 / 21 | **+29.1 % / 1.14 / 36; 8 of 14** | +21.0 % / 1.08 / 19; 5 of 14 | +25.9 % / 1.21; 8 of 14 | +24.6 %; 6 of 14 |
| 19-32 → 1-18 | +69.8 % / 2.41 / 22 | **+69.9 % / 2.53 / 35; 10 of 18** | +67.3 % / 2.37; 11 of 18 | +82.6 % / 2.48; 13 of 18 | +69.5 %; 7 of 18 |
| odd → even | +33.1 % / 1.72 / 19 | **+38.2 % / 1.85 / 32; 9 of 16** | +40.4 % / 1.83; 12 of 16 | +29.9 % / 1.79; 6 of 16 | +33.4 %; 9 of 16 |
| even → odd | +63.9 % / 1.76 / 24 | **+71.3 % / 1.89 / 33; 9 of 16** | +45.9 % / 1.70; 6 of 16 | +69.8 % / 1.90; 11 of 16 | +68.0 %; 10 of 16 |
(B) Walk-forward, rule 4 at 0.5 against 0.6 on the same order, 21 paths (`iter14_B_output.txt`): 9-32 one scale, 0.5
above in **11 of 21** paths, mean -2.0 points, windows 258 of 504 (51 %); 9-18 15 of 21; 19-32 11 of 21.
**Reading.**
- **The bar: O14b.** 0.5 is above 0.6 on 1 of 4 splits and on 11 of 21 paired paths: **out of sample the two bars
  cannot be told apart.** Iteration 13's +10 points was one path. The card's condition ("0.6 provisional; if it does
  not hold, 0.5") has its first out-of-sample reading: neither holds better; nothing to change.
- **The wider pool: O14c holds.** With the held set an independent set (minimum-degree), the pool of every strategy
  real on the portfolio coins (paying alone or not) is above "pays alone" on all four splits at a 20 % fall (+0.1 to
  +7.4 points), on all four in Sharpe, on all four in windows (8 of 14 to 10 of 18), and walk-forward (+9.9 points,
  16 of 24, both sub-periods). It also agrees with iteration 6 (rule 4's random orders: above in 65 and 75 of 101
  orders). It disagrees only with iteration 7, whose structures held every copy of a bet (N4, K-split) or
  representatives that can be related (K-medoid): there the extra strategies diluted their boxes.
**Business reason (topic 74's objection, now measured):** a strategy proven real on the coins the portfolio trades
(step 5 on its common record) and not shown to lose where it is placed adds **a distinct bet**; whether it earns
enough **alone** (step 6) is a question for a portfolio of one. A portfolio gains from a member with a small positive
edge that is not the same bet as the others (the standard diversification argument); "pays alone" refused such
members by design. The gain needs rule 4: without one strategy per bet the extra members are copies that crowd their
boxes (iteration 7).
**Step back.** A candidate that beats today's rules on years not used to choose, on every test of the night that
keeps one strategy per bet. Before calling it: the same comparison with rule 4's **random orders** walk-forward (is
the gain the pool's, or the minimum-degree order's?), and the candidate against **today's rules exactly** (brief order,
paying pool) on the live-like reading. Next.
(C) Walk-forward MD-W-0.5 (`iter14_C_output.txt`): 9-32 +63.0 % (Sharpe 1.80), 9-18 +123.9 %, 19-32 +32.3 %: the same
as MD-W at 0.6 (+62.0 %): the bar changes nothing here either.

## Iteration 15 (01:35 UTC): the candidate against today's rules exactly, and the pool's gain under random orders
**The need, re-read.** A higher yearly return at the accepted fall on years not used to choose.
**Step back.** The candidate (call it **C1**): rule 2 without "pays alone" (every strategy step 5 confirmed on its
common record and not shown to lose in a box), rule 4 as an independent set in minimum-degree order (bar 0.6), rule 5.
Two questions before proposing it: is its gain the pool's or the order's, and does it beat **today's rules exactly**
(brief order, paying pool) on the live-like reading?
**Hypotheses.** H15a: with rule 4's random orders, the wider pool is above the paying pool on most walk-forward paths
(the gain is the pool's, whatever the order). H15b: C1 beats today's rules walk-forward on 9-32 at one scale, in most
windows, above the 90th percentile of today's random orders, and on both sub-periods.
**Test (fixed before).** Walk-forward, 21 paths each: pool W with rule 4's random orders against pool P with rule 4's
random orders (iteration 11's paths); C1 against T (brief) and against T's 21 paths.
**Expected outcomes:** O15a both hold: C1 proposed; O15b H15a fails (the gain needs the minimum-degree order): C1
proposed as one rule (pool and order together), with that dependence stated; O15c H15b fails: no proposal, the
reading recorded.
**Numbers** (`iter15_candidate.py`, `iter15_output.txt`, `iter15_wf_daily_T_C1.csv.gz`; walk-forward, yearly at a 20 %
fall; 21 paths of rule 4's orders for each pool):
| Span | T today (brief) | T's 21 paths 10 / 50 / 90 % | W pool, rule 4's orders 10 / 50 / 90 % | W above P (same path) | **C1** | C1's percentile among T's paths | C1 windows won vs T (luck) | Sharpe T / C1 | worst fall (unscaled) T / C1 |
|---|---|---|---|---|---|---|---|---|---|
| 9-32, one scale | +50.2 % | +44.0 / +50.5 / +62.0 % | +39.1 / +46.8 / +53.7 % | 6 of 21; windows 44 % | **+62.0 %** | 86th | **18 of 24 (1.1 %)** | 1.68 / 1.79 | 8.6 % / 6.4 % |
| 9-18 | +143.1 % | +103.5 / +120.2 / +155.3 % | +104.9 / +121.7 / +148.3 % | 11 of 21 | +143.4 % | 86th | 5 of 10 | 2.42 / 2.35 | 6.6 % / 5.7 % |
| 19-32 | +22.6 % | +19.2 / +22.7 / +28.4 % | +16.2 / +22.2 / +25.6 % | 9 of 21 | +30.2 % | 90th | 10 of 14 (9 %) | 1.01 / 1.25 | 8.6 % / 6.4 % |
C1 held 36.8 strategies on average over the 24 steps.
**Reading: O15b.**
- **H15a fails: the wider pool alone does not carry.** With rule 4's random orders it is below the paying pool on 15
  of 21 paths. Its gain exists only with the minimum-degree order: the two are one rule.
- **H15b holds in part:** C1 beats today's rules walk-forward over 8 years at one scale by +11.8 points, in 18 of 24
  windows (luck 1.1 %), with a smaller worst fall (6.4 % against 8.6 % before scaling) and a higher Sharpe; on 2022-26
  by +7.6 points (10 of 14, luck 9 %); on 2018-2021 equal. Against the spread of today's random orders it is at the
  86th to 90th percentile: above, not beyond it.
**Why the two go together (the mechanism, to be checked next):** with random orders, a bet's place often goes to a
strategy that does not pay alone (the wider pool has more of them), a weak version of the bet; with the minimum-degree
order, the strategies that enter are those related to the fewest others, so the extra strategies of the wider pool
enter mostly as **new bets** (C1 holds 36.8 strategies against about 21) rather than as substitutes for paying ones.
**Step back.** C1 is the night's first rule that beats today's out of sample with a reason. Before proposing it: (1)
its standing against today's 101 orders on the four splits (the night plan's bar: most windows, luck <= 5 %, return
at the fall above), (2) the mechanism (how many new bets, of which kind), (3) what it would hold today.

## Iteration 16 (01:42 UTC): C1 on the four splits against today's orders; the mechanism; what it would hold today
**The need, re-read.** A higher yearly return at the accepted fall on years not used to choose.
**Step back.** C1 beats today's rules walk-forward. Word: *years not used to choose*, on the splits too, against
today's rules exactly and against their spread; and *which strategies*: what C1 adds.
**Hypotheses.** H16a: on each split C1 is above the median of today's 101 orders and beats today's brief order in most
windows. H16b (mechanism): most of C1's extra strategies are new bets (unrelated, on the estimation windows, to every
strategy today's rules hold), and many of them do not pay alone.
**Expected outcomes:** O16a H16a on 4 of 4 splits (with iteration 15: proposed); O16b on 3 of 4: proposed with that
split named as its risk; O16c on 2 or fewer: not proposed.
**Numbers** (`iter16_splits.py`, `iter16_output.txt`; yearly at a 20 % fall on the windows judged):
| Split | today brief | today's 100 orders 10 / 50 / 90 % | **C1** | percentile | windows won vs today brief (luck) | vs the 100 orders, pooled | Sharpe today / C1 | books today / C1 (paying / only confirmed) | C1's new bets (only confirmed) |
|---|---|---|---|---|---|---|---|---|---|
| 1-18 → 19-32 | +21.0 % | +18.5 / +23.0 / +28.8 % | **+29.1 %** | 90th | **10 of 14 (9 %)** | 941 of 1,400 (67 %) | 1.03 / 1.14 | 19 / 36 (20 / 16) | 22 (10) |
| 19-32 → 1-18 | +87.1 % | +57.1 / +70.7 / +90.7 % | +69.9 % | 47th | 7 of 18 (88 %) | 863 of 1,800 (48 %) | 2.33 / 2.53 | 18 / 35 (22 / 13) | 17 (8) |
| odd → even | +38.1 % | +28.7 / +35.1 / +41.1 % | +38.2 % | 75th | 8 of 16 | 957 of 1,600 (60 %) | 1.72 / 1.85 | 15 / 32 (16 / 16) | 19 (10) |
| even → odd | +54.5 % | +55.3 / +64.4 / +76.5 % | +71.3 % | 75th | **13 of 16 (1.1 %)** | 925 of 1,600 (58 %) | 1.67 / 1.89 | 22 / 33 (22 / 11) | 19 (4) |
**What C1 would hold if built today** (all 32 windows, as a version is built; `iter16_c1_today.py`,
`iter16_c1_today_books.csv`): 32 strategies (18 paying alone, 14 only confirmed; 17 long, 13 both sides, 2 short), 11
of v24's 18 among them; the choppy-agitated-long place goes to 076-02.b1 (0.25) instead of 077-01.b1 (topic 74: refused
by brief order). Of topic 74's premise-test strategies, 6 are held (031-01.g1.g1.g2, 076-02.b1, 031-01.g1.d1, 017-01.g2,
one 011-01.b2, 026-03.d3), 9 admitted but related to a held one, 9 not admitted. In sample (descriptive only): +59.2 %
at a 20 % fall against v24's +54.8 %, Sharpe 2.09 against 1.94, worst fall 8.0 % against 8.6 %.
**Reading: O16b.** C1 is above the median of today's orders on 3 of 4 splits (75th to 90th) and at it on the fourth
(19-32 → 1-18, where today's brief order is itself at its 89th percentile); its Sharpe is higher on all four; against
the 100 orders it wins 58 to 67 % of the windows on three splits, 48 % on the fourth. **H16b holds:** about half of C1's
strategies are new bets (17 to 22 unrelated to every strategy today's rules hold), and of those 4 to 10 do not pay
alone. The mechanism is what the business reason said: more distinct bets.
**Against the night plan's bar** ("beats today's on windows 19-32 chosen on 1-18: most windows, luck <= 5 %, return
at the fall above"): return above (+29.1 % against +21.0 %), most windows (10 of 14), **luck 9 %, above the 5 % bar**.
On the live-like test (walk-forward 2018-2026, one scale): 18 of 24 windows, luck 1.1 %. Met on the main test, not
quite on the split the plan named.
**Step back.** C1 is a candidate with a reason, a standard mechanism and out-of-sample support, with one split at the
median. Its risks to measure before proposing: (1) is the gain the degree's or the tie-break's (strength, key)?
(2) how much of its result rests on a few strategies? (3) the number of distinct bets the pool holds (the ceiling).

## Iteration 17 (01:43 UTC): C1's risks — the degree or the tie-break; concentration; the pool's ceiling
**The need, re-read.** A higher yearly return at the accepted fall on years not used to choose.
**Step back.** C1's reason is "the fewest relations first". Its order has two tie-breaks (the sum of correlations,
then the key); degrees tie often among strategies with few relations. If the gain came from the tie-breaks, the reason
would be wrong.
**Hypotheses.** H17a: minimum-degree with **random** tie-breaks (20 paths, walk-forward, the wider pool) stays above
today's rules on most paths (the degree carries the gain). H17b: C1's out-of-sample result does not rest on 3
strategies (top 3 under half of the sum of contributions). H17c: the pool holds far more strategies than independent
bets (participation ratio of the correlation matrix), and C1 holds more independent bets than today's rules.
**Expected outcomes:** O17a H17a on >= 15 of 20 paths above today's brief order on 9-32: the reason stands; O17b
fewer: the result is partly the tie-break, C1's gain is to be stated as an upper end.
**Numbers.** (a) Minimum-degree with random tie-breaks, 20 walk-forward paths, wider pool (`iter17_ties.py`,
`iter17_ties_output.txt`): 9-32 at one scale **+60.4 / +64.0 / +66.9 %** (10 / 50 / 90 %) against today's +50.2 %:
**above on 20 of 20 paths**, windows 353 of 480 (74 %); 19-32: 20 of 20 above (+29.7 / +31.9 / +33.5 % against
+22.6 %), windows 70 %; 9-18: 6 of 20 above (+128.7 / +138.5 / +146.7 % against +143.1 %, today's brief order there at
its 85th percentile), windows 44 %. C1's own tie-break (+62.0 %) sits in the lower half of these paths.
(b, c) The ceiling and the concentration (`iter17_ceiling.py`, `iter17_ceiling_output.txt`):
| | strategies | independent bets (participation ratio of the correlation matrix of their daily series) |
|---|---|---|
| admitted, wider pool (windows 1-31) | 207 | 4.9 |
| admitted, paying only | 117 | 3.5 |
| today's rules hold | 18 | 10.5 |
| C1 holds | 34 | 13.3 |
(windows 1-18: 4.7, 3.5, 10.8 with 19, 14.4 with 36; each strategy is related to 61 others on average, at most 124.)
C1 walk-forward 9-32: 77 strategies held at some step; the top 3 carry 14 % of the sum of contributions, the top 10
36 %; 5 strategies contributed below 0 (the worst 028-04). The contributions are approximate: each is a strategy's
mean over its own coins times its weight, and their sum (1.61) exceeds the portfolio's (1.29) because rule 6 averages
over every portfolio coin of the day and some strategies do not cover all coins every day.
**Reading.** **O17a: the reason stands.** The gain is the degree's, not the tie-break's: every random tie-break beats
today's rules over 2018-2026 and on 2022-2026; C1's own tie-break is a modest draw among them. **The result does not
rest on a few strategies** (top 3: 14 %). **The ceiling:** 200 strategies hold about 5 independent bets when the market's
common move is counted (the first eigenvalue dominates: most strategies are long the same coins at times); one per bet,
today's 18 hold 10.5, C1's 34 hold 13.3: **C1 holds about 27 % more independent bets**, which is the mechanism.
**Step back.** Two practical risks remain unmeasured: (1) **churn**: brief order only adds (a held strategy stays);
an order-free rule recomputes the degrees at every version, so held strategies may come and go from one version to the
next; (2) the span: the walk-forward starts at window 9; does C1's lead depend on where it starts? Next.

## Iteration 18 (01:55 UTC): churn and span
**Hypotheses (written with the script, before its numbers).** H18a: C1 keeps fewer of its strategies from one
walk-forward step to the next than today's rules (brief order only adds), by an amount that matters to live operation.
H18b: C1's lead does not depend on where the walk-forward starts.
**Numbers** (`iter18_churn.py`, `iter18_output.txt`):
| | today's rules | C1 |
|---|---|---|
| share of held strategies kept from one step to the next, mean / lowest | 95.6 % / 84.6 % | **85.0 % / 75.0 %** |
| share of the money moved per step, mean / highest | 9.5 % / 24.8 % | **18.3 % / 31.9 %** |
| strategies ever held over the 24 steps | 30 | 77 |
| C1 against today, by start of the out-of-sample span (one scale): 9-32 | +50.2 % | +62.0 %, 18 of 24 (luck 1.1 %) |
| 13-32 | +50.3 % | +62.7 %, 15 of 20 (2.1 %) |
| 17-32 | +26.3 % | +32.8 %, 11 of 16 (10.5 %) |
| 21-32 | +22.5 % | +30.3 %, 9 of 12 (7.3 %) |
| 25-32 | +15.8 % | +29.8 %, 6 of 8 (14.5 %) |
**Reading.** H18b holds: C1 leads from every start (+6.5 to +14.0 points). **H18a holds: C1 churns about twice as
much** (15 % of its strategies change per step against 4 %; 18 % of the money moves against 10 %). In the records
this costs nothing extra (every window of the backtest starts flat and ends with a forced close, so a strategy dropped
at a window's end costs what any window end costs); in live it means each new version replaces about one strategy in
seven: more operations, more strategies whose live record is short.
**Step back.** C1's last control on its own pool is missing: the maximum-degree order on the wider pool (iteration 12
ran it on the paying pool only). If degree is the reason, the most-connected-first order on the same pool must fall
well below. Next, with the record's summary.

## Iteration 19 (02:00 UTC): the control on C1's own pool
**Hypothesis (from iteration 18's step back).** If the degree is the reason, the most-connected-first order on the
wider pool falls well below C1 and below today's rules. **Numbers** (`iter19_control.py`, `iter19_output.txt`;
walk-forward, one scale):
| | strategies held (mean) | 9-32 | 9-18 | 19-32 | Sharpe 9-32 |
|---|---|---|---|---|---|
| today's rules | 21.3 | +50.2 % | +143.1 % | +22.6 % | 1.68 |
| C1: wider pool, fewest relations first | 36.8 | **+62.0 %** | +143.4 % | +30.2 % | 1.79 |
| wider pool, most relations first | 26.1 | +40.3 % | +156.2 % | +16.9 % | 1.60 |
**Reading.** Held. On the same pool, the order by degree moves the result by 22 points over 2018-2026 and 13 points on
2022-2026, and the side that holds more distinct bets (fewest relations first) is the side that earns.

## Iteration 20 (02:06 UTC): rule 4 stated exactly — the largest set of strategies no two of which are the same bet
**The need, re-read.** A higher yearly return at the accepted fall on years not used to choose.
**Step back.** C1's reason is "as many distinct bets as possible"; the minimum-degree order is a heuristic for it. The
exact statement is the **largest independent set** of rule 4's relation graph, a standard problem solved exactly here
by integer programming (`mis.py`: maximise the number held, no two related; ties to the lower sum of correlations).
On windows 1-18 the heuristic already reaches the maximum (36 = 36, solved in 0.1 s).
**Hypothesis.** The exact rule gives the same size and about the same result as C1 (then the rule can be stated in one
clean sentence, with C1's evidence); if it differs, the evidence is C1's and the sentence must say "minimum-degree".
**Expected outcomes:** O20a the same size at every step and a result within C1's random tie-break spread (+60.4 to
+66.9 %): the exact statement is adopted as the rule's wording; O20b different: kept as a note.
**Numbers** (`iter20_mis.py`, `iter20_output.txt`; every step solved to optimality, 24 of 24 and 4 of 4):
| | held, mean | walk-forward 9-32 (one scale) | won vs today (luck) | 9-18 | 19-32 | split 1-18→19-32 | 19-32→1-18 | odd→even | even→odd |
|---|---|---|---|---|---|---|---|---|---|
| today's rules | 20.6 | +50.2 % | | +143.1 % | +22.6 % | +21.0 % | +87.1 % | +38.1 % | +54.5 % |
| C1 (minimum-degree order) | 36.8 | +62.0 % | 18 of 24 (1.1 %) | +143.4 % | +30.2 % | +29.1 % (10 of 14) | +69.9 % (7 of 18) | +38.2 % (8 of 16) | +71.3 % (13 of 16) |
| **C2: largest independent set (exact)** | 37.2 | **+65.9 %** | **18 of 24 (1.1 %)** | +143.6 % | +30.4 % | +30.3 % (10 of 14) | +78.3 % (7 of 18) | +38.1 % (6 of 16) | +70.3 % (13 of 16) |
C1 and C2 share 29.5 strategies on average; the minimum-degree order reaches the largest size at almost every step.
**Reading: O20a.** The exact statement gives the same size and a result inside C1's tie-break spread (+60.4 to
+66.9 %). **The rule can be stated in one sentence, with a standard mechanism and an exact solution: rule 4 holds the
largest set of admitted strategies no two of which are the same bet.** Called C2 from here.
**Step back.** C2's last practical risk: churn (iteration 18: C1 changes one strategy in seven per version). The
standard answer, with a business reason distinct from the timeline the operator refused: a strategy already held is
kept while it is admitted and unrelated to the others held (replacing it by the same bet gains nothing in expectation
and costs operations and its live record), and new bets are added. Running now (iteration 21), starting from C1's set
and from today's set (a migration path from v24).

## A check on the wider pool's identity (02:20 UTC) — it narrows the candidate
**What "the wider pool" really is.** Step 9 makes a common record only for candidates (`paying`); the 111 books of
kind `confirmed` that have one were made by hand for **A2's test** (2026-11-29, `A2_TEST_RUN.md`): every one of the 111
is in A2's list, **the confirmed books whose step 6 failed on the Calmar check alone** (`topics/57_review/a2/books.json`;
105 records made 2026-11-29, 6 remade 2026-12-05). So the population is defined by a rule, not chosen by a portfolio
result, and **the change measured tonight is narrower than "no pays alone": it is "pays alone, without step 6's
Calmar check"**. The ~180 confirmed books that fail another check of step 6 have no common record: untested.
**A2 was closed on 2026-11-29** (P3: +29.5 % against +47.9 % at a 20 % fall, in sample, with rule 3 and rule 4 in
brief order). Tonight's numbers agree with that closure under those rules (the wider pool with rule 4's random orders
is below the paying pool on 15 of 21 walk-forward paths, iteration 15) and show that it reverses when rule 4 keeps the
largest set of distinct bets (C2). The reopening of A2 under C2's rule 4 is the operator's decision.
**The business reason, made precise:** step 6's Calmar check is a strategy's return over **its own** worst fall: a
property of the strategy run as a whole portfolio. In a portfolio of distinct bets a member's own fall is diluted; what
the portfolio needs from a member is an edge (step 5 real; step 6's Sharpe and its margin over holding), not a small
fall alone. The other checks of step 6 stay.

## Iteration 21 (02:15 UTC, written before its numbers in iteration 20's step back): incumbency, against churn
**Hypothesis (business reason).** A strategy already held is kept while it is admitted and unrelated to the others
held: replacing it by another version of the same bet gains nothing in expectation (related strategies are
substitutes) and costs operations and its live record. This is a fact of the live portfolio, not of the order of
discovery the operator refused. New bets are added by the fewest relations. **Expected:** churn near today's level,
most of C1's gain kept. Two starts: from C1's own first set, and from **today's** set (a migration path from v24).
**Numbers** (`iter21_incumbency.py`, `iter21_output.txt`; walk-forward, one scale):
| | kept per step, mean / lowest | money moved per step, mean / highest | ever held | held, mean | 9-32 | won vs today (luck) | 9-18 | 19-32 (won, luck) | Sharpe 9-32 |
|---|---|---|---|---|---|---|---|---|---|
| today's rules | 95.6 % / 84.6 % | 9.5 % / 24.8 % | 30 | 20.6 | +50.2 % | | +143.1 % | +22.6 % | 1.68 |
| C1 (no incumbency) | 85.0 % / 75.0 % | 18.3 % / 31.9 % | 77 | 36.8 | +62.0 % | 18 of 24 (1.1 %) | +143.4 % | +30.2 % (10 of 14) | 1.79 |
| C1 with incumbency, from C1's set | 94.2 % / 86.4 % | 11.6 % / 32.3 % | 64 | 36.2 | +60.5 % | 20 of 24 (0.1 %) | +121.8 % (2 of 10) | +31.7 % (12 of 14, 0.6 %) | 1.76 |
| **C1 with incumbency, from today's set (migration)** | **94.7 % / 88.4 %** | **11.7 % / 32.7 %** | 63 | 35.5 | **+62.5 %** | **19 of 24 (0.3 %)** | +141.4 % (6 of 10) | **+32.9 % (11 of 14, 2.9 %)** | **1.82** |
**Reading: as expected.** Incumbency brings the churn back to today's level (95 % kept per step against 96 %) and
keeps the gain (+10 to +12 points over 2018-2026, 19 or 20 of 24 windows). **Started from today's own set, it is the
migration path:** v24's strategies stay while admitted and unrelated to each other; the new bets of the wider pool
are added by the fewest relations. It is the best-measured form of the night on 2022-2026 (+32.9 %, 11 of 14, luck
2.9 %: the night plan's bar, luck <= 5 %, met on windows 19-32).

## Iteration 22 (02:23 UTC): the weights under C2
**The need, re-read.** A higher yearly return at the accepted fall on years not used to choose.
**Step back.** Rule 5 beat the risk weightings on today's 18 to 21 strategies (iteration 11). C2 holds about 37
distinct bets; with more independent members, a weighting that reads their covariances has more to work with. Word:
*which weights*, on C2's set.
**Hypothesis.** Rule 5 still beats EQ, IV and ERC walk-forward at one scale on C2's set (the reason of iteration 11:
at one scale over 2018-2026 rule 5 earns more in the rising years per unit of the worst fall); IV and ERC keep a higher
Sharpe. **Expected:** O22a rule 5 first at a 20 % fall: C2 keeps rule 5; O22b a risk weighting above in most windows:
noted for the operator, not proposed (iteration 11's paired result stands against it on today's set).
**Numbers** (`iter22_c2_weights.py`, `iter22_output.txt`; walk-forward on C2's set; yearly at a 20 % fall, Sharpe,
windows won against rule 5):
| Weights on C2's set | 9-32, one scale | Sharpe 9-32 | won vs R5 | 9-18 | 19-32 |
|---|---|---|---|---|---|
| **rule 5** | **+65.9 %** | 1.78 | | +143.6 % | +30.4 % |
| equal | +48.2 % | 1.72 | 4 of 24 | +123.4 % (3 of 10) | +24.3 % (3 of 14) |
| inverse volatility | +50.5 % | 1.86 | 11 of 24 | +154.2 % (7 of 10) | +30.9 % (8 of 14) |
| ERC | +59.3 % | **2.03** | 11 of 24 | +222.7 % (9 of 10) | +35.2 % (8 of 14) |
**Reading: O22a, with the same pattern as iteration 11.** Rule 5 is first on the operator's measure over the whole
span (one scale); ERC has by far the highest Sharpe (2.03 against 1.78) and is above on each sub-period read alone,
and below over the whole: relative to its own worst fall (2025-26), it earns less in 2018-2021 than rule 5 does. With
more distinct bets ERC comes closer (-6.6 points against -7.7 on today's set). C2 keeps rule 5. **A note for the
operator, not a proposal:** the measure decides here; on Sharpe, C2 + ERC would be preferred; the return at a 20 % fall
over one span is one fall's verdict.

## Iteration 23 (02:34 UTC): C2 and rule 4's bar
**The need, re-read.** A higher yearly return at the accepted fall on years not used to choose.
**Step back.** C2 makes rule 4's graph the heart of the rule; the bar that draws the graph (0.6, provisional) could
now matter more than under brief order (where 0.5 and 0.6 could not be told apart, iteration 14).
**Hypothesis.** C2's gain over today's rules does not depend on the bar: at 0.5 and at 0.7 it stays above today's
(+50.2 %) walk-forward at one scale, in most windows. **Expected:** O23a both above: the bar stays the operator's
provisional 0.6 and C2 does not need it settled; O23b one below: the bar must be settled before C2.

**Numbers** (`iter23_c2_bar.py`, `iter23_output.txt`; walk-forward, one scale):
| C2 with rule 4's bar | held, mean | 9-32 | won vs today (luck) | 9-18 | 19-32 | Sharpe 9-32 |
|---|---|---|---|---|---|---|
| 0.5 | 28.9 | +63.9 % | 18 of 24 (1.1 %) | +167.6 % (8 of 10) | +27.6 % (10 of 14) | 1.78 |
| 0.6 (iteration 20) | 37.2 | +65.9 % | 18 of 24 (1.1 %) | +143.6 % | +30.4 % (10 of 14) | 1.78 |
| 0.7 | 52.4 | +48.6 % | 13 of 24 (42 %) | +104.0 % (2 of 10) | +23.9 % (8 of 14) | 1.61 |
| today's rules (0.6, brief order) | 20.6 | +50.2 % | | +143.1 % | +22.6 % | 1.68 |
**Reading: O23b, in one direction.** C2 holds at 0.5 and 0.6 and loses its gain at 0.7: with a looser bar, pairs
correlated 0.6 to 0.7 count as distinct bets, the "largest set of distinct bets" fills with near-copies (52 held), and
the gain disappears. **The bar can stay at the provisional 0.6 (or the card's 0.5), but must not be loosened under C2.**
That is a direct confirmation of the mechanism: the gain is in holding many bets **that are really distinct**.

## Iteration 24 (02:46 UTC): C3, the migration in its exact form
**The need, re-read.** A higher yearly return at the accepted fall on years not used to choose.
**Step back.** The best-measured form is the migration (iteration 21), built with the minimum-degree heuristic; C2
showed the exact statement (the largest independent set) is the clean one. **C3** states the migration exactly: rule 4
keeps the held strategies still admitted (if two became related, the largest unrelated subset of them), then adds the
largest set of admitted strategies unrelated to those kept and to each other; rule 5. One sentence: **"keep what is
held while it is admitted and distinct; add as many new distinct bets as possible"**.
**Hypothesis.** C3 equals iteration 21's migration within noise walk-forward (+62.5 %, 19 of 24), churn near today's;
on the four splits (today's set on the estimation windows as the held set, then the new bets added) it is at or above
today's on at least 3 of 4.
**Expected outcomes:** O24a both: C3 is the recommended form (it keeps today's strategies and adds distinct bets: the
smallest change to the live portfolio that carries the gain); O24b splits below on 2 or more: C2 (order-free) stays
the recommendation and C3 an option.

## Iteration 25 (02:50 UTC, run beside iteration 24): the boxes' role in "the same bet", under C2
**The need, re-read.** A higher yearly return at the accepted fall on years not used to choose.
**Step back.** C2 rests on rule 4's graph. Rule 4 measures "the same bet" on the days of the boxes two strategies
share (the market states where both trade). A lead of the brief: does placement by box add over a plain correlation?
**Hypothesis (business reason for the boxes).** Two strategies compete only where both trade; their correlation over
all days is diluted by the days either is flat (rare traders look unrelated to everything), so a plain correlation
calls fewer pairs related, holds more near-copies, and loses part of the gain (as the bar 0.7 did). **Variant (fixed
before):** C2 with "related" = |correlation| >= 0.6 of the two daily series over all days of the estimation windows (no
box), everything else equal. **Expected:** O25a below C2 (the boxes carry: rule 4's measure justified); O25b about C2
(the boxes add nothing to "the same bet"; the simpler measure would do).
**Numbers** (`iter25_plain_corr.py`, `iter25_output.txt`; walk-forward, one scale):
| "The same bet" read as | held, mean | relations per strategy | 9-32 | 9-18 | 19-32 | Sharpe 9-32 |
|---|---|---|---|---|---|---|
| rule 4's measure, days of the shared boxes (C2) | 37.2 | about 60 | **+65.9 %** | +143.6 % | +30.4 % | 1.78 |
| a plain correlation over all days | 41.3 | 44 | +49.2 % | +133.2 % | +25.2 % | 1.68 |
| today's rules | 20.6 | | +50.2 % | +143.1 % | +22.6 % | 1.68 |
**Reading: O25a — the boxes carry.** Read over all days, two strategies that trade the same market state look less
alike (the days either is flat dilute the correlation), fewer pairs are called the same bet, more near-copies are held
as distinct, and C2's gain disappears (as with the bar 0.7). **Rule 4's measure on the days of the shared boxes is
justified, and C2 needs it.** With rule 5 (iteration 5), this is the boxes' second measured role: they define where
two strategies compete (rule 4) and where money is capped (rule 5).

### Iteration 24's numbers and reading (C3)
(`iter24_c3.py`, `iter24_output.txt`.) **Walk-forward from today's set:** +64.7 % at a 20 % fall over 9-32 against
+50.2 % (18 of 24 windows, luck 1.1 %; Sharpe 1.79 against 1.68); 9-18 +148.3 % (5 of 10); 19-32 +30.5 % (10 of 14,
luck 9 %); kept per step 94.3 % (lowest 86.1 %), 35.2 held, 63 ever held. **Splits** (today's set on the estimation
windows kept, the largest set of new distinct bets added):
| Split | today | C3 | windows won (luck) | kept / added | Sharpe today / C3 |
|---|---|---|---|---|---|
| 1-18 → 19-32 | +21.0 % | +21.9 % | 9 of 14 (21 %) | 19 / 11 | 1.03 / 1.20 |
| 19-32 → 1-18 | +87.1 % | +74.9 % | 5 of 18 | 18 / 8 | 2.33 / 2.41 |
| odd → even | +38.1 % | +36.9 % | 8 of 16 | 15 / 10 | 1.72 / 1.81 |
| even → odd | +54.5 % | +58.9 % | 10 of 16 (23 %) | 22 / 4 | 1.67 / 1.74 |
**Reading: O24b.** Walk-forward, C3 equals C2 with today's churn. On the splits, one step of migration (today's set
kept whole, 4 to 11 bets added) raises the Sharpe on all four but the return at the fall on only two: keeping every
strategy brief order chose limits the new bets that fit. **C2 (order-free) stays the recommendation; C3 (or iteration
21's heuristic form) is the option that keeps churn at today's level**, at the price of a slower move to C2's set.

## Iteration 26 (02:56 UTC): C2's gain decomposed
**Hypothesis (from iteration 15).** Neither change carries alone: the largest independent set on the paying pool alone
is about today's. **Numbers** (`iter26_decompose.py`, `iter26_output.txt`; walk-forward, one scale):
| | held, mean | 9-32 | 9-18 | 19-32 | Sharpe 9-32 |
|---|---|---|---|---|---|
| today's rules | 20.6 | +50.2 % | +143.1 % | +22.6 % | 1.68 |
| A2's books added, rule 4's random orders (iteration 15) | | median +46.8 % | | | |
| largest independent set, paying pool alone | 24.3 | +48.0 % | +153.6 % | +23.5 % | 1.70 |
| **C2: both** | 37.2 | **+65.9 %** | +143.6 % | +30.4 % | 1.78 |
**Reading: as expected.** Each change alone is at today's level or below; together they add +15.7 points. The paying
pool has few distinct bets left to find (24 at most); A2's books bring new bets (C2 holds 37), but a random or
historical order lets them take the place of paying versions of bets already held; the largest-set rule lets them in
only as new bets. **One rule, two parts, inseparable.**

## Iteration 27 (03:10 UTC): without the step-6 lookahead
**The need, re-read.** A higher yearly return at the accepted fall on **years not used to choose**.
**Step back.** Every test tonight (and since 2026-12-04) reads the register's kind (step 6 on the book's own research
run) on the whole record. Checked now: the research records span 2018-2025 (169 of the 197 with a chart file) or
2016-2026: **the kind has seen most of the years judged**, for today's rules and for C2 alike. C2's pool is defined by
that verdict (paying, or failing the Calmar alone), so its gain could ride on it.
**Test (fixed before).** Step 6's five checks recomputed at every walk-forward step on what the step may read: each
book's **common record, windows 1..k** (its daily return, the mean over its coins of the day, on the days of the
regime its idea names; holding the same coins; Sharpe above 0, above holding, above 0 with any window left out,
Calmar above 0.75, trades at least 0.01 a day, a trade counted as each entry into a position). The pools: P_k (all
five pass) and W_k (all pass, or all but the Calmar), among the 259 books with a common record; step 5 on the common
record still whole. Four portfolios: P_k with brief order (the analog of today's rules), W_k with brief order, P_k
with the largest independent set, W_k with the largest independent set (the analog of C2).
**Expected outcomes:** O27a W_k + largest set first (beats P_k + brief order in most windows): C2's gain does not
depend on the kind's lookahead; O27b not first: C2's gain may ride on the verdict read on the years judged, and C2's
proof is weaker than stated. **Caveat of the analog:** step 6 is read on the 25 portfolio coins here, not on the
book's research coins (the decision of 2026-12-02 not to ask step 6 on the common record stands; this is a test of
lookahead only).
**Numbers** (`iter27_wf_step6.py`, `iter27_output.txt`; walk-forward, one scale; means over the 24 steps: P_k 109
books pass all five checks, W_k 112; admitted after rules 1-2: 92 and 93; held 13 to 15):
| Pool (step 6 on the common record, windows 1..k) + rule 4 | held | 9-32 | Sharpe 9-32 | won vs P_k + brief | 9-18 | 19-32 |
|---|---|---|---|---|---|---|
| P_k + brief order (analog of today's) | 12.9 | +19.0 % | 1.19 | | +44.1 % | +14.7 % |
| P_k + largest set | 14.1 | +19.8 % | 1.19 | 13 of 24 | +34.2 % | +15.6 % (10 of 14) |
| W_k + brief order | 13.3 | +18.9 % | 1.20 | 15 of 24 | +44.1 % | +14.4 % |
| W_k + largest set (analog of C2) | 14.6 | +19.8 % | 1.20 | 14 of 24 | +34.2 % | +15.5 % (9 of 14) |
| *for reference, register kinds:* today's rules / C2 | 20.6 / 37.2 | +50.2 / +65.9 % | 1.68 / 1.78 | | | |
On windows 1-18, step 6 on the common record fails the Calmar alone for 1 book (a rising half rarely fails it), so
W_k and P_k barely differ: the A2 part of C2 cannot show in this analog.
**Reading: O27b, and a larger finding with a confound.** With step 6 read only on the years before, **every portfolio
falls to about +19 % at a 20 % fall** (from +50 to +66 %), and the four are within a point of each other: C2's
structure keeps a small edge on 2022-2026 (10 of 14 windows for the largest set) and loses on 2018-2021. Two causes
are mixed: (1) **the register's kind carries information from the years judged** (step 6 read on research records of
2018-2025); (2) step 6 read on the 25 portfolio coins is a different, stricter filter (above holding on 25 coins: 89
of 148 paying books pass on 1-18). This analog cannot tell them apart. If (1) dominates, **every out-of-sample figure
of portfolio creation since 2026-12-04 (and tonight's) is inflated by the admission's lookahead, today's rules and
C2 alike**, and C2's lead over today's is not shown free of it. Next: separate (1) from (2) by recomputing step 6 on
the **research records themselves**, cut at each step's date.

## Iteration 28 (03:16 UTC): step 6 on the research records, cut at each step's date
**The need, re-read.** A higher yearly return at the accepted fall on years not used to choose.
**Step back.** Iteration 27 mixed two causes. Holding the data source fixed (the research records step 6 reads) and
cutting only the dates separates them.
**Test (fixed before).** For the 197 books whose research record has a chart file: step 6's five checks recomputed on
the research record **up to the last day of common window k** (the book's coins and windows, the days of its regime,
holding its coins from their daily files; a trade = an entry into a position). Kinds at step k: paying_k (all pass),
A2_k (all but the Calmar). Four portfolios on that same universe of 197: today's rules and C2 with the register's
kinds (whole record), and with the kinds at step k. Step 5 on the common record stays whole.
**Expected outcomes:** O28a with the kinds at step k, both portfolios stay near their register-kind level and C2 stays
above today's: the lookahead was small and C2's lead is real; O28b both fall a great deal (as in iteration 27): the
register's kind carries the years judged, every figure since 2026-12-04 is inflated, and C2's lead must be read on the
kinds at step k; O28c C2 falls and today's does not: C2's lead rode on the lookahead.
**Numbers** (`iter28_wf_step6_research.py`, `iter28_output.txt`; the 197 books with a research chart file; walk-forward,
one scale; means over the 24 steps: paying_k 81, A2_k 57, of which 53 of paying_k are register-paying):
| Portfolio | held | 9-32 | Sharpe 9-32 | C2 won vs today (luck) | 9-18 | 19-32 |
|---|---|---|---|---|---|---|
| today's rules, register kinds (whole record) | 19.2 | +61.0 % | 1.85 | | +162.7 % | +33.2 % |
| C2, register kinds | 33.2 | +65.7 % | 1.76 | 13 of 24 (42 %) | +138.3 % (5 of 10) | +32.0 % (6 of 14) |
| **today's rules, kinds at step k (no lookahead)** | 19.2 | **+41.4 %** | 1.56 | | +103.2 % | +22.6 % |
| **C2, kinds at step k (no lookahead)** | 26.4 | **+48.4 %** | **1.85** | **15 of 24 (15 %)** | +140.4 % (8 of 10, 5.5 %) | +29.2 % (10 of 14, 9 %) |
**Reading: O28b for the level, O28a for the order.**
- **The register's kind carries the years judged.** Read only on the past, step 6 lowers today's rules by 19.6 points
  and C2 by 17.3 over 2018-2026, with the data source unchanged (the research records): iteration 27's fall was mostly
  this lookahead, not the 25 coins. **Every out-of-sample figure of portfolio creation since 2026-12-04, tonight's
  included, is inflated by about 17-20 points at a 20 % fall.** Live is not affected the same way (the live years come
  after the verdicts), but the honest expectation of a version is the lower level.
- **C2's lead survives without the lookahead:** +7.0 points, 15 of 24 windows (luck 15 %), the Sharpe 1.85 against
  1.56, better on both sub-periods (8 of 10, luck 5.5 %; 10 of 14, luck 9 %).
- **C2's lead depends on the universe:** on these 197 books with the register's kinds it is +4.7 points (13 of 24),
  against +15.7 on the 259 (iteration 20): today's rules gain from the 62 books removed (+61.0 % here against +50.2 %).
  Same sign everywhere, size from +5 to +16 points.
**Step back.** The proof of C2 is now: the same sign in every test (walk-forward on two universes, with and without the
lookahead; three of four splits), the Sharpe higher in nearly all, the windows evidence from luck 1 % to 42 %. It is a
rule with a reason that does at least as well and usually better; it is not a large, certain gain. And a larger
correction comes out of the night for every portfolio figure: the admission's lookahead.

## Iteration 29 (03:17 UTC): C2's parts in the honest frame (step 6 read only on the past)
**The need, re-read.** A higher yearly return at the accepted fall on years not used to choose.
**Step back.** Iteration 28 gave the honest frame: the 197 books, step 6 at step k on the research records cut at the
step's date. C2's two parts were decomposed (iteration 26) in the frame with the lookahead; the answer may differ here.
Words: *which strategies* (how much of step 6), *which one per bet*.
**Hypotheses.** H29a: in the honest frame too, the A2 part (admitting the Calmar-only failures) adds to the largest
set (C2 above "paying_k + largest set"). H29b: dropping step 6 altogether (every step-5-real book not shown to lose in
a box) is below C2 (step 6's other checks carry: an edge above holding and stable across windows). H29c: the pool
alone (A2_k added, brief order) is not above today's.
**Variants (fixed before):** A today's (paying_k, brief) | B C2 (paying_k + A2_k, largest set) | C paying_k, largest
set | D no step 6, largest set | E paying_k + A2_k, brief order. Walk-forward, one scale; windows won against A.
**Expected outcomes:** O29a H29a-c hold: C2 confirmed part by part in the honest frame; O29b C equals B: in the honest
frame the largest set alone carries, the Calmar change is not needed (a simpler proposal); O29c D at or above B: step
6 is not needed for admission at all (a larger question for the operator).
**Numbers** (`iter29_honest_parts.py`, `iter29_output.txt`; 197 books; walk-forward, one scale):
| Variant (honest frame) | held | 9-32 | Sharpe | won vs A (luck) | 9-18 | 19-32 |
|---|---|---|---|---|---|---|
| A today's (paying_k, brief order) | 19.2 | +41.4 % | 1.56 | | +103.2 % | +22.6 % |
| **B C2 (paying_k + A2_k, largest set)** | 26.4 | **+48.4 %** | **1.85** | **15 of 24 (15 %)** | +140.4 % (8 of 10) | +29.2 % (10 of 14) |
| C paying_k, largest set | 20.7 | +30.7 % | 1.58 | 5 of 24 | +115.5 % (6 of 10) | +15.3 % (4 of 14) |
| E paying_k + A2_k, brief order | 23.4 | +42.4 % | 1.70 | 13 of 24 | +115.8 % (8 of 10) | +21.0 % (6 of 14) |
| D "no step 6", largest set | 33.2 | +65.7 % | 1.76 | 19 of 24 | +138.3 % | +32.0 % |
**A defect of variant D, found on reading:** the universe holds only books with a common record, and those are, by
how they were made, the register's paying books and A2's (step 6 passed on the whole record but for the Calmar). So
"no step 6 at step k" on this universe **is** C2 with the register's kinds (the same +65.7 % as iteration 28): it
carries the whole-record lookahead and says nothing about dropping step 6. An honest "no step 6" needs common records
for every step-5-real book (engine time): untested.
**Reading: O29a.** In the honest frame C2 is the best of the honest variants, and part by part: the largest set needs
the A2 part (on paying_k alone it is far below today's: -10.7 points), and the A2 part needs the largest set (with
brief order +1.0 point). **The two parts are inseparable, as in iteration 26, now without the lookahead.**

## Iteration 30 (03:23 UTC): the honest frame — C2 against today's spread of orders, and the weights
**The need, re-read.** A higher yearly return at the accepted fall on years not used to choose.
**Step back.** In the honest frame C2 is +7.0 points above today's brief order. Two questions carried over from the
lookahead frame: is C2 above the **spread** of today's orders (not one draw), and does rule 5 still beat the risk
weightings once the admission has no lookahead?
**Hypotheses.** H30a: C2 above the 80th percentile of today's 20 random-order paths. H30b: rule 5 first at the 20 %
fall for both today's and C2's sets; ERC's Sharpe higher. **Expected:** O30a both hold; O30b C2 inside the spread:
its lead is the size of an order's luck (then proposed for its principle and Sharpe, not its return).
**Numbers** (`iter30_honest_spread.py`, `iter30_output.txt`; honest frame, 197 books; walk-forward, one scale):
| | 9-32 | 9-18 | 19-32 |
|---|---|---|---|
| today's rules, 20 random orders 10 / 50 / 90 % | +25.5 / +31.5 / +37.9 % | +91.4 / +104.5 / +142.4 % | +12.6 / +15.2 / +19.1 % |
| today's rules, brief order | +41.4 % (above the 90th) | +103.2 % | +22.6 % (above the 90th) |
| **C2** | **+48.4 % (above all 20)** | +140.4 % (90th) | **+29.2 % (above all 20)** |
| C2's windows won against the 20 orders, pooled | 368 of 480 (77 %) | 158 of 200 (79 %) | 210 of 280 (75 %) |
| weights on today's set: rule 5 / equal / ERC (Sharpe) | +41.4 (1.56) / +34.8 (1.51) / +42.5 % (1.72) | | |
| weights on C2's set: rule 5 / equal / ERC (Sharpe) | +48.4 (1.85) / +46.8 (1.81) / **+68.3 % (2.09)** | +140.4 / +94.1 / +176.5 % | +29.2 / +24.9 / +35.2 % |
**Reading.**
- **O30a for C2: in the honest frame C2 is above every one of today's 20 orders** over 2018-2026 and on 2022-2026,
  with three windows in four won against them. Brief order itself is lucky here (above its 90th percentile).
  **This is the night's clearest evidence for C2.**
- **H30b fails on C2's set: without the admission's lookahead, ERC weights beat rule 5** by +19.9 points over
  2018-2026 (and on both sub-periods), Sharpe 2.09 against 1.85; on today's set they tie (+1.1). The verdict "rule 5
  beats the risk weightings" (iterations 11, 22) was read in the frame with the lookahead: there every admitted book
  was known to do well over 2018-2025, which favours equal-ish weights; without it, balancing risk protects. One path
  only: to be paired before any reading (next).

## Iteration 31 (03:28 UTC): ERC against rule 5 in the honest frame, paired over 20 paths
**Hypothesis.** If ERC is the better weighting once the admission is honest, it beats rule 5 on most of 20 paired
paths: on C2-like sets (the wider pool at step k, minimum-degree order with random tie-breaks) and on today's sets
(rule 4's random orders), over 2018-2026 at one scale and on both sub-periods.
**Expected outcomes:** O31a ERC above rule 5 on >= 15 of 20 C2-like paths over 9-32 and on both sub-periods:
proposed with C2 (one more change, its reason: no return estimated once the admission is honest, equal risk per
member); O31b mixed: rule 5 stays, ERC noted.
**Numbers** (`iter31_honest_erc.py`, `iter31_output.txt`; honest frame; 20 paired paths; yearly at a 20 % fall):
| Sets | Span | rule 5, 10 / 50 / 90 % | ERC, 10 / 50 / 90 % | paths ERC above | mean difference | Sharpe above | ERC windows won, pooled |
|---|---|---|---|---|---|---|---|
| C2-like (wider pool at step k, fewest relations first, random ties) | 9-32 | +35.2 / +38.5 / +41.7 % | **+55.5 / +60.1 / +63.1 %** | **20 of 20** | **+21.1** | 20 | 366 of 480 (76 %) |
| | 9-18 | +104.1 / +115.6 / +130.1 % | +131.9 / +142.2 / +154.5 % | 20 of 20 | +27.8 | 20 | 128 of 200 |
| | 19-32 | +26.5 / +28.2 / +30.2 % | +29.5 / +32.2 / +36.1 % | 19 of 20 | +4.0 | 20 | 155 of 280 |
| today's (rule 4's random orders) | 9-32 | +25.0 / +29.9 / +36.0 % | +27.8 / +29.8 / +34.7 % | 8 of 20 | +0.7 | 20 | 254 of 480 (53 %) |
| | 9-18 / 19-32 | | | 16 / 13 of 20 | +13.9 / +0.9 | 20 / 20 | |
**Reading: O31a on C2's sets.** Without the admission's lookahead, **ERC beats rule 5 on every C2-like path** over
2018-2026 (+21 points on the median), on both sub-periods, and in three windows in four; on today's sets it only ties
(its Sharpe is higher on every path of both). The weighting verdict of iterations 5, 8, 11 and 22 (rule 5 first) was
read with the lookahead, which made every admitted book a known winner of 2018-2025 and favoured near-equal weights.
**Its business reason:** once the admission cannot see the years it is judged on, the members' returns cannot be
estimated (2026-12-04: a strategy's result on one half says nothing of the other), and the textbook allocation is
equal risk contribution: each distinct bet takes the same share of the portfolio's risk, a member that diversifies
the others gets more money, none is chosen by its return. With C2's many distinct bets it has something to balance;
on today's fewer and more alike strategies it has little.
**Step back.** A candidate C2+ERC appears in the honest frame (one rule more: rule 5's crowding replaced by ERC). It was
a tilt on the splits with the lookahead (iteration 8). The four splits in the honest frame decide (iteration 32,
running).

## Iteration 32 (03:35 UTC): the four splits in the honest frame
**Hypothesis (from iteration 31's step back).** C2 stays above the median of today's orders on most splits once step 6
reads only the estimation windows' days; ERC on C2's set is above rule 5 on most splits too.
**Numbers** (`iter32_honest_splits.py`, `iter32_output.txt`; yearly at a 20 % fall on the windows judged / Sharpe):
| Split | paying / A2 at the split | held today / C2 | today's 20 orders 10 / 50 / 90 % | today brief | **C2 (percentile)** | today + ERC | **C2 + ERC** | windows won vs today brief: C2 / C2+ERC |
|---|---|---|---|---|---|---|---|---|
| 1-18 → 19-32 | 138 / 22 | 21 / 30 | +18.1 / +22.6 / +25.2 % | +19.5 % (0.94) | +20.9 % (40th) (0.96) | +26.1 % (1.12) | **+27.1 % (1.27)** | 7 of 14 / **11 of 14 (2.9 %)** |
| 19-32 → 1-18 | 58 / 46 | 12 / 26 | +46.0 / +56.9 / +69.3 % | +79.9 % (2.19) | +71.8 % (95th) (2.33) | +84.8 % (2.16) | +68.6 % (2.40) | 7 of 18 / 7 of 18 |
| odd → even | 99 / 60 | 19 / 23 | +25.3 / +27.8 / +33.0 % | +27.7 % (1.64) | +31.6 % (80th) (1.78) | +25.7 % (1.57) | +29.2 % (1.84) | 10 of 16 / 11 of 16 |
| even → odd | 76 / 21 | 15 / 21 | +43.6 / +54.5 / +64.8 % | +57.8 % (1.73) | +78.6 % (100th) (2.02) | +63.5 % (1.89) | **+117.3 % (2.26)** | 13 of 16 / 13 of 16 |
**Reading.** C2 (rule 5) is above the median of today's orders on 3 of 4 splits (40th on 1-18 → 19-32) and its Sharpe
is higher than today's brief on all 4; today's brief order is again above its 90th percentile on 19-32 → 1-18.
C2 + ERC: above C2 at the fall on 2 of 4 splits, Sharpe higher on 4 of 4; on the night plan's named split (inputs on
1-18, judged on 19-32) **+27.1 % against +19.5 %, 11 of 14 windows, luck 2.9 %: the plan's bar met, in the honest frame**.

## Iteration 33 (03:40 UTC): what ERC does to C2's weights and exposure
(`iter33_erc_exposure.py`, `iter33_output.txt`; descriptive: the set and weights read on windows 1-31, honest frame.)
| | books | largest share | top 5 | effective number | gross position per coin-day at the 20 %-fall scale | top 3 |
|---|---|---|---|---|---|---|
| today's, rule 5 | 17 | 17 % | 44 % | 13.3 | 0.37 | 076-02.b1, 032-01, 074-01 |
| today's, ERC | 17 | 16 % | 54 % | 11.5 | 0.30 | 076-02.b1, 074-01 (short), 103-02 |
| C2, rule 5 | 29 | 15 % | 33 % | 20.6 | 0.38 | 076-02.b1, 032-01, 074-01 |
| C2, ERC | 29 | 12 % | 44 % | 17.6 | **0.46** | **074-01 (short) 12 %, 026-04 (short) 10 %**, 076-02.b1 9 % |
**Reading.** ERC on C2 is not concentrated (17.6 effective strategies), but it gives the two shorts about a fifth of
the money and needs about 20 % more gross position to reach the accepted fall. Both are risks to name: a tilt toward
the shorts (which is how it lost on a split with the lookahead, iteration 8) and more leverage in live.

## Iteration 34 (03:42 UTC): ERC against rule 5 on C2-like sets, the four splits, honest frame, paired
**Hypothesis.** If ERC is a rule and not a tilt, it beats rule 5 on most of 20 C2-like paths on at least 3 of the 4
splits in the honest frame (walk-forward: 20 of 20). **Expected:** O34a 3 or 4 splits: C2 + ERC recommended; O34b 2 or
fewer: C2 with rule 5 recommended, ERC proposed as a measured option.
**Numbers** (`iter34_honest_erc_splits.py`, `iter34_output.txt`; honest frame; 20 C2-like paths per split, paired):
| Split | rule 5, 10 / 50 / 90 % | ERC, 10 / 50 / 90 % | paths ERC above | mean difference | Sharpe above | ERC windows won, pooled |
|---|---|---|---|---|---|---|
| 1-18 → 19-32 | +20.9 / +21.6 / +23.1 % | +26.7 / +29.0 / +31.4 % | 20 of 20 | +7.1 | 20 | 183 of 280 (65 %) |
| 19-32 → 1-18 | +68.7 / +70.6 / +73.1 % | +68.5 / +69.1 / +71.0 % | 5 of 20 | -1.5 | 20 | 195 of 360 (54 %) |
| odd → even | +31.3 / +32.5 / +35.5 % | +29.8 / +31.8 / +38.0 % | 9 of 20 | +0.0 | 20 | 159 of 320 (50 %) |
| even → odd | +74.3 / +77.6 / +83.2 % | +110.0 / +113.2 / +115.5 % | 20 of 20 | +35.1 | 20 | 219 of 320 (68 %) |
**Reading: O34b, by the bar written before (3 of 4).** ERC beats rule 5 on C2-like sets clearly on two splits and ties
on the other two (-1.5 and 0.0 points), with a higher Sharpe on every path of every split, and on every walk-forward
path (iteration 31). It is never worse by more than a point and a half. **C2 with rule 5 stays the recommendation; ERC
on C2's set is proposed as a second, measured change** (its risks: a fifth of the money to the two shorts, about 20 %
more gross position at the accepted fall).


## Iteration 35 (03:50 UTC): the honest frame — migration (C3), no rule 4, no box exclusion
**The need, re-read.** A higher yearly return at the accepted fall on years not used to choose.
**Step back.** Three verdicts were read only with the lookahead: the low-churn migration (C3), rule 4's purpose (one
per bet against none), the box exclusion. **Hypotheses:** C3 stays above today's (its gain is C2's); no rule 4 stays
below; no box exclusion stays below. **Expected:** O35a all three as before: the table of today's rules holds in the
honest frame; O35b one flips: named.

**Numbers** (`iter35_honest_rest.py`, `iter35_output.txt`; honest frame, 197 books; walk-forward, one scale):
| | held | 9-32 | Sharpe | won vs today (luck) | 9-18 | 19-32 |
|---|---|---|---|---|---|---|
| today's rules | 19.2 | +41.4 % | 1.56 | | +103.2 % | +22.6 % |
| C2 | 26.4 | +48.4 % | 1.85 | 15 of 24 (15 %) | +140.4 % | +29.2 % |
| no rule 4 (paying_k, every admitted, rule 5) | 66.9 | +24.0 % | 1.33 | 9 of 24 | +124.2 % | +13.4 % |
| **C3 (incumbency from today's set, exact)** | 24.9 | **+27.7 %** | 1.67 | 8 of 24 | +111.7 % | +20.2 % |
| C2 without the box exclusion | 26.8 | +47.0 % | 1.84 | 16 of 24 (7.6 %) | +159.6 % | +28.9 % |
**Reading: O35b, one flip.** Rule 4's purpose carries strongly in the honest frame (no rule 4: -17.4 points). The box
exclusion carries little (-1.4 points on C2). **Incumbency fails in the honest frame:** C3 is 13.7 points below
today's and 20.7 below C2. Keeping what is held locks in sets chosen on few years (from window 8) while the verdicts
read on the past keep changing; with the lookahead every admitted book was a known winner, so keeping them cost
nothing. **C3 (and iteration 21's heuristic form) is withdrawn as an option;** C2's churn (about one strategy in seven
per version) is the price of its gain.

## Iteration 36 (03:59 UTC): is C2's honest figure its tie-break's luck?
**The need, re-read.** A higher yearly return at the accepted fall on years not used to choose.
**Step back.** In the honest frame, C2-like sets built by the minimum-degree order with random ties gave +35.2 / +38.5 /
+41.7 % with rule 5 (iteration 31), while C2 (the exact largest set, ties to the least correlated) gave +48.4 %. The
gap was small with the lookahead (+60.4 to +66.9 % against +65.9 %). Either the exact set and its tie-break carry
something, or +48.4 % is a lucky draw. **Test (fixed before):** the exact largest set with 20 random tie-breaks
(a random second weight instead of the sum of correlations), rule 5 and ERC on each, honest frame, walk-forward.
**Expected:** O36a the random-tie distribution centred near +48 %: C2's figure is typical; O36b centred near +38 %:
C2's honest lead with rule 5 is +7 points on the medians (+38.5 against +31.5), not +7 against the brief order, and the
tie-break "least correlated" carries part of it (to be stated as part of the rule, or not).

**Numbers** (`iter36_honest_mis_ties.py`, `iter36_output.txt`, `iter36_honest_mis_ties.json`; honest frame; the exact
largest set (26.4 held on average either way) with C2's tie-break or 20 random ones):
| Weights | span | C2's tie-break (least correlated) | 20 random tie-breaks 10 / 50 / 90 % | C2's percentile | today's rules: brief / random orders' median |
|---|---|---|---|---|---|
| rule 5 | 9-32 | +48.4 % | +27.5 / +35.8 / +41.3 % | 100th | +41.4 % / +31.5 % |
| rule 5 | 19-32 | +29.2 % | +22.4 / +26.4 / +29.6 % | 80th | +22.6 % / +15.2 % |
| ERC | 9-32 | +68.3 % | **+54.9 / +57.3 / +63.8 %** | 95th | |
| ERC | 19-32 | +35.2 % | +28.6 / +30.7 / +35.0 % | 90th | |
ERC above rule 5 on the random-tie sets: 20 of 20 (9-32), 19 of 20 (19-32).
**Reading: O36b.** With rule 5, C2's honest +48.4 % is the top of its tie-break's spread: a typical largest set gives
+35.8 %, above today's random orders (+31.5 % median) but **below today's brief order (+41.4 %)**, which is itself above
the 90th percentile of its orders. The tie-break "least correlated with its related strategies" was fixed before
(iteration 20) and carries about 12 points here, but one walk-forward cannot tell a good tie-break from a lucky set.
**With ERC weights the largest set is robust:** every random tie-break gives +54.9 % or more over 2018-2026, above
today's brief order and far above today's spread. In the honest frame the robust candidate is **C2 + ERC**, not C2
with rule 5.
**(The session stopped here at about 04:00 UTC on the account's usage limit; resumed 07:16 UTC, to 10:00 UTC.)**

## Iteration 37 (07:18 UTC): the admission's lookahead made solid; v8 and today's rules, stored against honest
**Asked by the designer (03:16 and 07:15 UTC):** which other verdicts the rules read on all years, how many points they
explain, consistency with the protections the cards have, one table for v8 and today's rules, C2 without the lookahead
on an older list.
**What the inputs are, checked in the cards and the code:**
| Input | Read on | In tonight's tests |
|---|---|---|
| rule 1's placement (10 % of days held) | the record's days | windows 1..k (walk-forward) since iteration 2 |
| rule 2's box t (not shown to lose) | the record's days | windows 1..k since iteration 2 |
| rule 4's correlation | the record's days | windows 1..k since iteration 2 |
| step 6's verdict ("pays alone"; A2 = Calmar alone) | the research record, folds A-D = **2018-2025** (`common/explore_and_check.md`) | whole until iteration 27; **at step k** since iteration 28 (honest frame) |
| step 5's verdict on the common record | the 25 coins, all 32 windows | **whole** (its measure is each idea's own `measure.py` on the window files, which are not on this machine: cannot be recomputed here) |
| step 5's verdict on the research record (every register book has it) | folds A-D, 2018-2025 | **whole**: it defines the universe (cannot be removed) |
| the ideas themselves | step 7 explored folds B and C (2018-2021) | **seen**: irreducible |
**Hypotheses (before the numbers).** H37a: if the 17-20 points are the verdict's lookahead, the honest and the
lookahead figures agree on the dates no verdict saw (2026: windows 31-32, `common/unseen_dates.md`) and differ on
2018-2025. H37b: step 5's common-record filter weighs little (removing it changes the honest figure by a few points),
which bounds what its lookahead can add. H37c (the older list, a check none of tonight's choices has seen): on v8's
era (v8's 122 candidates and A2's books, all made before v8), C2 beats today's rules in the honest frame.
**Numbers** (`iter37_lookahead_solid.py`, `iter37_output.txt`, `iter37_lookahead_solid.json`, daily series
`iter37_daily.csv.gz`; `iter37b_v8_stored.py`; yearly at a 20 % fall, Sharpe in brackets; U = the 197 books with a
research chart, U8 = v8's era: v8's 122 candidates and A2's books, 171 with a chart):
| Walk-forward | 2018-2026 (w9-32) | 2018-21 (w9-18) | 2022-25 (w19-30, seen by the verdicts) | **2026 (w31-32, seen by no verdict)** |
|---|---|---|---|---|
| U, today's rules, register kinds | +61.0 % (1.85) | +162.7 % (2.50) | +42.2 % (1.39) | +10.2 % (0.44) |
| U, today's rules, honest | +41.4 % (1.56) | +103.2 % (2.36) | +26.4 % (1.03) | +1.5 % (0.20) |
| U, today's rules, honest, no step 5 filter | +36.4 % (1.61) | +102.6 % | +27.0 % | -3.0 % |
| U, C2, honest | +48.4 % (1.85) | +140.4 % (2.60) | +35.3 % (1.30) | -3.3 % (-0.05) |
| U, C2, honest, no step 5 filter | +39.6 % (1.81) | +134.5 % | +39.5 % | -14.0 % |
| U, C2 + ERC, honest | +68.3 % (2.09) | +176.5 % (2.86) | +42.7 % (1.59) | -4.6 % (-0.06) |
| U8, today's rules, register kinds | +50.9 % (1.81) | +158.0 % (2.47) | +37.4 % (1.40) | -1.4 % (0.12) |
| U8, today's rules, honest | +33.6 % (1.50) | +76.5 % (2.16) | +25.6 % (1.10) | -3.6 % (-0.02) |
| U8, C2, honest | +40.2 % (1.73) | +111.9 % (2.48) | +30.4 % (1.26) | -13.5 % (-0.70) |
| U8, C2 + ERC, honest | +55.4 % (2.05) | +154.2 % (2.80) | +36.9 % (1.61) | -15.2 % (-0.64) |
| v8 as built, today's records (chosen on all years) | +55.3 % (1.87) | | +41.7 % (1.50) | -5.8 % (0.08) |
| v24 as built, today's records | +48.1 % (1.78) | | +39.4 % (1.38) | -2.4 % (0.17) |
**Reading.**
- **H37a, partly.** The lookahead's 17-20 points sit mostly on the years the verdicts read (2018-2025: -59.5 and
  -15.8 points on U). On 2026, which no fold covers, the gap is smaller but not zero (+10.2 % against +1.5 % on U,
  -1.4 % against -3.6 % on U8): 21 of the 197 research records run into 2026 (their register kind did see it), and 8
  months is too short to read a gap in (a Sharpe's error over 8 months is about 1.2). **Not a clean confirmation; not
  a contradiction.**
- **The same lookahead on the older list:** today's rules on v8's era fall from +50.9 % to +33.6 % (-17.3 points).
- **Consistency with the final test:** v8 on the 7 final coins gave a Sharpe of 1.48 (the designer's figure; this
  session read no final record). The honest walk-forward of today's rules on v8's list gives 1.50 on the portfolio
  coins, against 1.81 with the register's kinds and 1.87 to 2.08 for v8 as built and stored. The final test removes
  the coins' selection, not the years' (its windows are the same 2016-2026 years); its level matches the honest one.
  Suggestive (other coins, other span), not a proof.
- **H37b:** step 5's common-record filter weighs 5 points on today's rules and 9 on C2 (removing it lowers both). How
  much of that is its own lookahead cannot be told here (its measure needs window files that are not on this machine).
- **H37c (v8's era): C2 beats today's rules in the honest frame on the older list too** (+40.2 % against +33.6 %;
  with ERC +55.4 %), on 2018-21 and 2022-25.
- **On 2026, the one span no verdict saw, C2 is below today's rules** (U: -3.3 % against +1.5 %; U8: -13.5 % against
  -3.6 %), with and without ERC. Eight months, two windows: noise by its size, but it is the only unseen span, and it
  goes against C2.
**Inputs still read on all years after the correction:** step 5's verdict on the research record (it defines which
books exist in the register) and on the common record; the ideas themselves (step 7 explored 2018-2021); the rules'
own design (tonight's choices read every window).

**Window by window, 2022-2026, honest frame** (`iter37c_by_window.txt`; each portfolio at its own 20 %-fall scale over
9-32): C2 above today's rules in 7 of 14 windows (6 of 12 on 2022-25, 1 of 2 on 2026: window 31 above, 32 below);
**C2 + ERC above in 11 of 14** (luck 2.9 %; below in w23, w24, w32). With rule 5, C2's honest gain at the fall comes
from 2018-2021 and a shallower worst fall, not from most windows; with ERC it comes from most windows.

## Iteration 38 (07:21 UTC): what C2 would change in the live portfolio today, by name
**Asked by the designer.** Descriptive: built today on all 32 windows with the register's kinds (today every verdict is
read on years before the live ones, so no lookahead relative to live). `iter38_today.py`, `iter38_today.json`, the
books with both weightings: `iter38_c2_today_books.csv`.
| One rebuild (all windows) | strategies held |
|---|---|
| today's rules (brief order, paying pool) | 18 |
| the pool alone (A2's books added, brief order) | 28 |
| the largest set alone (paying pool) | 22 |
| **C2** | **34** |
**C2 against v8 (live):** keeps 7, adds 27, drops 8: 001-01, 026-03, 026-04, 030-03, 031-01.g1.g1.g1.g3, 031-01.g1.g1.g2.g1.d1, 031-01.g1, 032-01.b1.b1.e2.d1.d1.d2.
**C2 against v24:** keeps 10, adds 24, drops the same 8.
(The full lists of entries are in the json.) Its largest weights (ERC share): 077-01.b1 13 %, 074-01 (short) 10 %,
026-04's confirmed version 8 %, 122-02.d1 7 %.
**Why both changes are needed, by name (this rebuild):**
- **The pool alone (brief order)** lets 17 of A2's books in, mostly **as earlier-found versions of
  bets today's rules already hold**: the older, non-paying versions of 011-01, 026-03, 026-04, 030-03, 031-01.g1.g1 and
  022-04 come first in brief order and take the bet's place, and today's paying versions leave (001-01, 011-01, 011-01, 026-03, 026-04, 028-04, 030-03, 031-01.g1.g1.g1.g3, 032-01.b1.b1.e2.d1.d1.d2, 103-02.g1.d1.b1, 122-02.d1).
  A weaker version replaces a stronger one: the same bet, less edge.
- **The largest set alone (paying pool)** finds few new bets (22 against 18): the paying pool has few
  distinct bets left to find.
- **C2** holds 18 of A2's books; 7 of them are bets **related to none of today's strategies**
  (011-01, 017-01, 017-01, 022-04, 025-03, 031-01.g1.g1.g1.g1, 031-01.g1.g1.g2): the A2 part brings new bets, and the
  largest-set rule lets them in as new bets rather than as substitutes.
**Strategies of tonight's direction run** (v8coins_direction_run: 134-01.g1.b1.g1 and .d1, real and failing "pays
alone" on the Calmar only, the designer's note): not in this branch's register, no common record here; by their kind
they are exactly what C2 admits and today's rules refuse; whether they enter depends on their relations (not measured).

## Iteration 39 (07:31 UTC, after the summary): C2 + ERC decomposed, and its bar, in the honest frame
**Hypotheses (before the numbers).** H39a: with ERC weights too, both parts are needed: the largest set on the
paying pool alone and A2's books with brief order are each below C2 + ERC and near today's + ERC (+42.5 %). H39b: at
rule 4's fallback bar 0.5, C2 + ERC stays well above today's rules (+41.4 %).
**Numbers** (`iter39_erc_parts.py`, `iter39_output.txt`; honest frame, 197 books; walk-forward, one scale):
| ERC weights on | held | 9-32 | Sharpe | 9-18 | 19-32 |
|---|---|---|---|---|---|
| today's set (paying_k, brief order) | 19.2 | +42.5 % | 1.72 | +130.1 % | +22.1 % |
| paying_k, largest set (rule 4 alone) | 20.7 | +34.4 % | 1.76 | +156.3 % | +16.4 % |
| paying_k + A2_k, brief order (admission alone) | 23.4 | +39.8 % | 1.83 | +138.9 % | +21.6 % |
| **C2 + ERC** | 26.4 | **+68.3 %** | **2.09** | +176.5 % | +35.2 % |
| C2 + ERC at rule 4's bar 0.5 | 21.0 | +71.7 % | 2.13 | +161.7 % | +36.7 % |
**Reading: H39a and H39b hold.** With ERC weights too, each change alone is at or below today's set (+34.4 % and +39.8 %
against +42.5 %); together +68.3 %. The recommendation is one rule with three parts (admission, rule 4, weights), none
of which carries alone. The bar 0.5 does as well (+71.7 %): the result does not hang on 0.6.

## Iteration 40 (07:38 UTC): the cards' own protections against the same lookahead
**Question (the designer's).** Is the honest level consistent with what the workflow's protections measured?
**What they are** (`common/explore_and_check.md`, `common/unseen_dates.md`): step 7 explores folds B and C (2018-2021);
step 5 checks the direction on folds A and D (2022-2025); the unseen-dates test reruns a strategy on 2016-2017 and on
2026, dates no fold covers ("holds": the main measure keeps its sign and the book's Sharpe after costs is above 0);
the final test reruns a version on coins no step used, on the same years.
**Numbers** (`iter40_unseen_dates_count.txt`, from `orchestration/unseen_test/*/INDEX.md`): of the register's paying
books tested, **49 of 59 hold on 2016-2017 (83 %) and 36 of 51 on 2026 (71 %)**; of A2's books, 3 of 4 and 0 of 4.
**Reading.** The protections check that a strategy is **real** (its effect keeps its sign on dates and coins no step
used), and most are. They do not check **which** real strategies a portfolio admits: step 6's "pays enough" is read
on 2018-2025 and picks, among real strategies, those that did well in those years. That choice is what inflates the
portfolio's walk-forward by 17-20 points; the strategies themselves are mostly sound. The final test (other coins,
same years) gave v8 a Sharpe of 1.48, near the honest level of its list (1.50) and below its stored 2.08: consistent.
A2's books hold on 2026 in 0 of 4 tested: too few to read, but not in C2's favour.

## Iteration 41 (07:37 UTC): the honest results by start of the span; the other inputs' share of the lookahead
**Hypothesis.** C2 + ERC's honest lead does not depend on where the out-of-sample span starts. **Numbers**
(`iter41_span.txt`, from iteration 37's saved series; one scale per span; windows won against today's rules):
| Span | today's rules (honest) | C2 (honest) | C2 + ERC (honest) |
|---|---|---|---|
| 9-32 (2018-26) | +41.4 % | +48.4 % (15 of 24, luck 15 %) | **+68.3 % (20 of 24, luck 0.1 %)** |
| 13-32 (2020-26) | +43.4 % | +50.7 % (12 of 20) | +64.5 % (16 of 20, luck 1 %) |
| 17-32 (2021-26) | +25.3 % | +27.3 % (8 of 16) | +39.0 % (12 of 16, luck 4 %) |
| 21-32 (2022-26) | +20.8 % | +29.3 % (9 of 12) | +31.6 % (8 of 12) |
| 25-32 (2024-26) | +21.1 % | +32.2 % (6 of 8) | +31.9 % (7 of 8, luck 4 %) |
**Reading: holds.** C2 + ERC leads from every start (+10 to +27 points), in most windows each time.
**The other inputs' share of the lookahead** (the designer's question): rule 1's placement, rule 2's box t and rule 4's
correlation read on all years add little to the walk-forward: v24 as built (all of them on all years, register kinds)
reads +48.1 % over 2018-26, against +50.2 % rebuilt with them on the past only (iteration 37b, iteration 20); on the
1-18 → 19-32 split they added +5.8 points (iteration 2). The lookahead is in step 6's verdict, not in them.

## Iteration 42 (07:37 UTC): all 259 books, mixed frame
**Hypothesis.** The 62 books without a research chart (excluded from the honest frame) do not change the order: on all
259, with step 6 at step k where it can be recomputed and the register's verdict for the 62, C2 + ERC stays above
today's rules. (The 62 keep their lookahead: the levels are between the two frames.)
**Numbers** (`iter42_mixed259.py`, `iter42_output.txt`; 259 books, 62 with the register's verdict; walk-forward):
| | 9-32 | Sharpe | won vs today (luck) | 9-18 | 19-32 (won) |
|---|---|---|---|---|---|
| today's rules | +43.6 % | 1.62 | | +141.8 % | +18.6 % |
| **C2 (rule 5)** | **+64.3 %** | 1.83 | **21 of 24 (0.03 %)** | +129.5 % (4 of 10) | +32.6 % (**13 of 14**) |
| C2 + ERC | +58.5 % | **2.02** | 17 of 24 (3.2 %) | +144.6 % (4 of 10) | +33.9 % (11 of 14) |
**Reading: the hypothesis holds for C2, and the weights flip.** On all 259 books C2 beats today's rules clearly with
either weighting. But rule 5 is ahead of ERC here (+64.3 % against +58.5 %), while ERC was far ahead on the 197 books
(+68.3 % against +48.4 %). **C2's structure (admission + rule 4) beats today's rules in every frame measured; rule 5
against ERC depends on the universe** (ERC's Sharpe is higher in every one). The recommendation is revised: **C2 with
rule 5 now** (the simplest change that carries everywhere), **ERC as the next measured question**.


## Iteration 43 (07:46 UTC): all 259 books (mixed frame): today's spread, and rule 5 against ERC over C2's tie-breaks
**Hypotheses.** H43a: C2 (rule 5) is above the 90th percentile of today's 20 random orders on all 259 books. H43b: if
rule 5's lead over ERC there is robust, rule 5 is above ERC on most of 20 random tie-breaks of C2's largest set.
**Expected:** O43a both: C2 with rule 5 confirmed as the recommendation; O43b H43b fails: the weights question is a
draw of the tie-break, and stays open.
**Numbers** (`iter43_mixed_spread.py`, `iter43_output.txt`; all 259 books, mixed frame; 20 paths each; yearly at a
20 % fall, 10 / 50 / 90 %):
| | today's rules, 20 random orders | C2, rule 5, 20 random tie-breaks | C2, ERC, the same 20 sets | ERC above rule 5, same set |
|---|---|---|---|---|
| 9-32 | +32.7 / +36.1 / +43.8 % (brief +43.6 %) | +40.9 / +48.5 / +56.5 %; 15 of 20 above today's 90th | **+45.5 / +54.0 / +58.8 %; 19 of 20 above today's 90th** | 12 of 20 |
| 9-18 | +107.0 / +125.5 / +146.6 % | +123.7 / +129.0 / +148.5 % (3 of 20) | +137.4 / +151.4 / +166.4 % (12 of 20) | 19 of 20 |
| 19-32 | +12.1 / +16.3 / +19.4 % | +25.6 / +28.6 / +33.7 % (20 of 20) | +27.3 / +32.1 / +35.4 % (20 of 20) | 16 of 20 |
**Reading: H43a holds, H43b fails (O43b).** C2 is beyond today's spread on all 259 books (with rule 5, 15 of 20 tie-breaks
above today's 90th percentile; with ERC, 19 of 20). **Iteration 42's "rule 5 ahead of ERC" was C2's own tie-break**
(+64.3 % with rule 5, above the 90th percentile of its 20 random tie-breaks); over the tie-breaks ERC is ahead (median
+54.0 % against +48.5 %), and much more so on 2018-21. In both honest frames, over tie-breaks, **C2 + ERC is above
today's spread on 19 or 20 of 20 paths and narrower in spread than C2 with rule 5**. The recommendation returns to
C2 + ERC, with C2 and rule 5 as the fallback. (The back-and-forth is recorded: iteration 42 read one set; 43 read 20.)

---
# Summary (final, 08:00 UTC)

## 1. For the operator first: what the portfolio figures are worth (the admission's lookahead)
Step 6's verdict ("pays alone") is read on research records covering 2018-2025 (folds A-D). Every out-of-sample test of
portfolio rules since 2026-12-04, tonight's first 27 iterations included, admitted strategies on a verdict that had
seen the years it then judged. Recomputed at each step on the research records cut at that step's date (iterations
28-37), the figures fall:
| Yearly return at a 20 % worst fall (Sharpe) | As stored | As built, on today's records (chosen on all years) | Rebuilt walk-forward 2018-2026, step 6 as stored | **Rebuilt walk-forward, step 6 read only on the past** | Still uncorrected |
|---|---|---|---|---|---|
| **v8 (live)** | +68.2 % (2.08), INDEX | +61.3 % (1.99) all years; +55.3 % (1.87) 2018-26; **-5.8 % (0.08) on 2026** | +50.9 % (1.81), today's rules on v8's list (v8's own rule 2 was by the sign) | **+33.6 % (1.50)** | step 5's verdicts (research and common records), the ideas (explored on 2018-21), the rules' design |
| **today's rules (v24)** | +58.5 % (2.01), INDEX | +54.8 % (1.94) all years; +48.1 % (1.78) 2018-26; -2.4 % (0.17) on 2026 | +61.0 % (1.85) on the 197 books; +50.2 % (1.68) on all 259 | **+41.4 % (1.56)** (197 books) | the same |
| v8's final test, 7 coins no step used, same years | Sharpe 1.48 (holding 0.38) | | | | the years' lookahead (not removed by other coins) |
**In plain words:** about 17-20 points of every return at a 20 % fall came from the admission seeing the years it was
judged on. Live, the verdicts come before the live years, so the honest walk-forward is the better guide: **expect
roughly +35 to +40 % a year at a 20 % worst fall (Sharpe about 1.5), not +55 to +68 %**, and less if step 5's and the
ideas' own hindsight (not removable here) also count. The final test's Sharpe (1.48) sits at the honest level (1.50 for
the same list), not at the stored one (2.08): consistent, not a proof. On 2026, the only months no verdict saw, v8 and
today's rules are about flat (-5.8 % and -2.4 % at the scale, 8 months).
**The other inputs** (rule 1's placement, rule 2's box t, rule 4's correlation) read on all years add little: -2 to +6
points (iteration 41). **The cards' protections agree:** the unseen-dates test finds most paying strategies real on dates no fold covers (49
of 59 hold on 2016-2017, 36 of 51 on 2026); what they do not check is which real strategies step 6 picks on 2018-2025,
and that pick is the 17-20 points (iteration 40).

## 2. The recommended rule: C2 + ERC (admission, rule 4, weights); C2 with rule 5 as the fallback
| # | Rule | Business reason (plain) | Standard mechanism |
|---|---|---|---|
| 1 | Place: unchanged | a strategy is used where it trades | |
| 2 | **Admit**: step 5 real (own run, common record); step 6 profitable enough on its own run **on every check but the Calmar**; not shown to lose in a box | a member must have an edge where it trades; its own worst fall alone is a property of a one-strategy portfolio, diluted among distinct bets | the workflow's checks, one removed |
| 4 | **One place per bet: the largest set of admitted strategies no two of which are related** (rule 4's test unchanged, 0.6 on 365 days of shared boxes; ties to the least correlated) | as many distinct bets as possible, each once; the same answer whatever order they were found in | maximum independent set, exact (integer program, under a second) |
| 5 | **Weights: equal risk contribution** (each held strategy the same share of the portfolio's risk, from the covariance of daily returns on the years before) | once the admission cannot see the years judged, returns cannot be estimated; risk can, and each distinct bet takes the same share of it. Over C2's tie-breaks it is ahead of rule 5 in both honest frames (20 of 20 paths on 197 books; 12 of 20 over 2018-26 and 16 of 20 on 2022-26 on all 259), its Sharpe higher in every test; only the frame with the lookahead put rule 5 ahead | ERC (Maillard, Roncalli, Teiletche 2010) |
**Two sentences for the operator:** the portfolio earns more at the accepted fall when it holds as many really distinct
bets as possible, each carrying the same share of the risk. Today's rules refuse real bets whose own fall is too deep
for a strategy run alone, and keep whichever version of a bet was found first.
**Why the parts change together** (iterations 26, 29, 38, 39): each alone is at today's level or below, with rule 5
and with ERC (with ERC: rule 4 alone +34.4 %, the admission alone +39.8 %, today's set +42.5 %, both +68.3 %). By name
(iteration 38): with the order of discovery, the extra
books enter as older, weaker versions of bets already held (011-01, 026-03, 026-04, 030-03, 031-01 variants replace
today's paying versions); with the largest-set rule they enter as new bets (7 of the 18 A2 books C2 holds are related to
none of today's strategies: 011-01.b2, two 017-01.g2, 022-04.b1, 025-03.b1, 031-01.g1.g1.g1.g1, 031-01.g1.g1.g2). Each
change alone is at today's level or below in both frames.

## 3. Its proof (honest frame: step 6 at each step, everything else on the years before; and all 259 books, mixed)
| Test | today's rules | C2 (rule 5) | **C2 + ERC** |
|---|---|---|---|
| walk-forward 2018-2026, 197 books | +41.4 % (1.56); its 20 random orders +25.5 / +31.5 / +37.9 % | +48.4 % (1.85); random tie-breaks +27.5 / +35.8 / +41.3 % | **+68.3 % (2.09); random tie-breaks +54.9 / +57.3 / +63.8 %** |
| the same on v8's era (171 books, an older list) | +33.6 % (1.50) | +40.2 % (1.73) | **+55.4 % (2.05)** |
| windows above today's, each at its own 2018-26 scale | | 15 of 24 (luck 15 %) | **20 of 24 (luck 0.1 %)**; leads from every start of the span (iteration 41) |
| windows 2022-2026 above today's | | 7 of 14 | **11 of 14 (luck 2.9 %)** |
| 2018-21 / 2022-25 / 2026 | +103.2 / +26.4 / +1.5 % | +140.4 / +35.3 / -3.3 % | +176.5 / +42.7 / -4.6 % |
| four splits (vs today's brief order): 1-18→19-32 / 19-32→1-18 / odd→even / even→odd | +19.5 / +79.9 / +27.7 / +57.8 % | +20.9 / +71.8 / +31.6 / +78.6 % | **+27.1 (11 of 14, luck 2.9 %) / +68.6 / +29.2 / +117.3 %** |
| the same splits, today's 20 random orders' median | +22.6 / +56.9 / +27.8 / +54.5 % | above on 3 of 4 | **above on 4 of 4** (above their 90th on two) |
| ERC against rule 5 on C2-like sets, paired | | | walk-forward 20 of 20 paths (+21 points); splits 2 above, 2 equal; Sharpe higher on every path of every test |
| **all 259 books, mixed frame** (62 with the register's verdict; iterations 42-43) | +43.6 % (1.62) brief; random orders +32.7 / +36.1 / +43.8 % | +64.3 % (1.83) with its tie-break, 21 of 24 windows; random tie-breaks +40.9 / +48.5 / +56.5 % | +58.5 % (2.02) with its tie-break, 17 of 24; **random tie-breaks +45.5 / +54.0 / +58.8 %, 19 of 20 above today's 90th** |
With the lookahead (for the record): C2 +65.9 % against +50.2 % (18 of 24 windows), rule 5 ahead of ERC. **C2 beats
today's rules in all four frames (lookahead 259, honest 197, honest older list, mixed 259); over tie-breaks, ERC is
ahead of rule 5 in every frame without the lookahead.** On the honest splits ERC against rule 5 was 2 above, 2 equal:
below the 3-of-4 bar written before iteration 34; that is the one test where ERC does not clearly lead.
**Count of what was tried:** about 90 distinct rule variants were measured tonight on the same years (random draws not
counted), about 50 of them before C1 appeared. C1 (A2's books + minimum-degree order) was **found by reading** iteration
13's walk-forward (2nd of 5 variants); C2 (its exact form) was written before its own test; ERC on C2's set was found by
reading iteration 30 (one path), then tested paired (31), on the splits (32, 34), against tie-breaks (36) and on the
older list (37), on all 259 books with one set (42, behind rule 5) and with 20 tie-breaks (43, ahead). The luck figures
above count one comparison each, not the search.
**An independent check none of tonight's choices has seen does not exist on this machine:** every window was read by
some test tonight; the older list (v8's era) is another pool on the same years; 2026 (seen by no verdict) was read by
the walk-forwards, and there C2 and C2 + ERC are below today's (8 months, window 32). **The one independent check left
is the final test on new final coins** (step 12, the operator's act), on the version the operator chooses.

## 4. Risks
- **Found by search** (above): the luck figures understate chance.
- **2026, the one span no verdict saw, goes against it** (honest: C2 -3.3 %, C2 + ERC -4.6 %, today's +1.5 %; window
  32 below, 31 above; 8 months).
- **A big change to the live portfolio:** built today C2 holds 34 strategies; against v8 it keeps 7, adds 27, drops 8
  (001-01, 026-03.d3, 026-04's paying version, 030-03.b1, three 031-01 variants, 032-01); against v24 it keeps 10.
- **ERC's shape:** about a fifth of the money to the two shorts (074-01, 026-04); about 20 % more gross position at the
  accepted fall; weights move with every version.
- **Churn:** about one strategy in seven changes per version; incumbency (keeping held strategies) fails in the honest
  frame (+27.7 %), so the churn is the price.
- **It reopens A2** (closed 2026-11-29 under brief order and rule 3).
- **C2 with rule 5 on the 197 books (honest):** its gain rests partly on its tie-break (a typical largest set gives
  +35.8 %: above today's typical order, +31.5 %, below today's brief order, +41.4 %, itself above its 90th percentile);
  on all 259 (mixed) it is +20.7 points, 21 of 24 windows.

## 5. What is untested
- Step 5's verdicts read on all years (research and common records: its measure needs window files not on this
  machine); the common-record filter weighs 5-9 points.
- The ~180 confirmed books that fail another step-6 check (no common record): an honest "no step 6" needs them.
- 62 of the 259 books have no research chart: the honest frame covers 197.
- The final coins (never read); live netting of trades, ERC's leverage against position caps.
- Tonight's direction run's two strategies (134-01.g1.b1.g1 and .d1, failing "pays alone" on the Calmar only): not in
  this branch's register; by kind, C2 admits them and today's rules refuse them.

## 6. Today's rules: what carried, and why
| Rule | With the lookahead | Honest frame |
|---|---|---|
| rule 1 boxes (through 4 and 5) | the boxes carry in rule 4's measure (plain correlation loses C2's gain) | |
| rule 2 not shown to lose in a box | -4.7 points without it | -1.4 points without it (on C2) |
| rule 2 pays alone | carries under brief order | its Calmar check costs under the largest-set rule 4 |
| rule 4 one strategy per bet | no rule 4 at the 5th percentile | no rule 4 -17.4 points |
| rule 4 brief order | no measured cost (35th percentile) | lucky (above the 90th percentile of its orders) |
| rule 4 bar 0.6 | 0.5 and 0.6 cannot be told apart; 0.7 breaks C2 | |
| rule 5 crowding weights | beats equal weights everywhere; beat IV and ERC at one scale | ties ERC on today's sets; loses to ERC on C2's sets over tie-breaks (20 of 20 on 197 books; 12 of 20 on all 259) |
The v14 → v18 "drop" was mostly the records' rerun; the rules' own part was 028-04's entry (6 points).

## 7. Every rule tried, with its numbers
(Split = inputs on 1-18, judged on 19-32; walk-forward = 9-32 at one scale. "LA" = with the lookahead in step 6;
"honest" = step 6 at each step.)
| # | Rule (change from today's) | Split 19-32 | Walk-forward 9-32 | Other | Verdict |
|---|---|---|---|---|---|
| 1 | v14 / v16 / v18 / v24 as stored | +32.4 / +30.3 / +25.6 / +26.8 % | | 028-04 alone -3.8 % on 2022-26 | records' rerun; 028-04 |
| 2 | admission: shown to earn in its boxes | +20.2 % | | | noise |
| 3 | admission: every box's sign > 0 | +25.5 % | | | noise |
| 4 | wider pool + shown to earn | +20.3 % | | | as "pays alone" |
| 5 | rule 4, random orders | +18.5 / +23.0 / +28.8 % | LA +44.0 / +50.5 / +62.0 %; honest +25.5 / +31.5 / +37.9 % | | the timeline: no reason; luck either way |
| 6 | rule 4, best Sharpe first | +16.6 % | | | worse (A37 answered: no) |
| 7 | no rule 4 | +23.3 % | LA +38.1 %; honest +24.0 % | | rule 4's purpose carries |
| 8 | complete-linkage bets (medoid / split) | +23.0 / +23.2 % | LA +46.1 / +51.2 % | | no |
| 9 | equal weights | +17.2 % | LA +41.3 %; honest +34.8 % | | rule 5 carries |
| 10 | inverse volatility | +28.0 % | LA 1 of 21 paths above rule 5 | | a tilt |
| 11 | ERC on today's sets | +29.2 % | LA 3 of 21 above; honest 8 of 20 (+0.7) | | ties |
| 12 | IV on days in position | below | | | no |
| 13 | tail parity | | | ill-posed with hedges | defect of the build |
| 14 | HRP | +24.9 % | | | no |
| 15 | A2's books, rule 4 random orders | | LA median +46.8 % | | not alone |
| 16 | no box exclusion | | LA +47.4 %; honest -1.4 on C2 | | carries a little |
| 17 | portfolio volatility target | | | one split only | no |
| 18 | rule 4 in minimum-degree order (paying) | +26.0 % | LA +52.1 % | | order-free, no cost |
| 19 | rule 4 bar 0.5 / 0.7 | | LA 0.5 vs 0.6: 11 of 21 | C2 at 0.7 +48.6 % | 0.6 stays |
| 20 | C1: A2's books + minimum-degree | +29.1 % | LA +62.0 % | | superseded by C2 |
| 21 | incumbency (C1-inc, C3) | +21.9 % | LA +60.5 / +62.5 / +64.7 %; honest +27.7 % | | withdrawn |
| 22 | C2: A2's books + largest set | LA +30.3 %; honest +20.9 % | LA +65.9 %; honest +48.4 %; mixed 259 +64.3 % (ties +48.5 % median) | honest older list +40.2 % | fallback |
| 23 | C2 with ERC / IV / equal (LA) | | +59.3 / +50.5 / +48.2 % | | (see 30) |
| 24 | C2 with a plain correlation | | LA +49.2 % | | the boxes carry |
| 25 | largest set, paying pool alone | | LA +48.0 %; honest +30.7 % | | not alone |
| 26 | step 6 on the common record, windows 1..k | | every portfolio about +19 % | | a stricter filter (confounded) |
| 27 | step 6 at step k on the research records (honest frame) | | today's +41.4 %, C2 +48.4 % (from +61.0 / +65.7 %) | v8's era -17.3 points | **the lookahead: 17-20 points** |
| 28 | no step 5 filter (honest) | | today's +36.4 %, C2 +39.6 % | | the filter weighs 5-9 points |
| 29 | **C2 + ERC** | honest +27.1 % (11 of 14) | **honest +68.3 % (ties +54.9 to +63.8 %; older list +55.4 %); mixed 259 ties +45.5 to +58.8 %** | Sharpe highest in every frame; 2026 -4.6 % | **recommended** |

## 8. Improvements for the operator's approval (nothing changed tonight in `combine`)
1. **State the admission's lookahead on every portfolio figure** (INDEX, `measures.json`, the live expectation): about
   17-20 points at a 20 % fall; judge portfolio rules in the honest frame (`iter28_wf_step6_research.py`'s method:
   step 6 recomputed on the research records cut at each step's date).
2. **The judge of any portfolio rule: walk-forward at one scale, honest frame, paired over rule 4's orders**, the four
   splits as robustness (the halves at their own scale mis-ranked the risk weightings; the lookahead mis-ranked rule 5
   against ERC).
3. **Rule 4: the largest set of admitted strategies no two of which are related**, replacing brief order (`combine.py`
   `choose`, shared code: proof on fixed inputs, the operator's go). Answers topic 74's timeline objection and topic 73.
4. **Rule 2: step 6 without its Calmar check for admission** (reopens A2; only together with 3).
5. **Rule 5: equal risk contribution**, with 3 and 4 (with today's set it only ties; on the honest splits 2 above, 2
   equal against rule 5).
6. **Step 9 for A2-type books** (`run_idea`: a common record when step 5 confirms and step 6 fails on the Calmar alone).
7. **The final test (step 12) on new final coins for the chosen version:** the only independent check left.
8. **Common records for the ~180 confirmed books failing another step-6 check**, to test whether step 6 is needed at
   all once rule 4 keeps the largest set; **step 5 walk-forward** where its window files exist.
9. **Not to adopt:** incumbency, inverse volatility, HRP, tail parity as built, a portfolio volatility target, cluster
   representatives, evidence bars on admission; rule 4's bar stays 0.6 (never above under C2).
