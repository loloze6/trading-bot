# Change and its judge: one rule for everything that enters, modifies or leaves the portfolio

(Shared definition. **Status: in force 2026-12-10 (the operator: "Go for both"; proposed 2026-12-09, topic 72); built as `reasoning/judge/`;
the operator's tool since R4 (2026-12-10): the reasoning layer does not plan it; it answers "does this change make the
portfolio stronger?" for the operator and the designer.** Notion C.)

## Business objective, one question
**Does this change make the money the account earns, at the fall it accepts, larger, on years not used to choose it
and whatever the exact setting?**
Why: the account's size follows its worst fall (`sizing.md`: size = accepted fall ÷ (2 × worst fall at the factors)), so
what matters is the return at the accepted fall: the yearly return once the size is set from the new worst fall. A
deeper fall is already paid for there (a smaller size), so it needs no test of its own. On
2026-12-09 a strategy that earns nothing alone but cuts the falls could not enter (step 6 judges alone), a strategy
that expired could not leave, and a protection fitted at 60 days looked like a gain until other windows were read.

## What a change is
**A change is one modification of what the live portfolio trades, of one of three kinds:**
| Kind | What it is | Example |
|---|---|---|
| **add** | a strategy enters, at the weight the portfolio rules give it | a confirmed book from a research run |
| **modify** | a component is added to held strategies: it lowers their forecast, and so their position, when its condition holds (never a hard-coded engine rule: the operator, 2026-12-09) | "halve a position once it has given back half its best gain" |
| **remove** | a held strategy leaves; the others' weights are given again by the portfolio rules | 018-05 |
- **A change plan** is a change written so the backtest can run it: for `add`, the strategy's plan; for `modify`, each
  targeted strategy's config with the component added to its forecast; for `remove`, the version without it.
- **A modifier** is a `modify` change's component as a simulation on the records: a function of what is known at a
  day's previous close that scales the position (`reasoning/judge/helper/modifiers.py`: one function per modifier, its
  setting, its band). The simulation is fast and approximate (daily closes); a change that helps there is confirmed by
  its change plan through the backtest.

## The judge
**A change helps when, at every setting of its band, the portfolio with it has a higher return at the accepted fall
than without it, on all years AND on the judge part.** (Until 2026-12-10: a higher Calmar and a worst fall at the
factors not higher; the operator: the fall test refused a change that pays more for a little more fall, and the
Calmar's fall, the portfolio as traded on its 24 coins, is not the fall that sets the size.) Then, and only then, it may go to the
operator (and, built as a change plan, to the final test).
| Word | What it is |
|---|---|
| **the return at the accepted fall** | the portfolio's yearly return, after measured costs, with its size set from its own worst fall at the factors (0.40 ÷ (2 × that fall)); see "the frame" |
| **the worst fall at the factors** | the deepest fall that sets the size (`sizing.md`, the max drawdown factor) |
| **the frame** | each portfolio, with the change and without it, is **sized as a version with its weights would be** (`sizing.md`: the coin factors, the correlation factor and the size measured again when the weights change; `portfolio_book.Book.version_factors`); every measure is read on that sized portfolio. Today's weights give the live file's figures exactly. (Until 2026-12-10 the live file's coin factors were kept and only the size moved: a change that lowered weights then put less money to work while the size did not move, and the reverse; it misled twice on 2026-12-10, the operator: "fix the judge's frame") |
| **the judge part** | the years not used to choose the change: from 2022 (the check half, `data_use.md`); a change file may name another first day (`judge_from`) when its source chose on other years |
| **a band** | the change's setting and its neighbours, fixed in the modifier's definition before any reading: for a length (days, bars): ⅔, 1 and 3⁄2 of it; for a share: the setting and one step either side on the scale ⅓, ½, ⅔; for a threshold on a standardized measure (a z): the setting and a quarter of a standard deviation either side (2: 1.75, 2, 2.25). A change without a setting (`add`, `remove`) has a band of one |
| **costs** | the extra trading a change causes is charged at the measured cost (taker fee, half the spread, the slippage at the order size) |

## The result (one file)
The change, then one row per setting of the band and one for none: the return at the accepted fall (all years, judge
part; it decides), and, shown only: Calmar (all years, judge part), worst fall at the
factors, size, Sharpe, the share of days the change acts, the five
deepest falls; the verdict `helps` or `does not help`, and the row that decided it.

## What the judge does not do
It does not build a component, write a version or switch the live bot; it answers whether a change helps, by one rule.
