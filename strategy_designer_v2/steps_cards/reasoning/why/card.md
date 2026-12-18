# Step card: the why (folder `why/`)

Status: designed step by step with the operator (2026-12-14); the rules added in the night's rounds
(`runs/WHY_STEP_NIGHT_RUN.md`) were reviewed and approved by the operator on 2026-12-15, rule 10 replaced (no filter). It reads none of the facts'
files (`../facts/card.md` describes the same explore half and frame, for the operator); the step after is the need
(`../need/card.md`).

## 1. Objective
The first step of the loss-remediation workflow (`../README.md`, "Scope", the operator 2026-12-16).
**Why does the portfolio lose money?** Answered as a chain of measured "why / because", down to the first "because"
that names an element of the held strategies' design (their config). That element is what the next steps (the need,
then the direction) can ask a new strategy to have differently. The why never proposes the solution: finding the signal
that would have avoided the loss is the research workflow's job.

## 2. Input
| Input | What | Where |
|---|---|---|
| The portfolio | its file (strategies, weights, coins) | `trading-bot/portfolios/<version>/portfolio.json` |
| The decisions | each held strategy's engine output, bar by bar: the forecast, each component's contribution, the sizing target, the target after the holding period, the position, the price, the account value | the engine's full records (`runs/WHY_RECORDS_RUN.md`), read into `why/records/` (git ignores it) |
| The frame | the coin-days, weights, coin factors and correlation factor that set the size (`sizing.md`), as the facts step reads them | `portfolio_book.Book.common_records`, `sizing.factors` |
| The design | each strategy's config: components (class, parameters, the market type they act in), holding period, bar | the plan's config (`common_record.find_plan`) |

Data: the explore half only (2016-01-01 to 2021-12-31); the final coins never (`common/data_use.md`). Each strategy is
read on exactly the coin-days of the frame that sets the size (2026-12-14 night, approved 2026-12-15): a full record made on data
extended since has more; those are left out.

## 3. Output
`why/<campaign>_run/chain.md` (the chain, then its measures) and `chain.json` (the same, with the config elements).

## 4. The form of the answer
> **Why** "<the previous level's because, word for word>"? **Because** <a new cause>. Counts: <the counts>.

Enforced by the code: each level's question is built from the previous level's claim (`why.why_of`), and the
answer is in the same unit as the claim it explains (operator, 2026-12-15: an exposure is explained by an exposure, not
by a loss).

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
6. **A level reads the same cases as the level it explains (2026-12-14 night, approved 2026-12-15).** If the loss comes from the side
   held when the market falls, the decisions are compared on the market's moves, not on each coin's own.
7. **Compare with the opposite outcome (2026-12-14 night, approved 2026-12-15):** before the moves that cost, against before the
   opposite moves; "tells them apart" is the workflow's one rule for a difference (Welch's t, abs(t) >= 2,
   `common/verdicts.md`).
8. **Read it in the falls that set the size too (2026-12-14 night, approved 2026-12-15):** the size is set by the worst falls; the
   chain says whether the falls show the same mechanism.
9. **Check it in each half of the explore half (2026-12-14 night, approved 2026-12-15):** 2016-2018 and 2019-2021; a "because" that
   holds in one half only is said so.
10. **Nothing is filtered, only ordered (operator, 2026-12-15).** A "because" describes the whole portfolio through a
   split that adds up (every part listed with its share); every term, kind of part and strategy stays in the output with
   its shares, largest first. The next step reads the full output, not the sentence.
