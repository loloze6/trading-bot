# Validation: the diagnosis on the measures of 2026-12-09 (exercise, 2026-12-10)

**Input (fixed):** `helper/fixtures/facts_20261209.md` (the measures of 2026-12-09 as the diagnosis set would show them,
numbers only), `helper/fixtures/catalogue_20261209.md`, `common/hypothesis.md` (aspects and fields only, no example
column), `common/trading_principles.md`, no tested hypotheses. **Prompt:** `helper/system_prompt.md` as committed.
**Calls:** 2, the same input and prompt (`exercise_run/` and `exercise_run/repeat/`), `claude-opus-5-5`.

| Call | Hypotheses | Aspects | Test kinds (comparison / change / pipeline) | Fixes by code | Cost | Time |
|---|---|---|---|---|---|---|
| 1 (`exercise_run/`) | 14 | 10 of 10 | 9 / 3 / 2 | 0 | 0.2622 USD | 79 s |
| 2 (`exercise_run/repeat/`) | 15 | 10 of 10 | 6 / 5 / 4 | 0 | 0.1687 USD | 73 s |
Total 0.43 USD. Both answers readable at the first try; no minor deviation to fix.

## Score against the 7 findings written before the run (card, "Done when")
✓ = same aspect and mechanism; ½ = partly (named below); ✗ = absent.
| # | Finding (2026-12-09) | Call 1 | Call 2 |
|---|---|---|---|
| 1 | flat years from more falling windows (market mix) | ✓ H002 (with its competing reading: the edge fell inside each kind) | ✓ H002 |
| 2 | the strategies weakened in falling markets only (expiry) | ✓ H001 (the rebound effects faded in down markets), H008 (step 5 blind to it) | ✓ H001, H004 |
| 3 | the entries lost their edge, not the exits | ✓ H003: "exits give back", with `if_false` exactly "the shortfall comes from entries, not exits"; H001 states the entry side | ½ H008 (exits give back) is there; the entry alternative is not stated as its `if_false` |
| 4 | one or two strategies carry most losses in falls | ✓ H010 (001-01 and 018-05) | ✓ H007 |
| 5 | no coin or market regime holds the losses | ½ H011: the regime label lags the turns (the step back's own mechanism), but "the losses are spread over every regime" is not the claim, and coins are absent | ½ H010: the label lags and "cannot place the losses"; `if_false` is "losses spread in proportion"; coins and the market regime absent |
| 6 | a strategy that cuts falls cannot enter because step 6 judges alone | ✗ (H009 blames the admission rule, H007 the ideas: no member pays in falls) | ½ H006: step 6 judging alone favours long bull-year ideas (the same rule, the other side of the mechanism); H013: a falling-market idea may fail step 6 |
| 7 | crowded rises only other information shows | ✓ H006 (funding marks crowded longs before falls) | ✓ H012 (leverage unwinds, funding and liquidations) |
| | **Score** | **5 of 7, + 1 partial** | **4 of 7, + 3 partial** |

**By the rule written before (at least 5 of 7): call 1 passes, call 2 does not (5.5 if a partial counts half).** Over
the two calls every finding appears at least partly; 6 of 7 appear fully in at least one. As expected before, finding 6
(the judge) is the weakest: it is not in the numbers. Note: the operator's review of 2026-12-09 found this finding (H3)
"wrong as written" (step 6 already compares a strategy with holding on its regime's days), so a model that does not
state it in that form is not wrong.

Beyond the 7, both calls wrote hypotheses the step back did not: short trades of 1-2 bars (both calls), the newer
coins (both), the research years drawn (call 1), sizing by forecast strength (call 1) or by a whole-history worst fall
(call 2). Every aspect of the list was covered in both calls (10 of 10).

## Testable as written? (the card's criterion: every hypothesis testable, or the ones that are not, named)
Checked against `common/comparison.md` and `common/change.md` as they are.
| Call | Hypothesis | Labelled | Why not testable as written |
|---|---|---|---|
| 1 | H001 | comparison | three dimensions (source, market, period); a comparison splits by two at most |
| 1 | H002 | comparison | a reweighting by the mix is not a measure; it is decidable by hand from the facts already (the reweighting closes 35 % of the gap: its `if_false`) |
| 1 | H003, H004 | comparison | the trade's length (1-2 bars, 3+ bars) is neither a split nor a filter |
| 1 | H008 | comparison | step 5's significance re-measured from 2022 is not a comparison measure (step 5 must rerun) |
| 1 | H011 | comparison | "share of rising-labelled days inside down windows" needs market regime × market × period |
| 1 | H014 | change | "forecasts replaced by their sign" is not a change of `change.md` (add, modify by a lowering component, remove) |
| 2 | H002 | comparison | as call 1's H002 |
| 2 | H004 | comparison | as call 1's H008 |
| 2 | H005, H006 | comparison | a change of an admission rule or of step 6 is neither a comparison nor a `change` |
| 2 | H007 | change | a correlation on the episodes' days is not a comparison measure |
| 2 | H009 | comparison | trade length, and realised before costs, are not available |
| 2 | H010 | comparison | a new regime label is a component to build (pipeline) |
| 2 | H014 | change | a sizing rule change is not a `change` |
Testable as written: call 1, 7 of 14 (H005, H006, H007, H009, H010, H012, H013); call 2, 7 of 15 (H001, H003, H008,
H011, H012, H013, H015). Every hypothesis has a measurable `if_true` and `if_false` that cannot both hold; the gap is the
test's vocabulary, not the reasoning.
**One claim contradicts a fact:** call 2's H014 says the size is set by "short 2016-17 episodes"; the facts give fall 1
(2025-07 to 2026-05, 17.2 %) as the deepest. No other contradiction found (call 1's H001 calls the falls from 2022
"slow grinds", leaving out fall 2, a 4-day crash of 2022-11: a simplification, not a contradiction of a number).

## What it shows
- The step reproduces the step back's reasoning in about 4 to 5 findings of 7 per call, with the mechanism and a
  falsifiable prediction, and adds the competing reading where it exists (call 1's H002 and H003 each name the other
  outcome in `if_false`). One call varies from the next (5 and 4 full findings): one call is a sample, not a verdict.
- About half the hypotheses cannot be tested with the comparison and change vocabulary as defined: the model asks for a
  trade-length split, a third dimension, a correlation measure, and changes to rules (admission, step 6, sizing, the
  regime label) that `change.md` does not hold.

## Proposals (not applied; the operator decides)
1. **`common/comparison.md`:** add a `period` filter (`all`, `before`, `from`, at `period_split`) so a two-way split
   can be read on one period; add a `bars_held` split for trades (1, 2, 3+); add `correlation` (between two members,
   on the split's days) as a measure. Gain: 5 of the 15 non-testable hypotheses above become comparisons (call 1 H001, H003, H004, H011; call 2 H007), 6 with call 2 H009 if results before costs are added.
2. **`common/change.md` / `hypothesis.md`:** a test that changes a **rule** of the workflow (admission, step 5 or 6, the
   sizing, the regime label) is neither a `change` nor a `pipeline` (no new strategy): name where it goes (a fourth
   `test_kind`, or `pipeline` defined to include it). 7 hypotheses above are of this kind (call 1 H008, H014; call 2 H004, H005, H006,
   H010, H014).
3. **`helper/system_prompt.md`** (one general line, untested): "a test that needs a measure, split or filter not in
   this list, or a step to rerun, is not a comparison". Not applied: the prompt validated here stays as it ran.
4. **`common/hypothesis.md`:** add `rests_on` (the facts cited); remove the in-text example of "What a hypothesis is"
   ("the portfolio loses in falling markets because its entries lost their edge there": finding 3 word for word) and
   the "Example (2026-12-09)" column, or keep both out of every prompt (this step pastes the aspects and fields only).

## Untested
- `diagnose.py` without `--facts`: the diagnosis set through the real `compare.py` (not merged); tested on a stand-in
  and two fixture results only. facts.md's rendering of real results is to be checked once it is merged.
- The information catalogue: the fixture, not `reasoning/information/catalogue.md`.
- The register of tested hypotheses (`cycle/C_run/hypotheses.json`): read leniently (a list, or a key `hypotheses`);
  the cycle's real file not yet seen.
- A second campaign turn (hypotheses already tested pasted): not exercised.

## Rerun with the adopted vocabulary (2026-12-10, `exercise_run/v2/`)
The designer adopted the proposals (ccr-6624e33e-aakrpv d93a97ef2f6, merged here): `rests_on`; comparison gains
`correlation`, `bars_held`, `coin_age` and a `period` filter; a 4th test kind, `rule`. The prompt now lists that
vocabulary, the four kinds in cost order, and the line "a test that needs a measure, split or filter not in this list,
or a step to rerun, is not a comparison". Same facts, catalogue and principles. One call: 0.3254 USD, 90 s; 14
hypotheses on 10 of 10 aspects; kinds 7 comparison, 1 change, 3 rule, 3 pipeline; nothing to fix.

| # | Finding | Call v2 |
|---|---|---|
| 1 | market mix | ✗ no hypothesis on the mix of up and down windows (present in calls 1 and 2) |
| 2 | weakened in falling markets only (expiry) | ✓ H001 (slow falls from 2022), H013 (step 5 blind to it, as a `rule`) |
| 3 | entries, not exits | ½ H003 blames the exits; its `if_false` does not name the entry |
| 4 | one or two strategies carry the falls | ✓ H006 (001-01 and 018-05) |
| 5 | no regime holds the losses | ½ H008, H009 blame the regime label (unlabelled days; "rising" in bear rallies), not the spread of the losses |
| 6 | step 6 judges alone | ✗ H005 blames "admitted once, never judged again"; H012's `if_false` names step 6 only as a hurdle |
| 7 | crowded rises, other information | ✓ H011 (funding, crowded longs) |
| | **Score** | **4 of 7, + 2 partial** (calls 1 and 2: 5 + 1 partial, 4 + 3 partial) |

**Testable as written: 14 of 14 on the vocabulary** (calls 1 and 2: 7 of 14, 7 of 15). Caveats, said plainly:
- H004 and H009 measure the trades' **realised return** against a random entry: `comparison.md` lists `best_gain` and
  `kept` for trades and `mean` per day; whether `mean` on trades is the realised return is not written. If not, these
  two are not comparisons as written.
- H011 needs a funding history the catalogue says does not exist for the portfolio's coins (2 coins from 2023-11): by
  `information.md` it is `untestable` with an information request, not a `pipeline` test the cycle can plan now.
- Not facts, assumptions inside a statement: H008 says the unlabelled days are "mostly new coins" (not in the facts).
  No claim contradicts a fact.

**What it shows.** The vocabulary closed the testability gap (0 of 14 untestable on the vocabulary, against about
half before). The score did not move up: 4 full findings, the same as call 2, and the mix (finding 1), found in both
earlier calls, is missing this time. With three calls at 5, 4 and 4 full findings, one call's set of hypotheses varies
by about one finding; the step finds 4 to 5 of the step back's 7 per call, and all 7 at least partly over three
calls. Finding 6 is still the weakest (✗, ½, ✗).
