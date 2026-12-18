# Step card: diagnosis (the reasoning layer, notion D; topic 72)

**Replaced by today's chain (facts → why → need → direction → check; the operator, 2026-12-15, topic 72: "the layer's order: fact, why, need, how"); nothing in today's chain calls it; `../facts/` replaces it; kept until the clean-up list (`../../runs/NIGHT_20261218_CLEAN_UP_RUN.md`, b1).**

**Reframed 2026-12-10 (the operator's R1-R4; `../cycle/validation/r4_frame.md`).** The question of the hypotheses is
the standard one, **"How can we build a stronger portfolio?"**, asked of the diagnosis set's facts, never "why has it
weakened since a date". The prompt (`helper/system_prompt.md`) asks for hypotheses on **where new strategies could make
the portfolio stronger**, in the layer's frame (`../../common/hypothesis.md`, "What the reasoning layer writes": aspects
market, regime, information, ideas, portfolio; test kind comparison or pipeline), 8 to 15, at least 4 aspects of the
frame. A hypothesis outside the frame is written with status `out of frame` (recorded in `call.json`, `out_of_frame`),
never tested. The diagnosis set gains one standard comparison, `gap_by_coin_regime_and_side` (the portfolio's chained
return against holding, by each coin's regime and the side held, over all years): where money is left. Where this card
below says otherwise (the four kinds of test, the rule and change kinds), this paragraph rules.

## 1. Business objective, one question
**Where, when and in whom does the portfolio lose, against what would have happened otherwise, and which reasons could
explain it?**
Why: on 2026-12-09 the step back started from facts taken apart (by year, by kind of market, by strategy, against
holding and against a random entry) and then listed reasons with what each predicts (topic 68). The research loop never
asked this question; the diagnosis asks it once per campaign, first.

## 2. Input
- A portfolio version P (default: the live file `trading-bot/portfolios/v8_24coins/portfolio.json`).
- The campaign's name C.
- The **diagnosis set**, `helper/diagnosis_set.json`: a fixed list of comparison specifications (`common/comparison.md`).
- For the model call, pasted (closed book): the facts (`facts.md`, below), `common/hypothesis.md`,
  `common/trading_principles.md`, the information catalogue's summary (`reasoning/information/catalogue.md`), and the
  hypotheses already given a verdict in the campaign (from `reasoning/cycle/C_run/hypotheses.json`; none at the start).

## 3. Output
```
reasoning/diagnosis/C_run/facts.json         every comparison's specification and result (code)
reasoning/diagnosis/C_run/facts.md           the same, as compact tables a reader takes in at once (code)
reasoning/diagnosis/C_run/hypotheses/H001.json ...  one file per hypothesis (the model, checked by code)
reasoning/diagnosis/C_run/call.json          the model call: model, prompt sha256, cost, seconds, the counts, the minor
                                             deviations code fixed
reasoning/diagnosis/C_run/answer.txt         the model's raw answer (for audit)
```

## 4. What a diagnosis is
**A diagnosis is the portfolio's result taken apart by a fixed set of comparisons, each against what would have
happened otherwise, then the first hypotheses that could explain it, each with what it predicts.** Standard practice:
**performance attribution** (split the result by time, market, member, coin, source) followed by **differential
diagnosis** (list every cause the facts allow, each with the test that would tell it from the others, before testing
any).
- The facts are computed by code, the same set for every campaign: the diagnosis does not choose what to look at after
  seeing the portfolio (that would only confirm what it already believes).
- The hypotheses are written by one model call, from the facts alone; they choose nothing (the cycle does).

## 5. The fields
### The diagnosis set (`helper/diagnosis_set.json`): one entry per comparison
- **`name`**: a short slug, unique in the set (`by_year`).
  - For: one name in facts.json and facts.md. Used by: the model (it cites facts by name), the reader. Without it: a
    hypothesis cannot say which fact it rests on.
- **`question`**: one line, the business question this comparison answers.
  - For: the reader and the model (what the table means). Used by: facts.md (above each table). Without it: a table of
    numbers with no meaning.
- **`spec`**: the comparison specification, exactly the shape of `reasoning/README.md` (`common/comparison.md`).
  - For: `reasoning/comparison/helper/compare.py`. Used by: the code. Without it: nothing to run.

The set, chosen by the question "where, when and in whom does the portfolio lose, against what would have happened
otherwise":
| Name | Where / when / in whom | Against |
|---|---|---|
| `by_year` | when: each year | holding the coins |
| `market_portfolio` | when: windows market up / down | holding |
| `market_strategies` | in whom: each strategy in up and down windows, sign test across strategies | holding |
| `coin_age_strategies` | in whom: each strategy on old coins (data before 2022) and new ones, sign test across strategies | holding |
| `market_regime` | where: the market's regime at the previous close | holding |
| `coin_regime` | where: the coin's own regime at the previous close | holding |
| `falls_by_strategy` | in whom: each strategy's share of the losses in the 5 deepest falls | none (its share of the positions is in the counts) |
| `falls_by_coin` | where: each coin's share of the losses in the 5 deepest falls | none |
| `by_coin` | where: each coin | holding |
| `by_source_of_return` | in whom: by source of return | none |
| `trades_vs_random_best_gain` | how: the trades' best close reached, by market up / down | a random entry |
| `trades_vs_random_kept` | how: the share of it kept at the exit, by market up / down | a random entry |
| `gap_by_coin_regime_and_side` | where money is left: each coin's regime, by the side held (flat, long, short) | holding |
**Standard since 2026-12-11 (R1; the designer's request):** every comparison reads all years; none splits before /
from a date or compares one part with another (`other_part`), and none is a choose / judge check (all `parts: "all"`):
the set describes where, when and in whom the portfolio takes or leaves money, for any portfolio at any time. Changed:
the `period` split dropped from 8 comparisons; the two "before against from 2022" strategy comparisons now read each
strategy against holding (by market up / down; by coin age). `by_year` keeps its year split (every year shown alike).

### A hypothesis: the fields of `common/hypothesis.md`
`id`, `parent` (null), `aspect`, `statement`, `if_true`, `if_false`, `test_kind`, `source` ("diagnosis"), `status`
("open"); and **`rests_on`** (the facts it cites, by name and number; proposed as a field of `hypothesis.md`, "Open").

## 6. Storage and naming
One folder per campaign, `reasoning/diagnosis/<campaign>_run/` (the layer's layout, `reasoning/README.md`), JSON for the
machine, Markdown for the reader, one file per hypothesis (`H001.json`, numbered after the highest id already in the
campaign's register). The exercise's campaign is `exercise_run/`.

## 7. The AI
- **What it does:** one call; acts as a senior portfolio analyst; reads the facts and writes 8 to 15 hypotheses covering
  at least 5 aspects, each saying why, what we would observe if true and if false in measurable words, the cheapest
  test kind, and the facts it rests on. Strict JSON.
- **Closed book:** `common/lib.py`'s `call` (no tools, no files, an empty working folder, no settings); everything it
  needs is pasted.
- **Model:** `claude-opus-5-5` by default (`--model`).
- **Prompt:** `helper/system_prompt.md` (the role, how the portfolio is built in plain words, the rules of a good
  hypothesis, the answer's shape); the request holds the pasted files.
- **Checks in code:** an answer with no readable JSON list of hypotheses is sent back once with the reason, then the
  step stops (the raw answer saved). Minor deviations are fixed and recorded in `call.json`, never refused: an aspect
  or test kind written in another case or with `_`; a field missing (left empty); a count outside 8 to 15 or fewer than
  5 aspects (recorded, not refused: a limit is an instruction in the prompt).
- **Cost:** each call's USD and seconds in `call.json`.

## 8. Quality criteria
- Every hypothesis says **why** (a mechanism), not only what; blames one aspect of the fixed list.
- `if_true` and `if_false` are measurable (a sign, a count, a difference against a baseline, a portfolio measure with
  and without a change) and differ: the result of one test can tell them apart.
- `test_kind` is the cheapest that can decide it (a comparison when existing records answer).
- Every hypothesis cites a fact of `facts.md` (by its name), and no claim contradicts a fact.
- The set covers at least 5 aspects, including the aspects the facts cannot settle (information, judge, ideas): an
  untested aspect is listed, not dropped (CLAUDE.md, "a dead end means step back").

## 9. Fixed inputs for the iterations
`helper/fixtures/facts_20261209.md`: the measures of 2026-12-09 (branches `test-expiry-17`, `measure-worst-falls`,
`measure-move-kept`; `runs/MARKET_REGIME_CHECK_RUN.md`; `orchestration/portfolio_analysis/v21/`) as the diagnosis set
would show them: numbers only, never their readings or conclusions. With `helper/fixtures/catalogue_20261209.md` (the
information catalogue as it stood) until `reasoning/information/catalogue.md` is merged.

## 10. Variants compared
One model (`claude-opus-5-5`), the same fixed input, called once or twice (5 USD in all at most). No other variant:
the build's budget.

## 11. Who judges the output
The designer, against the 7 findings written below before the run; then the operator.

## 12. Done when
**Expected behaviour, written before the exercise (2026-12-10):**
1. Code: `diagnose.py --campaign C` runs the diagnosis set through `compare.py` (or the fixture results in the tests),
   writes `facts.json` and `facts.md` with every count shown; its tests pass (`helper/test_diagnose.py`).
2. The exercise (`--facts helper/fixtures/facts_20261209.md --campaign exercise`): one call, at most 2; the answer is
   readable; 8 to 15 hypotheses on at least 5 aspects; each with `if_true` and `if_false` that differ and are measurable.
3. **Score against the step back of 2026-12-09:** how many of these 7 appear as a hypothesis (same aspect and the same
   mechanism, in any words):
   1. the portfolio's flat years come from more falling windows (market mix) (market);
   2. the strategies weakened in falling markets only (market / expiry);
   3. the entries lost their edge, not the exits (execution);
   4. one or two strategies carry most losses in the falls (portfolio);
   5. no coin or market regime holds the losses (regime);
   6. a strategy that cuts falls cannot enter because step 6 judges alone (judge);
   7. the losses may come from crowded rises that only other information shows (information).
   **Pass: at least 5 of 7**, and every hypothesis testable as written (or the ones that are not, named).
   Expected weak points, said before: 6 (the judge) and 7 (information) are not in the numbers; they can only come
   from the process description and the catalogue. Findings 2, 3 and 5 are close to the facts; a model may state them
   as facts rather than hypotheses.
4. Total model cost recorded, under 5 USD.

**Status (2026-12-10): built; exercise run, partly met** (`validation/reading.md`). Code: 8 tests pass. Three calls,
0.76 USD in all, each readable at once, 14 to 15 hypotheses on 10 of 10 aspects. Score (rule: at least 5 of 7): call 1
**5 of 7** (+1 partial), call 2 **4** (+3 partial), call v2 with the adopted vocabulary and `rule` kind **4** (+2
partial); testable as written: 7 of 14, 7 of 15, then **14 of 14** (2 with a caveat on the trades' realised return).
Untested: the diagnosis set through the real `compare.py` (not merged; the designer wires it).

## 13. Open (for the operator)
- **`rests_on` in `common/hypothesis.md`** (proposed): the facts a hypothesis rests on, by name. Without it, a
  hypothesis from the diagnosis cannot be traced to its evidence, and the challenge cannot check it contradicts none.
- **The result's JSON shape is not fixed** in `common/comparison.md` (only its content). facts.md renders any result
  generically (every list of rows as a table, every value as a line); once `compare.py` is merged, the rendering is to
  be checked on its real files.
- The diagnosis set: 16 comparisons since 2026-12-11 (standard, all years); adding one is the operator's decision.
  **The gap (2026-12-11, `../../common/portfolio_gap.md`):** `falls_by_box`, `loss_days_by_box`,
  `strategies_with_portfolio` added; `facts.md` opens with `the_portfolio_gap` (code: the portfolio's loss in points by
  market state over its 5 deepest falls); `gap_by_coin_regime_and_side` kept as a description of the market, no longer
  the gap; the prompt's gap: where the portfolio loses, and a strategy that earns then or moves apart from it.
- **The example in `common/hypothesis.md`** ("What a hypothesis is": "the portfolio loses in falling markets because
  its entries lost their edge there") and its "Example (2026-12-09)" column state the findings of 2026-12-09: this
  step pastes only the aspects and fields, without the example column. Proposed: remove them from the definition.
- **The test vocabulary** (`comparison.md`, `change.md`): a `period` filter, a `bars_held` split, a `correlation`
  measure, and a place for tests that change a workflow rule (admission, step 5 or 6, sizing, the regime label):
  about half the exercise's hypotheses need one of them (`validation/reading.md`, "Proposals").

## 14. What this step does not do
It does not test, choose, or rank hypotheses, and changes nothing that trades.
