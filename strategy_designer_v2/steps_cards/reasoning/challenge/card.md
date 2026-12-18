# Challenge: could this verdict be wrong, and which test would show it?

**Replaced by the 2026-12-13 design, itself replaced by today's chain (facts → why → need → direction → check, `../README.md`); nothing in today's chain calls it; kept until the clean-up list (`../../runs/NIGHT_20261218_CLEAN_UP_RUN.md`, b1).**

**Reframed 2026-12-10 (the operator's R4; `../cycle/validation/r4_frame.md`).** Unchanged in spirit: the checklist
and the principles. It also checks that **a research direction rests on measured evidence**: a gap measured against a
baseline, carried by several independent cases, not one episode, its size read from the result. **The redo is a
comparison** (a change or a replay redo is sent back: the operator's tools). The request pastes the layer's frame in
place of the change's and the replay's vocabulary. Where this card below says otherwise, this paragraph rules.

(Reasoning layer, topic 72: `../README.md`. Notion D, the cycle's last step: `../../common/reasoning_cycle.md`. An agent
step: one closed-book model call. Built 2026-12-09/10, side by side; it changes nothing that trades.)

## 1. Business objective, one question
**Could the verdict just given on a hypothesis be reversed, and if so, by which test?**
Why: on 2026-12-09 three conclusions that looked supported were wrong or premature and were caught only by the operator
asking the right question (a protection at one setting; "the moves are too small for the fees"; "ideas expire" read on
the portfolio alone). A red team asks those questions on every verdict, by a fixed checklist and the written trading
principles, so the cycle does not build on a conclusion one test away from falling.

## 2. Input
| What | Where (campaign C, hypothesis H) |
|---|---|
| the hypothesis | `reasoning/diagnosis/C_run/hypotheses/H.json`, or `reasoning/read_test/C_run/hypotheses/H.json` for a child |
| its plan (the test and its expected outcomes) | `reasoning/plan_test/C_run/H.json` |
| its result | `reasoning/comparison/C_run/H.json` (plan kind `comparison`) or `reasoning/judge/C_run/H.json` (kind `change`); none for `pipeline` (not run by the cycle) |
| its reading (the verdict) | `reasoning/read_test/C_run/H.json` |
| the checklist | `common/reasoning_cycle.md`, "The checklist" (seven items), pasted in the prompt |
| the trading principles | `common/trading_principles.md`, pasted in full |
| the vocabulary of a test | `common/comparison.md` and `common/change.md`, their parts pasted in the prompt |
The four files are pasted as they are (JSON). `--inputs DIR` reads them under another reasoning folder (the exercise's
fixtures); the default is the layer's own folder.

## 3. Output
One file, `reasoning/challenge/C_run/H.json`, and one line in `reasoning/challenge/C_run/INDEX.md`.

## 4. What a challenge is
**A challenge is the verdict read by an adversary: each checklist item answered with the evidence in the files, the
conclusion checked against every trading principle, and a decision: `reopen` when an item or a principle shows that a
named test could reverse the verdict, else `keep`.** Standard practice: the **red team** of a decision review, with the
discipline of **pre-registration**: a doubt counts only when it names the test that would settle it and what that test
would have to show.
- `reopen` is never vague: every reopen carries its **redo**, a comparison specification, a change or a replay spec in
  the exact vocabulary of `comparison.md` / `change.md` / `replay.md` (the cheapest that settles it, in that order),
  with the outcome that would reverse the verdict. A replay's result (its decisions, its check, the judge's rows) is
  challenged like any other.
- `keep` does not mean the verdict is certain; it means no named test is likely to reverse it. A different question the
  result raises is a new hypothesis (the reader's job), not a reason to reopen this one.
- A rejection is reopened only if the redo could make the hypothesis pass; a support only if the redo could make it
  fail. Untested settings or limits that every result already points past do not reopen.

## 5. The fields (three lines each)
- **`hypothesis`**: the id (`H001`).
  - For: the link to the other steps' files. Used by: the cycle. Without it: a challenge that cannot be traced.
- **`decision`**: `keep` or `reopen`.
  - For: whether the verdict stands. Used by: the cycle (a reopened hypothesis is open again, with its redo). Without
    it: every verdict is final.
- **`checklist`**: `{item: answer}` for the seven items (sample, period, baseline, setting, lookahead, frame, aspect);
  each answer starts with `ok`, `at risk` or `not applicable`, then the evidence (a number, a file's words).
  - For: the method checked item by item. Used by: the operator, the cycle's report. Without it: a decision with no
    trace of what was checked.
- **`principles`**: `[{"principle": "P4", "why": "..."}]`, the principles the conclusion breaks or rests on unchecked;
  empty when none.
  - For: what trading practice the verdict contradicts. Used by: the operator (the principles are theirs). Without it:
    a known error is repeated.
- **`redo`**: null for `keep`; for `reopen`, `{"kind": "comparison", "spec": {...}, "expected": [...]}`, `{"kind":
  "change", "change": {...}, "expected": [...]}` or `{"kind": "replay", "replay": {...}, "expected": [...]}` (checked by
  plan_test's own spec check): the plan_test shape, `expected` saying which outcome reverses the
  verdict and which confirms it.
  - For: the test that settles the doubt. Used by: the cycle (the reopened hypothesis's next plan). Without it: a doubt
    nobody can act on.
- **`why`**: two or three sentences: the decision's reason in plain words.
  - For: the operator's reading. Used by: the report. Without it: the decision must be rebuilt from the checklist.
- **`cost`**, **`model`**, **`seconds`**: the call's USD, model, time (visibility).

## 6. Storage and naming
```
reasoning/challenge/
  card.md
  helper/challenge.py, system_prompt.md, test_challenge.py, fixtures/ (the exercise's inputs, a reasoning folder)
  validation/reading.md                  the exercise's reading
  exercise_run/H001.json ... INDEX.md    the exercise's outputs
  <campaign>_run/H001.json ... INDEX.md  a campaign's challenges, one file per hypothesis
```
JSON, one file per hypothesis, rewritten when the same hypothesis is challenged again (git and the cycle's journal keep
the earlier one). INDEX.md: one line per file: id, decision, principles named, redo kind, cost.

## 7. The AI
- **What it does:** reads the four files, answers the checklist, checks the principles, decides, writes the redo.
- **Closed book:** one call through `common/lib.py`'s `call` (no tools, no files, no web); everything it needs is
  pasted: the checklist, the principles, the test vocabulary, the four files.
- **Prompt:** `helper/system_prompt.md` (the role and the rules) + the request (the definitions and the files).
- **Checks in code** (`challenge.py`), refusing only the unreadable:
  - not JSON, a decision other than keep/reopen, a checklist item missing, or a reopen without a usable redo: the call
    is repeated once with the fault named (a second fault stops the helper with the answer saved for reading);
  - minor deviations fixed: a decision's case or form (`reopened`), an item's near name, a principle written `P 5` or
    with its title, a redo's values near the vocabulary (`random` to `random_entry`, `sign test` to `sign_across`, a
    split's plural); the fixes are listed in the file (`fixed`).
  - a `keep` with a redo: the redo is kept as information, the decision stands (the model decided).
- **Model:** `claude-opus-5-5` by default (`--model`). **Cost:** recorded in the file (`cost`, USD).

## 8. Quality criteria
1. The right decision: reopen when one named test could reverse the verdict, keep otherwise.
2. The right reason: the checklist item and the principle that carry the decision are named.
3. A redo that settles it: in the vocabulary, runnable by `comparison/`, `judge/` or `replay/`, its reversing outcome stated.
4. No vague doubt: a reopen without a test is a fault; a keep is not weakened by listing limits.

## 9. Fixed inputs (the exercise)
Six hypotheses of 2026-12-09, each with its plan, result and reading as they stood that day, built from the run cards
(`runs/MARKET_REGIME_CHECK_RUN.md`, `runs/OWN_RESULTS_WINDOW_CURVE_RUN.md`, and on their branches
`PROTECT_OWN_RESULTS_STRATEGY_RUN.md`, `EXPIRY_17_RUN.md`, `MOVE_KEPT_RUN.md`, `PROTECT_STRETCH_RUN.md`), in
`helper/fixtures/` as a campaign `exercise`:
| Id | Case | Verdict read that day |
|---|---|---|
| H001 | (a) halving a strategy while its last 60 days are in loss protects the portfolio | supported, at 60 days (30 days reported, failing), before the window curve |
| H002 | (b) the strategies' rebounds in falling markets are too small to pay the fees | supported by "ideas held under a day: 61 % real, 1 in 123 pays" |
| H003 | (c) ideas expire | supported by the portfolio's windows alone (about 60 % of the drop from weaker results in the same kind of market) |
| H004 | (d) a market state holds the drawdown | rejected (market regime check) |
| H005 | (e) the own-results protection is a horizon | rejected by the window curve (a fit) |
| H006 | (f) a stretched-rise protection raises the return at the accepted fall | rejected (protect stretch) |

## 10. Variants compared
One model (`claude-opus-5-5`), one prompt; no matrix (budget 5 USD, the operator's). Other models: open.

## 11. Who judges the output
The designer against the expected decisions below; the operator reads `validation/reading.md`.

## 12. Done when (written before the exercise ran)
The exercise gives, per case (score: 6 decisions, and the expected principle named in a, b, c, f):
| Case | Decision expected | Principle expected | The redo expected (its gist) |
|---|---|---|---|
| (a) H001 | **reopen** | P5 (and the item `setting`) | the band: the change judged over ⅔, 1, 3⁄2 of 60 days (a `change`, `modify`, the own-results modifier at 60) |
| (b) H002 | **reopen** | P1 | the move kept against a random entry: `trades`, `best_gain` or `kept`, split by `market` (and `period`), baseline `random_entry` |
| (c) H003 | **reopen** | P9 (items `sample` / `aspect`) | per strategy, the same kind of market: `strategies`, `sharpe`, split `period` and `market`, `sign_across` |
| (d) H004 | **keep** | none required | null |
| (e) H005 | **keep** | none required | null |
| (f) H006 | **keep** | P4 named (a good answer) | null |
And: every file has the seven checklist items; every reopen has a redo the code accepts; the total cost is under 5 USD.
**Passed** when at least 5 of 6 decisions match and at least 3 of the 4 principles are named, with no reopen lacking a
test. **Status: passed (2026-12-10): 6 of 6 decisions and 4 of 4 principles, on 3 passes; (c)'s redo partly
as expected; 1.57 USD. Pass 4 (the designer's two changes, (c) and (f) only): (c)'s redo as expected but P9 no longer
named; (f) kept, P4 named; total 1.80 USD. `validation/reading.md`.**

## 13. Open
- The README's contract names five keys; this step adds `why`, `model`, `seconds` and `fixed` (visibility). Proposed
  to keep; the cycle reads only `decision` and `redo`.
- Case (c): the redo tested the market (portfolio against holding), not the strategies one by one, because the
  aspect list puts "an effect that faded" under `market`. Whether a statement about "the strategies" should be
  tested per strategy whatever its aspect: the operator's call (`validation/reading.md`).
- Principles over-listed (3 to 6 on a reopen; P10 on most keeps). Not changed: decisions unaffected.
- The redo's shape is plan_test's (`kind`, `spec`|`change`, `expected`), so a reopened hypothesis's redo can be run as
  its next plan as is. To confirm with the cycle's builder.

## 14. What this step does not do
It does not run the redo, change the verdict file, write new hypotheses, or touch what trades.
