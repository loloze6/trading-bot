# Step card: the how (folder `how/`)

**Replaced 2026-12-16 by `../direction/` (the operator: the how and the theme merged; the box absorbed by the why's "on which coins" level); kept until the clean-up list.**

Status: designed with the operator, approved 2026-12-15/16; built 2026-12-16 night; **its rule replaced 2026-12-16
by the operator's review of the night (point 1: "only lines turning a measured because the other way")**, unit-tested
on the night's data (section 7). The step before is the need (`../need/card.md`); the step after is the box.

## 1. Objective
**What shape must a new strategy have so that, added to the portfolio, it reduces the need's metric?** The shape is
described with the elements the why measured, so that a brief can be written; what the why did not measure stays open.

## 2. Input
`why/<campaign>_run/chain.json` and `need/<campaign>_run/need.json` (the metric and its split by part).

## 3. Output
`how/<campaign>_run/how.json`, `how.md`: one line per measured part (because, so the new strategy, checked by), the
why's level 2 shown as the explanation, what stays open, the check of a find.

## 4. The form
For each measured "because" that names a part of the need's split: **Because** "<the why's claim, with the points that
part carries in the worst falls>" → **so the new strategy** "<the same part, turned the other way>" → **checked by** the
need's metric on that part.

## 5. Rules
| # | Rule | Why |
|---|---|---|
| 1 | One line per part of the need's split: the term level 1 named (the side held), then each kind of part the why stopped on (signals, holding periods, trade gate), ordered by the loss it carries | the how follows the why and the need; it adds no element of its own |
| 2 | Each line is checked by the need's metric on the part it names (above 0 for the side, at least 0 for a part) | one metric from the why to the judge; a check of its own would need its own validation (the need's rule 5) |
| 3 | A property the why did not measure is "open" (the signal's data, length, threshold or form), never guessed | the operator's review, point 1 |
| 4 | A part adding no loss asks nothing, and keeps its line ("no requirement") | nothing filtered |
| 5 | The why's level 2 (the exposure kept) is the explanation of level 1, shown beside, not a line | it is not a part of the split; its measure (the gap) failed the need's validation (t 0.8) |
| 6 | Describe the shape, never the signal; a new strategy only | the research finds the signal; held strategies never change (topic 73) |
Removed 2026-12-16: "reads information other than the held signals'" (a guess: the why never measured that the data
read is the cause) and the list of held components it relied on.

## 6. Logic (`helper/how.py`)
`kept`, `build`, `markdown`, `run`. Tests: `helper/test_need_how_box_theme.py`.

## 7. First run and unit test (2026-12-16, v8, the night's records)
| Because (measured) | So the new strategy | Checked by |
|---|---|---|
| long when the market falls: the side loses 73.0 points in the worst falls | its side earns in the worst falls (being out only avoids adding loss) | its side's points there above 0 |
| signals carry -45.5 (keeping 69 % of their exposure before falls) | its signal's position does not lose in the worst falls; which property: open | its signal part's points at least 0 |
| holding periods carry -27.7 (keeping 82 %) | it does not keep a position after its signal has faded | its holding part's points at least 0 |
| the trade gate carries +0.1 | no requirement | none |
**Against the night's how** (`git show 99d7a724ba8:.../how/v8_run/how.md`): the "other information" line and its 18
components are gone; the level-2 line ("holds clearly less exposure before falls") is now the explanation; every
check is the need's metric on a part (the night's checks were the gap, which failed validation).
**On the night's finds** (their full records rerun, equal weight over coins, v8's worst-fall days):
| Find | Its side (line 1) | Its signal (line 2) | Its holding period (line 3) | Fails |
|---|---|---|---|---|
| 133-01.e1 (holding 10 bars) | -21.0 | -9.8 | **-10.8** | lines 1, 2, 3: half its loss is the holding period |
| 133-02.e2.e2 (holding 5 bars) | -30.3 | **-32.5** | -1.9 | lines 1, 2: its signal |
The night's how would have passed both on its gap; the new lines reject both and say where each fails. (The totals
differ from the need's validation, -22.1 and -31.2, by the coin set: the frame's coins against its common record's.)
