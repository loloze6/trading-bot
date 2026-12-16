# Step card: the how (folder `how/`)

Status: designed with the operator, approved 2026-12-15/16 (form, six rules, the v8 output; "Ok approved" then "perform
the steps"); built 2026-12-16 (`../../runs/REASONING_E2E_NIGHT_RUN.md`). The step before is the need; the step after
is the box (`../box/card.md`).

## 1. Objective
**What shape must a new strategy have so that, added to the portfolio, it widens the need's number?** The shape of a
new strategy whose own gap is wide, described with the design elements the why used (its side, when it holds, how it
leaves, what it reads), so that a brief can be written. Why it follows: the gap adds up across strategies (the
portfolio's exposure is the sum of theirs), so what a new strategy brings to the need is its own gap at its weight.

## 2. Input
`why/<campaign>_run/chain.json` (the chain, the elements of each held strategy's config) and
`need/<campaign>_run/need.json`.

## 3. Output
`how/<campaign>_run/how.json` and `how.md`: one line per because (because, so the new strategy, checked by), the held
components, what stays open, the check of a find.

## 4. The form (enforced)
For each because, in order: **Because** "<the why's claim>" → **so the new strategy** "<the same element, turned the
other way>".

## 5. Rules (approved)
| # | Rule | Why |
|---|---|---|
| 1 | One line per because, in the chain's order; each speaks of the element its because names | the how follows the why; it adds no element of its own |
| 2 | Nothing filtered: a part holding no share of the exposure still gets its line ("no requirement"), with its share | the why's rule 10: describe the whole |
| 3 | Describe the shape, never the signal: no indicator, no rule, no threshold | finding the signal is research's job |
| 4 | A new strategy only; held strategies never change | the operator's rule (topic 73 for variants) |
| 5 | What it reads is not what the held signals read: the how lists their components | their reading keeps the exposure before falls; combine's rule 4 refuses a strategy too close to a held one |
| 6 | Each line carries the measure that will check it; the check of a find is the why chain rerun with it added | one measure from the why to the check |

## 6. Logic (`helper/how.py`)
`held_components`, `level1_line` (the side held or the coins chosen), `kind_line` (signals, holding periods, trade
gate; a part with no positive share asks nothing), `build`, `markdown`, `run`. Tests:
`helper/test_need_how_box_theme.py` (with the need, box and theme).

## 7. First run (2026-12-16)
v8, v14, v21, v24: five lines each (level 1, level 2, the three kinds in the order of their share); on v21 and v24 the
holding periods come first (54 % of the exposure, keep 84 %).
