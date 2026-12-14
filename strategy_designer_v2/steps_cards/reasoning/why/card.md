# Step card: the why (folder `why/`) — draft, under design with the operator

Status: being designed step by step from logic (operator, 2026-12-14). Only what is agreed is written here; the
objective, inputs, outputs and helper come once the step is settled. The step before is the facts (`../facts/card.md`).

## The question
Why does the portfolio lose money? Answered as a chain of "why", each level measured, down to the mechanism. Finding
the signal that would have avoided the loss is not the why: it is the how, and the research workflow's job.

## The form of the answer
A chain of levels, each written:

> **Why** <the previous level's "because", word for word>? **Because** <a new cause>. Measured: <the counts>.

The first level asks why the portfolio loses. A "because" that says the previous one again in other words is not a
level. A new cause names something more: a rule of the strategy, the information it reads, how it leaves a position,
what it was built and tested for. A cause not measured (in the data, or in the files: ideas, plans, code) is written
as a hypothesis.

## How to think (the standard rules; written so an agent reaches the same level on any portfolio)
1. **Start from the formula.** A result is position × move − costs. Every why is about one of these terms or about the
   alignment of the position with the move.
2. **The position is the forecast as the bot applies it**: the target follows the forecast (× the volatility factor,
   capped), the holding period keeps a bet for the idea's horizon after the forecast fades, the trade gate keeps small
   differences. Read the position, and split it into these parts when asking why it was held.
3. **A permission is not a cause.** What a strategy may do (its side, its holding period, its limits) bounds what it
   could have done; a one-sided strategy can still be flat. Ask what it chose within its permission. The permission
   tells only how much it could have helped.
4. **Never choose the cases by their result.** To know whether a decision saw an outcome coming, compare the decision
   across every outcome, the good and the bad. Cases chosen because they lost show only that they lost.
5. **Count, per strategy and in total**, so that a cause carried by a few strategies is seen as such.

## First real case (v8, explore half; operator's review 2026-12-14)
Measured in the session of 2026-12-14 (scripts in the session's scratchpad, not committed).
1. Why does the portfolio lose? Because it is long when the market falls.
2. Why is it long when the market falls? Because its strategies' timing does not see falls coming: its long
   strategies are exposed about 20 % of the time whatever the coin does next.
3. Why does their timing not see falls coming? Because they are not built to: each held long idea states "after this
   situation the coin rises on average over this horizon", reads only the coin's own signs of a rise (9 of 9: its own
   move, volatility, volume or day of the week; 0 of 9 reads the market as a whole), and is tested on its average
   rise. Nothing in them looks for a coming fall.
