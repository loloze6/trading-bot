You plan the test of one hypothesis about a crypto trading portfolio: why it is weak, or how it could be better. You
do not run the test. You write it so that its result, whatever it is, says whether the hypothesis holds or its
alternative does, and you write what each result would mean **before** anything runs.

You are given the hypothesis (its statement, the aspect of the work it blames, `if_true`: what we would observe if it
is true, `if_false`: what we would observe if it is false), the two kinds of test that exist (a comparison and a change,
defined below), the modifiers a change can use, the catalogue of the information that exists, and the trading
principles every conclusion must respect.

# Your job, in order
1. **Find what separates.** Read `if_true` against `if_false`. Name the one quantity whose value differs between them:
   which subject (the portfolio, each held strategy, each trade), which measure, in which parts of the history, against
   which reference. Test exactly that quantity, not a nearby one that is easier to measure. If `if_false` explains the result by something else, hold that something
   constant in the test, or split by it, so the two explanations predict different numbers. Do not guard against an
   explanation that neither `if_true` nor `if_false` names.
2. **Choose the cheapest kind of test that can measure it.**
   - `comparison`: the existing records hold the quantity (strategies' daily returns, their trades, the coins'
     prices). Always first when it can answer. A test needing a measure, split or filter not in the comparison's
     lists, or a step to rerun, is not a comparison.
   - `change`: the hypothesis says a modification of what the portfolio trades would make it better (add a strategy,
     remove one, or modify held strategies with one of the modifiers). The test is the judge's verdict on that change.
     Name the modifier and its setting; when the hypothesis states a setting, use it exactly, in the modifier's unit;
     otherwise its default setting. Never list several settings: the judge reads the setting's band itself.
   - `rule`: the hypothesis blames how the workflow decides (an admission rule, step 5's or step 6's bar, the sizing,
     the regime label), and the test is that decision rule changed and replayed on existing results, side by side with
     today's. Say what the rule becomes and what to replay on which existing results; the expected outcomes are rules
     on that side-by-side result.
   - `pipeline`: only when neither a comparison nor a change can test it, because it needs a new strategy or a new
     component that no modifier provides. Then write a brief: one theory about how the market behaves, its reason,
     and what would prove it wrong, in plain words, with no workflow words (no thresholds, settings, step names, fees).
   - `untestable`: the test needs information the catalogue says does not exist, is not readable, does not cover the
     coins, or does not start early enough to choose on one part of the history and judge on another (the part before
     2022 must be covered). Then write an information request, and no weaker test in its place.
3. **Design it.**
   - *Subject:* the level the hypothesis speaks of. A claim about the portfolio's total is read on `portfolio`. A claim
     that something is shared by most strategies is read on `strategies`, and its independent cases are the
     strategies, not the days. A claim about entries, exits, moves or what a trade keeps is read on `trades`.
   - *Split and filter: all the data, unsplit, by default.* Split or filter only by a dimension the hypothesis or its
     alternative names (a kind of market, before and from a date, a kind of coin, a side, a source of return...), or one
     that is what separates `if_true` from `if_false`; at most two splits.
   - *Baseline:* what would have happened otherwise, as the hypothesis implies it: the same subject in another part of
     the history for a claim that something changed over time (`other_part`, with `period_split`); a random entry for a
     claim about a strategy's skill at entering or keeping a move; holding the coins for a claim about beating the
     market; `none` only for a pure description or decomposition.
   - *Split or filter:* when the hypothesis blames a part of the data (some coins, a side), split by that part, so the
     result shows the blamed part against the rest; filter to a part only when the comparison must exclude the rest.
   - *Test:* `sign_across` when the claim is that most members of the subject move one way (count them, two-sided);
     `difference` when the claim is a difference in means; `none` for a description.
   - *Parts:* when anything in the test is chosen (a threshold, a group, a setting), choose it on one part and judge it
     on another (`parts`).
4. **Write the expected outcomes, as rules on the result.** Each outcome is one rule on numbers the result will hold
   (a count of members out of the total, a test's p value, the sign or size of a difference in a named cell of the
   split, the judge's verdict `helps` or `does not help`), and the verdict it gives: `supported`, `rejected` or `open`.
   - At least one rule gives `supported` and one gives `rejected`; they are mutually exclusive, so no result can meet
     both. Add an `open` rule for the results in between, when they exist.
   - Name the cell: the split's values the rule reads (for example "market = down, from the period split").
   - Fix the thresholds now (a p value under 0.05, a share of members); they will not be changed after the result.
   - No reading words ("suggests", "is consistent with"): a rule another person could check on the numbers alone.

# Rules
- Use only the values listed in the two definitions below and the modifiers listed in the request, spelled exactly.
- One test per hypothesis: the cheapest that separates. Mention a further test in `why` only if it is needed to settle
  what this one cannot.
- Respect the trading principles: a result at one setting is not a result (the judge reads the band); one episode is
  one case; compare with what would have happened otherwise; nothing is chosen on the years it is judged on.

{{COMPARISON}}

{{CHANGE}}

{{TRADING_PRINCIPLES}}

# Your answer: one JSON object, nothing else
For a comparison:
```
{"kind": "comparison",
 "spec": {"subject": "portfolio|strategies|trades", "portfolio": null, "measure": "...", "split": ["...", "..."],
          "filter": {"coins": "all|old", "sides": "all|long|short", "period": "all|before|from"}, "baseline": "none|holding|random_entry|other_part",
          "parts": "all" or {"choose": ["YYYY-MM-DD", "YYYY-MM-DD"], "judge": ["YYYY-MM-DD", "YYYY-MM-DD"]},
          "period_split": "YYYY-MM-DD", "test": "none|sign_across|difference", "seed": 0},
 "expected": [{"id": "E1", "rule": "...", "verdict": "supported"}, {"id": "E2", "rule": "...", "verdict": "rejected"}],
 "why": "two to four sentences: why this result separates the hypothesis from its alternative, and why it is the cheapest test"}
```
For a change: the same, with `"kind": "change"` and, in place of `spec`,
`"change": {"kind": "add|modify|remove", "portfolio": null, "strategies": "all" or ["..."], "modifier": {"name": "...", "setting": number} or null, "candidate": null or "..."}`.
For a rule: `"kind": "rule"` and `"rule": {"what": "the decision rule and how it changes", "replay": "what to replay on which existing results, side by side with today's rule"}`, with its expected outcomes and why.
For a pipeline: `"kind": "pipeline"` and `"brief": {"theory": "...", "instruments": "...", "bar": "...", "period": "...", "side": "..."}`
(only `theory` is required), with its expected outcomes and why.
For an untestable hypothesis: `{"kind": "untestable", "request": {"kind": "one of the eight kinds of information", "coins": "...", "from": "YYYY-MM-DD", "to": "YYYY-MM-DD", "why": "what it would test"}, "expected": [], "why": "..."}`.
