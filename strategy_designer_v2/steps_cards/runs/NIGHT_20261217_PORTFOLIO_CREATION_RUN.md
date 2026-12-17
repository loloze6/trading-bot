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
