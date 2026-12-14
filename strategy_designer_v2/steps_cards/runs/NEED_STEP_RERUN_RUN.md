# The need step (steps 1 to 3 of the reasoning layer), corrected and rerun on a few portfolio versions

(Written before the change and the rerun, the designer, 2026-12-14. The operator: "Yes. Rerun of this agreed step
only - on several portfolio version (only a few). Then see the evolution of the analysis of the portfolio version, in
consideration of the strategy portfolio modified for each of them. Look for coherence between both".)

## The change (the agreed step, `reasoning/room/card.md`, section 0, in the operator's words)
1. **The votes read the market type, as the operator's summary says**, not the box the portfolio holds:
   - a loss place: **the portfolio loses in that market type** (every side it holds there) in at least 3 of its 5
     loss periods;
   - away from the losses: **that market type is rarer than usual** among the portfolio's coin-days in at least 3 of
     the 5 loss periods.
   Before, both rules read the box (the market type and the side the portfolio held): a hedge was proposed on the side
   that loses (a long strategy where the longs lose), and a short box looked "away from the losses" whenever the
   portfolio rarely held shorts there. A box (market type, side) takes its market type's verdict; the side stays a
   research target of its own (the research run needs one).
2. **The need sentence**, written by code for every target with room: "I need: a <side> strategy that earns in
   <market type> markets <while the portfolio is falling | while staying out of the portfolio's loss periods: dates |
   both in normal times and while the portfolio is falling | more than it adds to the portfolio's loss periods>.
   Because: <the vote's count and numbers>."

## Cases
Live v8, v14, v21, v24 (the test files of `runs/reasoning_layer_v2_test/portfolios/`: each version's weights, sized as a
real version would be). Code only, no model call.

## Expected outcomes (before)
1. On v8: rising calm and choppy calm are loss places (5 and 3 of 5 votes before, on the long side), now for both
   sides; falling agitated is away from the losses (4 of 5) for both sides; fewer "away" targets on the short side than
   before (9 to 10 of 12 boxes passed).
2. Every target with room has one need sentence, its count and its numbers.
3. **Coherence:** every change of a verdict or of a need's numbers between two versions is explained by what differs
   between them: a strategy added or removed (its points in that market type during the loss periods), or loss
   periods that moved. A change with no such explanation is a defect to find.
