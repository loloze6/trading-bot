# Step card: the why (folder `why/`)

Status: designed step by step with the operator (2026-12-14); rules marked **(tested 2026-12-14 night)** were added in
the night's rounds (`runs/WHY_STEP_NIGHT_RUN.md`) and wait for the operator's review. The step before is the facts
(`../facts/card.md`); the step after is the need (`../room/card.md`).

## 1. Objective
**Why does the portfolio lose money?** Answered as a chain of measured "why / because", down to the first "because"
that names an element of the held strategies' design (their config). That element is what the next steps (the need,
then the how) can ask a new strategy to have differently. The why never proposes the solution: finding the signal
that would have avoided the loss is the how, and the research workflow's job.

## 2. Input
| Input | What | Where |
|---|---|---|
| The portfolio | its file (strategies, weights, coins) | `trading-bot/portfolios/<version>/portfolio.json` |
| The decisions | each held strategy's engine output, bar by bar: the forecast, each component's contribution, the sizing target, the target after the holding period, the position, the price, the account value | the engine's full records (`runs/WHY_RECORDS_RUN.md`), read into `why/records/` (git ignores it) |
| The frame | the coin-days, weights, coin factors and correlation factor that set the size (`sizing.md`), as the facts step reads them | `portfolio_book.Book.common_records`, `sizing.factors` |
| The design | each strategy's config: components (class, parameters, the market type they act in), holding period, bar | the plan's config (`common_record.find_plan`) |

Data: the explore half only (2016-01-01 to 2021-12-31); the final coins never (`common/data_use.md`). Each strategy is
read on exactly the coin-days of the frame that sets the size **(tested 2026-12-14 night)**: a full record made on data
extended since has more; those are left out.

## 3. Output
`why/<campaign>_run/chain.md` (the chain, then its measures) and `chain.json` (the same, with the config elements).

## 4. The form of the answer
> **Why** <the previous level's "because", word for word>? **Because** <a new cause>. Measured: <the counts>.

A "because" that says the previous one again in other words is not a level. A new cause names something more. A cause
not measured is written as a hypothesis. Several causes: "because X and Y" when the measures split the loss between
them (each with its share, adding up); "X or Y" only when the measures cannot tell them apart (both hypotheses).

**The stop:** at the first "because" that names an element of the strategies' design (what they read, when they act,
how they leave, side, horizon: their config). Also: when the "because" leaves the portfolio (the cause is in the
research workflow: a topic card for the operator), or cannot be measured (a hypothesis).

## 5. How to think (the standard rules; so that an agent reaches the same level on any portfolio)
1. **Start from the formula.** A result is position × move − costs. Every why is about one of these terms or about the
   alignment of the position with the move.
2. **The position is the forecast as the bot applies it**: the target follows the forecast (× the volatility factor,
   capped), the holding period keeps a bet for the idea's horizon after the forecast fades, the trade gate keeps small
   differences. Read the position, and split it into these parts when asking why it was held.
3. **A permission is not a cause.** What a strategy may do (its side, its holding period, its limits) bounds what it
   could have done; a one-sided strategy can still be flat. Ask what it chose within its permission.
4. **Never choose the cases by their result.** To know whether a decision saw an outcome coming, compare the decision
   across every outcome, the good and the bad.
5. **Count, per strategy and in total**, so that a cause carried by a few strategies is seen as such.
6. **A level reads the same cases as the level it explains (tested 2026-12-14 night).** If the loss comes from the side
   held when the market falls, the decisions are compared on the market's moves, not on each coin's own.
7. **Compare with the opposite outcome (tested 2026-12-14 night):** before the moves that cost, against before the
   opposite moves; "tells them apart" is the workflow's one rule for a difference (Welch's t, abs(t) >= 2,
   `common/verdicts.md`).
8. **Read it in the falls that set the size too (tested 2026-12-14 night):** the size is set by the worst falls; the
   chain says whether the falls show the same mechanism.
9. **Check it in each half of the explore half (tested 2026-12-14 night):** 2016-2018 and 2019-2021; a "because" that
   holds in one half only is said so.
10. **Name the fewest that carry more than half (tested 2026-12-14 night):** wherever the chain names who or what
   carries a loss, largest first; the rest stays in the measures.
11. **Split the loss by kind of part, every strategy together (tested 2026-12-14 night):** signals, holding periods,
   the trade gate, costs (they add up); a pattern across strategies is not hidden by naming the largest ones.

## 6. Logic (the code: `helper/decisions.py`, `helper/chain.py`, `helper/why.py`; no model call)
1. **Decisions** (`decisions.frame`): one row per strategy, coin and day; the position held into the day split into
   parts that add up to it: each component's signal (the sizing target in proportion to each component's share of the
   forecast), the holding period's part (target after the hold minus the sizing target), the trade gate's part
   (position minus target after the hold); the day's term in the sizing's series = scale × (position × move + rest).
2. **Level 1** (`chain.level1`, `losing_terms`): on the losing days and in the falls that set the size, the loss split
   into the side held (position × the market's move), the coins chosen (position × the coin's move against the
   market) and the costs with the trading within the day. The term that carries the loss chooses the cases of levels 2
   and 3: the market's moves for the side, the coins' moves against the market for the coins chosen; the costs are not
   measured further yet (written as a hypothesis). The groups: the move against its usual size, five bands (fell
   hard < −2, fell < −0.5, flat, rose > 0.5, rose hard > 2); the bands that lose are "the costly moves".
3. **Level 2** (`chain.level2`): each strategy's position before the costly moves against before the opposite moves
   (ratio, t), with the loss it carries there; the portfolio's net exposure the same way.
4. **Level 3** (`chain.level3`, `parts_of_loss`): the loss in the costly moves split exactly by part, per strategy;
   each named part compared as in level 2, and in each half; and the portfolio's loss there split by kind (signals,
   holding periods, trade gate, costs: `loss_by_kind`). Its "because" names a component (with its class and
   parameters), the holding period or the trade gate: an element of the config, the stop.
5. **Output**: one short sentence per level first (what the operator reads), then the full sentence with its counts,
   then the measures.

## 7. Known limits
- Daily grain: the decision read is the position at the previous close; the trading within the day of the hourly and
  4-hour strategies is in "costs and within-day" (small on v8: −13 points of +239 on the explore half).
- A strategy's committed common record older than today's code (001-01 on v8, its RSI component's fix of 2026-12-04):
  the why reads the new record, the facts and the size the old one; reported, not corrected here.
- Costs as the main term: not measured beyond level 1 yet.

## 8. First run (2026-12-14 night, `runs/WHY_STEP_NIGHT_RUN.md`)
v8: 1. long when the market falls (the side held: -331 points on 668 days); 2. its strategies keep 75 % of their long
exposure before those moves (018-05, 001-01 carry more than half); 3. holding periods carry 159 of the 301 points
lost there, signals 136 (018-05's 72-hour holding period keeps 0.90; 001-01's 14-day RSI keeps 0.86). The same chain
on v14, v21, v24, moving only as their added strategies explain.
