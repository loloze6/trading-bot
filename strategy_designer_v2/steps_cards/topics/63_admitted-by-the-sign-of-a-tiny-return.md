# Topic 63: a book admitted or dropped by the sign of a tiny return

Status: open  
Where: the portfolio's rules (`orchestration/combine/card.md`, rule 2 "admit")  
Opened: 2026-12-05, by the designer, from v16 (`combine/portfolios/v16/portfolio.json`)

## Question
**Should a book leave the portfolio when its return in one of its boxes is below zero by an amount no one could tell
from zero?**

## Seen
- Rule 2 admits a book only if "its return above 0 in each of its boxes".
- v16 was built on the changed records (the stable-bars sample and the 4 records on 25 coins). It keeps 14 books
  against v15's 17. The 3 dropped:

| Book | Its box | Return there, a day | What changed in its record |
|---|---|---|---|
| 011-01 weekend rise reverses Monday | falling calm long | -0.00001 (-0.1 bps) | stable bars |
| 026-03 Saturday continuation with weekly trend | choppy calm short | -0.00002 (-0.2 bps) | 9 more coins |
| 026-04 heavy-weekend falls continue | rising agitated short | -0.00281 | 9 more coins |

  One entered: 026-04 …extends-week.
- On the same records: **v8 Sharpe 2.079, v15 2.073, v16 2.006** (`v8/` and `v15/measured_again.json`). The fixed
  rules, choosing again, choose worse than the versions they chose before.
- Of the 119 books v16 leaves out, 15 fail on a box return at or below 0. For 2 of them the return is within 0.3 bps
  a day of zero, and for 5 within 3 bps.

## Why it matters
A record that shifts by noise (more coins, stable bars) moves books in and out, and the portfolio pays for it. Each
new version is then a coin toss on those books, not a better choice.

## Measured (2026-12-06): what the box condition reads
Each candidate's mean in each of its boxes, against its noise (t = mean ÷ its standard error, daily next-day returns on
the box's days of its common record; `scratchpad` script, same days as rule 2):
- of the v16 candidates' boxes, **none** shows evidence of earning (the highest t of a kept book's box: +1.4);
- 2 show evidence of losing (t ≤ -2: 005-02 in falling calm short, t -3.2; 023-03 in falling calm short, t -2.4);
- the 3 dropped ones: 011-01 t -0.00 (241 days), 026-03 t -0.02 (361 days), 026-04 …falls-continue t -0.62 (65 days).
  For 026-03, the mean is -0.16 bp a day with a standard error of about 8 bp: its sign is unknown.

## The reasoning (written before the measure below; the decision rests on it, not on the measure)
- **The operator's intent, rule 2 per box (2026-12-02):** "placed in a box, it is judged in that box, as step 6 judges
  a strategy in its regime; it trades on all that box's days, so a losing box costs the portfolio." Kept.
- **"Losing" is a claim about the book's true return in that box, which a record only estimates.** The workflow makes
  such claims on evidence only: step 5 says "real" when t passes ±2, never on the sign of a mean. Today's rule says
  "losing" on the sign alone: with these sample sizes it is a coin toss (the measure above), and the more boxes a book
  is placed in, the likelier one shows a negative sign by chance: the rule punishes a broad book for noise.
- **So the same rule, read with the workflow's one standard of evidence:** a book is not admitted when, in a box it is
  placed in, its return is **shown** to be negative: t ≤ -2, step 5's level. No new number: the threshold is the one
  every plan's confirm rule already uses.
- **Rejected, by reasoning:**
  - (B) a tolerance band in bp: a number picked by hand.
  - (C) keep the sign: a decision on noise.
  - (D) admit on "it improves the portfolio's Sharpe": it chooses books by their effect on the same records the
    portfolio is judged on, which is overfitting.
  - (E) drop the box condition entirely: loses the operator's intent; a book shown to lose in a box would enter.
- **What the measure is for:** to see the consequence (which books enter or leave, the measures), and to catch a
  fault. It does not choose: the rule stands or falls on the reasoning. Expected: about 13 of the 15 books failing the
  sign today become eligible, minus those rule 4 finds related; the measures move a little either way.

## Options
| Option | Gain | Risk |
|---|---|---|
| A. A box fails only when its return is shown negative (t ≤ -2, step 5's level) | the operator's intent kept; one standard of evidence; no new number | the simple t treats coin-days as independent; same-day moves across coins make it overstate evidence, so it errs toward dropping a book |
| B. A tolerance band in bp | simple | a number picked by hand |
| C. Keep as is | none | versions swing on noise |

Recommended: A, by the reasoning above.

## Decisions
| Date | Decision | By | Why | Rejected, and why |
|---|---|---|---|---|

## Status and next
Measuring A's consequence (the operator, 2026-12-06: "measure topic 63, but decision should be based on rationale and logic, not overfitting"); then the operator decides.