11. **Split the loss by kind of part, every strategy together (2026-12-14 night, approved 2026-12-15):** signals, holding periods,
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
3. **Level 2** (`chain.exposure`): the portfolio's net exposure before the costly moves against before the opposite
   moves (the share kept, Welch's t over days), in each half.
4. **Level 3** (`chain.exposure_by_kind`): that exposure split by kind of part (signals, holding periods, trade gate:
   they add up), each with its share and the share of itself it keeps, in each half and in the falls that set the size;
   the loss in the worst falls by kind, on the coins read. Its "because" names the signals (components) and the holding
   periods: elements of the config, the stop.
5. **The loss in the worst falls** (`chain.worst_falls_loss`, computed once, read by the need): level 1's term on the
   days of the five deepest falls: total, by kind, by fall, by strategy (the one per-strategy view: rule 5), by the
   coins named, by half.
6. **Output**: per level the question, the claim (short) and its counts; then the measures.
**Removed 2026-12-16 (the operator: analyses no step uses and no claim rests on):** level 2's table per strategy,
level 3's table per strategy (exposure by part), the loss by part per strategy, and level 3's loss by kind over all the
costly moves (replaced by the loss by kind in the worst falls). Kept: the loss in the worst falls by strategy.
Proof: the need's and the direction's outputs on v8 are identical before and after.

## 7. Known limits
- Daily grain: the decision read is the position at the previous close; the trading within the day of the hourly and
  4-hour strategies is in "costs and within-day" (small on v8: −13 points of +239 on the explore half).
- A strategy's committed common record older than today's code (001-01 on v8, its RSI component's fix of 2026-12-04):
  the why reads the new record, the facts and the size the old one; reported, not corrected here.
- Costs as the main term: not measured beyond level 1 yet.

## 8. First run (v8, 2026-12-15, after the operator's review)
1. Why does the portfolio lose money? Because it is long when the market falls (the side held: -334.2 points on 668 days).
2. Why "it is long when the market falls"? Because its strategies keep 75 % of their long exposure before the market
   falls (t and halves in the counts).
3. Why "its strategies keep 75 % of their long exposure before the market falls"? Because of that exposure, 52 % is
   held by signals, which keep 69 % of it, and 49 % by holding periods, which keep 82 % of it. Stop: config elements.
The same chain on v14, v21, v24 (`runs/WHY_STEP_NIGHT_RUN.md`).

## The levels' names (2026-12-16, the operator: "Agree")
| Level | Name | What it measures |
|---|---|---|
| 1 | **loss source**, then **on which coins** | which part of the result carries the loss (the side held, the coins chosen against the market, the costs), then on which coins it sits (fixed characteristics) |
| 2 | **how it arises** | for a position source: the exposure before the costly moves against the opposite ones (does the decision step aside?); for the costs (not built yet, topic 75): the trading volume |
| 3 | **decision part** | which part of the decision carries it: the signal, the holding period, the trade gate |

## The "on which coins" level (2026-12-16, the operator: "Side and currency are complementary (it could be a loss on long against coins that are xxx and yyy)"; for the operator's review)
Inside level 1, after the loss source: does the position's loss in the costly moves sit more on coins with certain
characteristics? (`helper/coin_traits.py`.)
- **A fixed list, decided before any result,** each read at the previous close from the coin's own daily bars: its
  usual swing (30 days), whether its moves continue or reverse (60 days), its traded volume (30 days), its time since
  listing, how closely it follows the market (60 days), its market type (the regime contract's daily state).
- **Fixed groups:** above or below the median of the frame's coin-days (fixed once on the whole frame); the market type
  by its names. Each characteristic splits the position's points (side held and coins chosen together) into parts that
  add up.
- **The test: the loss per unit of risk** (the coin's move against its usual move, on the side held), group against
  the others, Welch's t. Per unit of risk, not of exposure: the bot sizes by volatility, so a loss per unit of exposure
  is always larger on volatile coins (arithmetic, not a finding).
- **Named in the claim** when it tells apart (t at most -2) in the costly moves, in the falls that set the size and in
  each half (rules 8, 9); every characteristic's split stays in the output (nothing filtered). The next levels read
  the first named group (rule 6: the cases of the claim they explain).
- It replaces the box step: the market type is one of the characteristics.

**First run, v8, against the side-only chain** (`v8coins_run/` against `v8_run/`, the same records):
| Level | Side only (`v8_run`) | With "on which coins" (`v8coins_run`) |
|---|---|---|
| 1 | long when the market falls hard or falls (side -334.2 points) | the same, **mostly on coins moving on their own** (-204.4 of the position's -298.6 points with 52 % of the exposure; -1.28 usual moves per unit of risk against -0.63, t -14.0), **coins in rising agitated markets** (-75.8 with 17 %; -1.54, t -10.5) **and more volatile coins** (-155.1 with 31 %; -1.16, t -9.1) |
| 2 | keeps 75 % of its long exposure before falls (t -4.2) | on coins moving on their own: keeps 77 % (t -3.3) |
| 3 | signals 52 % of the exposure, keep 69 %; holding periods 49 %, keep 82 % | signals 60 %, keep 78 %; holding periods 42 %, keep 78 %; loss in the worst falls on coins moving on their own: signals -35.2, holding periods -14.8, trade gate +0.3 |
What it adds: the loss is concentrated, per unit of risk, on coins that move on their own (twice the loss of coins
following the market), in rising agitated markets (the night's box chose rising calm by points; per unit of risk,
rising agitated loses more, -1.54 against -1.19, and rising calm does not hold in 2016-2018), and on volatile coins.
On those coins the timing is no worse (77 % against 75 %): they lose more because they fall harder when the market
falls, and there the signals step aside less (78 % against 69 %).
Not known yet: the characteristics overlap (61 % of the coin-days moving on their own are also volatile, against 51 %
for all; 31 % are in rising agitated markets, against 20 %); why coins moving on their own fall harder is measured, not
explained.
