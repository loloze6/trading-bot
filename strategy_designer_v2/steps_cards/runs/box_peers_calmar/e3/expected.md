# E3: rule 5 shares a box's money by gain per day held (expected outcomes, written before the run, 2026-12-10)

Run card: `../../BOX_PEERS_CALMAR_RUN.md` (change E3). Script: `e3.py`, test: `test_e3.py`, result: `e3.json`.
Nothing in `orchestration/`, `trading-bot/`, `common/`, `reasoning/` is changed.

## The rule tested, fixed before any number
- **Inputs:** v8's 122 candidates (`orchestration/combine/portfolios/v8/portfolio.json`), rules 1 to 4 as today
  (`update.select`: the common records, the whole record). The strategies admitted are the same for today and E3.
- **A strategy's gain per day held in a box:** the mean of what its position earned the next day, on its days in a
  position in that box (the box reader's own definition, `boxes.read_book`, column `return` of `boxes.csv`), read only
  on positions whose next day is on or before 2021-12-31 (`chosen_on` 2016-01-01 to 2021-12-31).
- **Its share of the box:** its gain there, 0 when at or below 0, over the sum of the box's admitted strategies' gains
  (each counted at 0 when at or below 0). A box where no strategy earns above 0 on `chosen_on` (proportional to nothing
  is undefined) is shared equally, as rule 5 today; a strategy with no day in a position in a box before 2022 counts 0
  there. Both are counted in the result.
- **One weight per strategy (the one rule):** its share in its **most crowded box** (the box rule 5 already picks:
  the most strategies; several tied: the smallest of its shares among them). Why: rule 5 today is exactly this with
  equal shares (1 / n in the most crowded box), so the only thing that changes is "equal" into "in proportion to gain
  per day held". At equal gains E3 gives rule 5's weights exactly (a test).
- **Shown, not the rule (a variant, said before):** the smallest of its shares over **all** its boxes. It keeps rule
  5's purpose literally ("a box never holds more than one full strategy": the weights in every box sum to at most 1),
  which the most-crowded form can break; but any box at 0 puts the strategy out (a cliff, E1's kind, not E3's). The
  result shows, for both, the largest sum of weights in one box.
- **Fixed once** (as rule 5), from `chosen_on`; judged from 2022-01-01 (`replay.judge_from`), described on all years.

## How it is judged (the step's own code)
- The judge's frame: `replay.judge_rows` (the base: today's rule 5 on the same 16; `judge.evaluate`: the live book
  `trading-bot/portfolios/v8_24coins`, size set to the accepted fall of 40 %; return at the accepted fall, Calmar,
  worst fall, Sharpe, all years and from 2022), its verdict (`helps` only if higher on both).
- Combine's own portfolio measures (step 11, `update.measure`: Sharpe against holding, yearly at a 20 % fall), which
  take any weights, all years; and the same functions (`combine.portfolio`, `update.at_fall`, `combine.stats`) on the
  days from 2022.

## Expected outcomes
| # | Outcome | Meaning |
|---|---|---|
| A-D | From the run card: **D**, E3 helps less than E1 or loses return. Only E3's half is measured here (E1 is another session's) | |
| E3-0 | Today's rules on the 122 give 16 strategies (the live 15 plus 028-04.b1, admitted by rule 2 on evidence since 2026-12-06), weights from 1/11 to 1/3 | the base is today's rule, not the live file |
| E3-1 | The gain per day held read on every day equals `boxes.csv`'s `return` for every admitted strategy and box (to 1e-12) | the measure is the box reader's own |
| E3-2 | **Not the risk factor's trap:** across (strategy, box) pairs, the rank correlation of gain per day held with the share of days a strategy holds a position is between -0.3 and 0.3; E3's weights stay within a factor 10 of each other (the risk factor's ran 0.001 to 23) | it reads days held only, so how rarely a strategy trades does not enter it |
| E3-3 | **A different trap, expected:** gain per day held rises with the size of the position held (mean absolute position on days held; rank correlation above 0.5): E3 gives more money to the strategies that already bet larger | then E3 is partly "more money to bigger bets", which the frame's size (set by the worst fall) takes back; the scale-free form would be gain per unit of position or of swing |
| E3-4 | The shares are noisy: most (strategy, box) gains on 2016-2021 have t below 2 | proportional weights read noise |
| E3-5 | **Judge, prior:** E3 is higher on all years (its weights read 2016-2021, which are 6 of the 10 years) and **not higher from 2022** (return at the accepted fall) | B-like: a fit; the verdict "does not help" |
| E3-5' | (the alternative) higher on both | the gain read on the past carries; said, not explained away |
| E3-6 | The variant (smallest share over all boxes) puts at least 2 of the 16 at 0 | it acts as an admission bar, not a weight |

## Addendum (the designer's request of 18:02 UTC, written after the main run, before this period is measured)
Also judged on 2016-01-01 to 2021-12-31 alone (the period E3 chooses on), the same numbers, same frame (size set on all
years as `judge.evaluate` does). **Expected E3-7:** E3 above today on 2016-2021 (return at the accepted fall and
Calmar). It reads its gains there, so this is in-sample. If it is not above even there, then reading the gain per day
held does not by itself raise the Calmar where it is read.
