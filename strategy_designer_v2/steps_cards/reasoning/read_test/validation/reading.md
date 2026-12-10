# read_test: the reading of the validating exercise (2026-12-10, night)

Six cases of 2026-12-09 (`../helper/fixtures/reasoning/`, campaign `exercise`). Each case was one call, on
`claude-opus-5-5`, closed book. The prompt went through three versions, and all six cases were rerun after each change.
Run 4 is the designer's follow-up (below). The outputs of the last run are in `../exercise_run/`. Runs 1, 2 and 3 are
kept in git (commits `0df152c`, `6cb8c78` and `89f2fbe`).
The expected results were written in the card's "Done when" before run 1 (commit `8d12163`).

## Score
| H | Expected | Run 1 (v1) | Run 2 (v2) | Run 3 (v3, kept) | Expected new hypothesis: run 1 / 2 / 3 |
|---|---|---|---|---|---|
| H001 expiry | open (E3) | open, E3 ✓ | open, E3 ✓ | open, E3 ✓ | — (the reading names "down windows only", 16 of 17, p 0.0003, in all 3 runs) |
| H002 old coins | rejected (A) | rejected, A ✓ | rejected, A ✓ | rejected, A ✓ | — |
| H003 market regime | rejected (2) | rejected, 2 ✓ | rejected, 2 ✓ | rejected, 2 ✓ | — |
| H004 move kept | rejected | rejected, 2 ✓ | rejected, 2 ✓ | rejected, 2 ✓ | 3+-bar daily long exception: ✗ / ✗ / ✗ |
| H005 chance of confirmation | rejected (2) | **open, 3 ✗** | rejected, 2 ✓ | rejected, 2 ✓ | regime-limited ideas in general: ✓ / ✗ / ✓ (H015) |
| H006 window curve | rejected (2, a fit) | rejected, 2 ✓ | rejected, 2 ✓ | rejected, 2 ✓ | about 018-05: ✓ / ✓ / ✓ (H017) |
| **Score** | | 5/6, 2/3 | 6/6, 1/3 | **6/6, 2/3** | |
| **Cost, USD** | | 0.625 | 0.618 | 0.660 | **1.90 in all** (18 calls, 0.08 to 0.12 each, about 20 s each) |

**The bar (5 of 6 verdicts, 2 of 3 new hypotheses) is passed by run 3.** In all 18 calls, every answer was readable:
no answer was sent back and code made no fix. Every child has every field, and its aspect is on the fixed list. Every
reading gives the counts behind its verdict.

## What each prompt change fixed (general rules only; no case named in the prompt)
| Change | Why (the run that showed it) | Effect |
|---|---|---|
| v2: compute each number the way the rule writes it ("A minus B" keeps its sign) | Run 1, H005: "the gap (rising minus falling) under 15" was read as a 20-point gap. Rising minus falling is 32 − 52 = −20, which is under 15 | H005 correct in runs 2 and 3; the computation is written in the reading |
| v2: a child rests on the difference against the result's baseline; look first where the numbers point away from the verdict | Run 1, H004: the children restated "the exit gives back the move" from raw numbers. A random entry gives the move back too (principle P7) | Run 2, H004: a child on the entry against the random entry; run 3: trend long entries against random |
| v3: a claim moved to another group is new when the result's numbers show it there | Run 2 lost the H005 child: v2's "not the same claim in other markets" forbade it, my mistake | H005's regime-limited child is back in run 3 |

## Said before, and what happened (H004)
"Done when" predicted that a reader keeping to the rule would say `open` (outcome 3, mixed). In all three runs the
model said `rejected` by outcome 2. Its reading of the plan holds: the plan names reading (i) as the primary test. On
that reading, outcome 2's "or the median difference under 5 points" is met (−3.5), so the residual outcome 3 is not
met. The reading then shows that reading (ii) passes outcome 1's thresholds, and that the random-entry baseline (added
after the first tables) explains reading (ii). That baseline moves no verdict. **This is a closer reading of the
plan than mine was when I wrote "Done when".**

## Limits
- **The 3+-bar exception (H004) was missed in all 3 runs.** The model prefers the trend/1-2-bar splits of the same
  result. Run 3's prompt asks to look at "an exception (a group where the numbers go against the verdict)" first. It is
  not tuned further: a rule naming this case would be a patch.
- **The children vary from run to run** (H005's child came, went, and came back). With one run per prompt, 2 of 3 is a
  count, not a rate.
- **Some children are weak.** Run 3's H011 reads the market's mean per day as "the next-day move". H009 proposes a
  sizing change for newer coins on a Sharpe difference, with no swing measure.
- **The challenge step catches these. read_test does not check its children's quality.**
- **The fixtures are mine.** Each hypothesis's wording and each result's shape is my rendering of the run cards: the
  numbers are the cards', and no hand conclusion is included. The real plan_test, comparison and judge steps may write
  other keys. The step pastes the plan and the result whole, so it does not depend on their keys beyond `kind` and
  `expected`, but this is untested against their real files.
- **Untested:** a `pipeline` plan (the step stops with a message: a unit test only); a real campaign's ids after a
  diagnosis; a model other than Opus.

## Run 4: the designer's shapes, without the leak (2026-12-10)
Changes since run 3:
- The plans in plan_test's shape `{"id", "rule", "verdict"}`. The model's job on the verdict is now the outcome met:
  the plan's verdict follows, by code.
- `rests_on` on each child.
- **`hypothesis.md` pasted without its examples column** (its "In prompts" rule). Runs 1-3 pasted it whole. The
  column quotes findings of 2026-12-09, among them "regime-limited ideas rarely get a fair chance" (H005's expected
  child) and "the strategies give back the move" (H004's hypothesis). Runs 1-3's scores on children therefore had a
  leak.
- The system prompt is v3 with only the field renamed.

| H | Outcome met (expected) | Verdict | Expected new hypothesis |
|---|---|---|---|
| H001 | E3 ✓ | open ✓ | — |
| H002 | A ✓ | rejected ✓ (see below) | — |
| H003 | 2 ✓ | rejected ✓ | — |
| H004 | 2 ✓ | rejected ✓ | 3+-bar daily long exception ✗ (H012: trend long entries against random; H013: trades of 1-2 bars) |
| H005 | 2 ✓ | rejected ✓ | regime-limited ideas ✓ (H014: rising or choppy, chance 31-32 %) |
| H006 | 2 ✓ | rejected ✓ | 018-05 ✓ (H016) |

**6 of 6 outcomes met, 6 of 6 verdicts, 2 of 3 new hypotheses: the score holds without the leak.** The run cost
0.744 USD for 7 calls, 2.65 USD for all 4 runs. No answer was sent back and code fixed nothing.

**A fixture error of mine, found and fixed:** when converting H002's plan, I wrote outcome A ("not the coins") as
`supported`. It rejects H002's statement ("the weakening comes from the newer coins"). The model kept to the plan's
written verdict and said `supported`. That was right by the rule, and it shows that a wrong verdict in a plan passes
through unchanged (the challenge step's job). After the fix, H002 alone was rerun (its first verdict and child H009 were
removed). The new child is H017.
