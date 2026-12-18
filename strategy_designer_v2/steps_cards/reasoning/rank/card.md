# Function card: rank (the reasoning layer's step 4; built 2026-12-13 on the decided rule)

**Replaced by today's chain (facts → why → need → direction → check; the operator, 2026-12-15, topic 72: "the layer's order: fact, why, need, how"); nothing in today's chain calls it; kept until the clean-up list (`../../runs/NIGHT_20261218_CLEAN_UP_RUN.md`, b1).**

(Sections of `../../HOW_WE_DESIGN_A_CARD.md`, adapted: no model call. The rule is `../../common/reasoning_cycle.md`,
"The research directions, ranked"; this card applies it and adds no rule of its own, except where "Choices made in the
build" says so.)


**Since 2026-12-14 (adjustments A3 and A5, `../../runs/REASONING_LAYER_V2_TEST_RUN.md`): the overall rate is
(finds + 1) / (tried + 2) (Laplace); tries and finds are placed by rule 1 of the portfolio creation (`combine.boxes_of`
on `update.cells`: the boxes where the book's common record holds positions), not by the regime the plan names; ideas
not in the register, or with no box, stay unplaced (counted). `--until` reads the history as it stood at a date
(verdicts dated by their run's journal; the candidates of the last version made by then). Where the sections below say
otherwise, this paragraph rules.**

## 1. Business objective, one question
**Several directions have room and each research run costs about the same: which should the research run first?**

## 2. Input
- The directions: step 3's verdicts with room (`reasoning/room/C_run/H*.json`).
- **Every idea ever tried** (a step 5 verdict and a config), placed in its box by the one existing placement
  (`orchestration/portfolio_analysis` `tried_ideas`, as `common/target_box.py` `failed_tries` places it: the plan
  names the box's regime exactly; the side is the box's, or both, counted on each side).
- **The finds**: a tried idea confirmed by step 5 whose book is a candidate of the last version (`update.last_list`: the
  register's candidates, as `failed_tries` reads them).
- **What a find adds**: the judge (`../judge/helper/judge.py`) on the live portfolio.

## 3. Output
```
reasoning/rank/gains/<portfolio folder>_<sha12>.json   what each placed find adds to that portfolio (once per live
                                                       portfolio; reused after): kind (add / remove), the gain, its two
                                                       parts, the judge's numbers and verdict, the seconds; errors kept
reasoning/rank/gains/results/                          the judge's raw files (not committed: **/results/)
reasoning/rank/C_run/ranking.json                      the inputs (history by box, gains by box, the gains file), the
                                                       seed, the draw per box, the boxes ranked, the directions ranked
reasoning/rank/C_run/mean_ranks.json                   each box's mean rank over N draws (seeds 0 .. N-1): reading only
```

## 4. What the ranking is (`reasoning_cycle.md`)
**Expected gain = the chance × what a find adds, drawn from what we know (Thompson sampling).**
- **the overall rate** = (finds + 1) ÷ (tried + 2) over **all** tried ideas, placed or not (A3, A6).
- **the chance**: one draw per campaign of Beta(finds + 1, tried − finds + 1) over all tried ideas, the same for every
  box (A6, 2026-12-14: a try is placed only when its book is in the register, every find is, so per-box counts mixed
  two populations; per box again once every tried idea carries its rule-1 boxes). The order of the boxes then comes
  from what a find adds.
- **what a find adds**: the smaller of its two gains in the return at the accepted fall, all years and from 2022, in
  points (`yearly_accepted_all` with minus without, `yearly_accepted_judge` with minus without, × 100). One drawn at
  random among the box's finds; a box with none draws among every box's finds (each find once).
- The chance is drawn first, then the gains box by box in the map's fixed order with one seed (`numpy.random.default_rng(seed)`), recorded:
  the same seed and inputs give the same ranking. Directions are ordered by their box's draw, highest first; ties
  (two directions in one box) to the oldest hypothesis.

## 5. Choices made in the build (the operator to confirm)
- **A find the live portfolio already holds** cannot be "added" (the judge refuses a held candidate). Its gain is read
  with the same measure, with minus without: the judge's `remove`, read the other way (with = `none`, without = the
  portfolio without it).
- **The overall rate** counts box placements (a both-sides idea twice), so that it is the mean of the per-box rates the
  Beta uses.

## 6. Storage and naming
As in 3; the gains file is named by the portfolio's folder and the first 12 hex digits of its file's SHA-256, so a new
live portfolio gets new gains.

## 7. The AI
None.

## 8. Quality criteria
A ranking reproduced exactly by its seed; every input kept; the four rising-volume finds of 2026-12-11 give their
known gains.

## 11. Who judges the output
The operator; the research's results, run after run, correct the history the draw reads.

## 12. Done when
Tests pass (`helper/test_rank.py`) and the validation meets `validation/expected.md` (`validation/reading.md`).

## 13. Limits (`reasoning_cycle.md`)
Few finds per box make the gain uncertain (the draw carries it); the history reflects past briefs. A find's gain is
measured on today's live portfolio, again when it changes.

## 14. What this function does not do
It does not choose the box of a run started without a direction (the box chooser, `--target-box auto`, unchanged).
