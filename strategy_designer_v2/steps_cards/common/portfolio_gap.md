# The portfolio's gap: where its falls come from, and what it lacks there

**2026-12-18: the code that computed the gap table (`portfolio_gap.py`) and its readers (the diagnosis and the cycle) were removed (`../runs/NIGHT_20261218_CLEAN_UP_RUN.md`, b1, b2); today's chain does not use it. Still cited: its measure, points of return added, by the comparison (`../reasoning/comparison/`, `comparison.md`).**

(Shared definition. **Status: proposed 2026-12-11** (session night20261210_layer_gap, from the night's step back,
`../runs/NIGHT_20261210_REASONING_DIRECTION_RUN.md`, phase D); used by the reasoning layer's diagnosis and cycle;
awaiting the operator. Code: `portfolio_gap.py`.)

## Business objective, one question
**Where would a new strategy make the portfolio stronger?** The portfolio is judged on its return per unit of fall
(the judge: the return at the accepted fall, `change.md`). A new strategy makes it stronger when it **earns when the
portfolio loses**, or **moves apart from what the portfolio holds**; one that earns where the portfolio already earns,
and falls with it, adds fall with its return (the night of 2026-12-10: two real and paying long strategies, found where
the portfolio "earned less than holding in rising markets", both lowered the live portfolio).

## Definition
**The portfolio's gap is where its falls come from: its loss in points of return, by market state and by the side it
held, over its deepest falls, each fall one case; read beside its loss on its days of loss, and beside how much each
strategy it holds moves with it. Read on all years (no date split: R1).**
| Word | What it is, in plain words |
|---|---|
| **market state** | the coin's own regime at the previous close (`regime.md`: trend and agitation, e.g. "falling agitated") |
| **box** | a market state and the side held there ("falling agitated, long"; `target_box.md`) |
| **points** | the portfolio's return added over the days, in percentage points (its parts by coin and strategy, after costs, sum to its daily return, so the cells of one fall sum to that fall's loss) |
| **deepest falls** | the portfolio's 5 deepest peak-to-trough falls (`measures.md`; the comparison tool's `fall` split); each fall is one case, however many days it holds |
| **loss in a state** | the points the portfolio made in that state over the deepest falls, when negative (its opposite); 0 when it gained there |
| **falls lost in** | of the deepest falls, how many lost points in that state (the cases that carry it) |
| **days of loss** | every day the portfolio's return is below zero, over all years: the points by state on them |
| **moves with** | each held strategy's daily correlation with the portfolio's return (`comparison.md`, `correlation`), beside its share of the losses in the deepest falls (a strategy's share of the falls is a stable trait, 0.84: `../runs/STRATEGY_TRAITS_RUN.md`) |
Holding the same coins (the gap "against holding") is kept as a description of the market, not as the gap.

## How it is measured
Three comparisons of the diagnosis set (`reasoning/diagnosis/helper/diagnosis_set.json`): `falls_by_box`
(`points`, split `fall` × `box`), `loss_days_by_box` (`points`, split `portfolio_day` × `box`), `strategies_with_portfolio`
(`correlation`, split `strategy`). `portfolio_gap.by_state` adds the falls' cells by market state: the table "the
portfolio's gap by market state" in the diagnosis's facts.

## A research direction's gap size (`direction.md`, "gap size"; the ranking, `reasoning_cycle.md`)
**The portfolio's loss in points over its deepest falls, in the market state the direction's box names, carried by
the sides it held other than the box's side**, written by code (`portfolio_gap.gap_points`, the cycle) from the
campaign's diagnosis, never by the model. Why the other sides: a new strategy on the side that carries the loss falls
with it (the night of 2026-12-10: long strategies in rising calm markets, where the falls' losses are the portfolio's
longs); one on another side, or that stays out, can earn when they lose. Example (live portfolio, 2026-12-11): rising
calm markets, 24.11 points lost over the 5 deepest falls (in 5 of 5), long −22.63, flat −1.75, short +0.26: a short
direction there has a gap of 24.38 points, a long one 1.49. A direction with no box has no size ("size not measured",
ranked after).

## Why this cannot leak
A reading of finished records after the fact, by the reasoning layer; the market state is the regime at the previous
close; nothing here is read by a strategy.
