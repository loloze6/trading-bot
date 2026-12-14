# Step card: the why (folder `why/`) — draft, under design with the operator

Status: being designed step by step from logic (operator, 2026-12-14). Only what is agreed is written here; the
objective, inputs, outputs and helper come once the step is settled. The step before is the facts (`../facts/card.md`).

## The question
Why does the portfolio lose money? Answered as a chain of "why", each level measured, down to the mechanism. Finding
the signal that would have avoided the loss is not the why: it is the how, and the research workflow's job.

## How to think (the standard rules; written so an agent reaches the same level on any portfolio)
1. **Start from the formula.** A result is position × move − costs. Every why is about one of these terms or about the
   alignment of the position with the move.
2. **The position is the forecast as the bot applies it**: the target follows the forecast (× the volatility factor,
   capped), the holding period keeps a bet for the idea's horizon after the forecast fades, the trade gate keeps small
   differences. Read the position, and split it into these parts when asking why it was held.
3. **A permission is not a cause.** What a strategy may do (its side, its holding period, its limits) bounds what it
   could have done. A strategy allowed one side only can still be flat. Ask what it chose within its permission, not
   what it was allowed to do. The permission tells how much it could have helped (step aside, or earn from the move).
4. **Ask why again until the answer is a decision** taken at a close with what was known then; then ask why that
   decision was taken. A level not measured is written as a hypothesis, never as a finding.
5. **Test a decision against what followed, over all days.** Group the days by what then happened (bands of the move,
   both directions) and compare the exposure in each group (share of time exposed, average position). If the exposure
   does not change with what followed, the decision did not see it coming. Never read the losing days alone: they are
   the days the positions were wrong, by definition, so they cannot show why.
6. **Split a decision into its parts**: entered at the last close; kept with the forecast still on; kept by the
   holding period after the forecast faded. Each part is a different rule of the strategy.
7. **Compare the signal before each outcome.** If the forecast is as strong before the outcome that lost as before the
   one that gained, the strategy's information does not tell them apart.
8. **Count, per strategy and in total**, so that a mechanism carried by a few strategies is seen as such.

## First real case (v8, explore half; operator's review 2026-12-14)
Measured in the session of 2026-12-14 (scripts in the session's scratchpad, not committed): level 1, the portfolio
loses when it is long and the market falls; level 2, its long strategies are exposed about 20 % of the time whatever
follows (no step aside before falls); level 3, their forecast is as strong before a fall of more than 5 % as before a
rise of more than 5 %.
