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

## Results (2026-12-14; `reasoning/room/need_<v>_run/`: place.json, pairs.json; code only)
**Expected outcome 1: met.** On v8, rising calm (5 of 5 periods lost, −24.11 points) and choppy calm (3 of 5, −17.51)
are loss places, now for both sides; falling agitated (rarer in 4 of 5), choppy agitated (4), rising agitated (4) and
falling calm (3) are away from the losses. Targets with room: 28 of 48 (hedge 4, both ways 4, rise without cost 8,
rise with cost 12); before the change 25, with "rise without cost" on 9 to 10 boxes. The "unknown" market type (no
regime label) is a loss place (3 of 5, −15.11) but no box exists for it: no target.
**Expected outcome 2: met.** Every target with room has its sentence, e.g. "I need: a short strategy that earns in
rising calm markets while the portfolio is falling. Because: in rising calm markets the portfolio lost money in 5 of
its 5 loss periods (−24.11 points in all)."
**Expected outcome 3 (coherence): met; every change traced, two of them fragile.**
| Versions | What differs | What changed in the analysis | Explained by |
|---|---|---|---|
| v14 vs v8 | + 047-01.b1, + 103-02.g1.d1.b1 | same votes and needs; choppy calm loss −17.51 → −18.89; falling agitated −0.10 → −0.23 | 103-02.g1.d1.b1 loses −2.49 in choppy calm during the falls; 047-01.b1 −0.26 in falling agitated |
| v21 vs v8 | + 103-02.g1.d1.b1, + 028-04; the other weights × 0.91 | same votes and needs; every loss smaller (rising calm −24.11 → −21.05); falls shallower (17.2 → 16.7 %, the short ones 12.3-13.4 → 10.7-12.7 %) | the dilution of the held strategies' weights; 103-02.g1.d1.b1 −2.26 in choppy calm |
| v24 vs v21 | + 122-02.d1 (falling agitated, long) | falling agitated in the falls −0.22 → **+0.54** (lost in 1 → 0); fall 1 starts 2025-08-13 instead of 2025-07-22; choppy calm becomes also "away" (rarer in 2 → 3 periods): +2 targets; rising agitated lost in 2 → 1 period | 122-02.d1 earns +0.56 in falling agitated during the falls; its gains moved fall 1's peak; the moved fall 1 shifts two votes **by tiny margins**: choppy calm's share in fall 1 10.7 % against 11.0 % usual; rising agitated's fall-1 points −0.009 → +0.029 |
**Reading.** The analysis moves only where the composition moves, and in the expected direction: the night's find
turns its own market type from a small loss to a gain in the falls. But a vote counts a −0.009-point loss like a
−24-point one, so a period that shifts by three weeks can flip a vote and add or remove targets: with 5 periods, the
borderline votes are visible only in the numbers. Suggestion (visibility, no gate): each need carries its votes'
margins, so a target that rests on a borderline vote is seen as such.

## The operator's two questions (2026-12-14, after the results)
**1. The vote says too much at the border: another way (proposal, not built).** The median across the 5 loss periods
is the continuous form of the 3-of-5 vote (its sign gives the vote; each period stays one case, so one long period
cannot dominate), and its size says how strong the need is:
- **loss strength** = the median share of each period's loss carried by the market type;
- **away strength** = the median presence of the market type during a period against usual (−100 % = absent).
| Market type | v8 loss strength | v8 away strength | v21 away | v24 away |
|---|---|---|---|---|
| rising calm | 42 % | +300 % | +300 % | +291 % |
| choppy calm | 34 % | +30 % | +30 % | **−3 %** (the flip of the vote, now a near-zero size) |
| unknown | 25 % | −19 % | −19 % | −13 % |
| falling calm, rising agitated, choppy agitated, falling agitated | 0 % | −100 % | −100 % | −100 % |
No yes/no: a borderline case weighs near nothing instead of adding or removing targets; how the strengths enter the
ranking is the ranking's review.
**2. Did each strategy added between versions follow a need, and did it make the portfolio stronger?** (its points in
v8's loss periods and the rest of the time, read in the version that holds it; the judge's `add` on v8,
`reasoning/rank/gains/v8_24coins_7a9fd8788afa.json`, smaller gain = all years / from 2022)
| Strategy | Where it trades | v8's need there | Its behaviour (falls / rest) | Followed the need? | Judge on v8 | Coherent? |
|---|---|---|---|---|---|---|
| 122-02.d1 | falling agitated, long | away (4 of 5; −100 %) | +0.40 / +4.51 | yes: earns and stays out (earns a little in the falls) | helps (+2.14 / +1.25) | **yes** |
| 103-02.g1.d1.b1 | choppy calm, long | loss place (3 of 5; 34 %) | −2.25 / +8.69: rise with cost, 3.9 to 1 (the held there: 3.7 to 1) | as "rise with cost", at the bar | helps (+0.56 / +0.84) | **yes** |
| 047-01.b1 | falling agitated, long | away (4 of 5) | −0.25 / +5.79 | mostly yes (a small loss in the falls) | does not help (−0.35 / +0.01) | **no: not explained** |
| 028-04 (hourly) | spread: rising calm, unknown, rising agitated… | mixed (rising calm: loss place 5 of 5) | −2.24 / +24.01 | rise with cost, 10.7 to 1 | does not help (−4.71 / −2.97) | **no: not explained** |
**Reading.** Two of four additions behave as their need predicts; two earn far more than they cost in the loss
periods, yet the judge says they weaken the portfolio. Not explained by the analysis's numbers. A candidate reason,
to verify: the need step reads the falls of the portfolio on its 24 coins, while the judge's size reads the worst fall
at the factors on the common records' coins (`sizing.md`): two different "falls". (047-01.b1's judge row equals
036-01.g1.b1's to four decimals, both "scaled-fall-rebound-more-coins": probably one idea tested twice under two
names; to verify.)

## The two sets of falls, verified (the judge's `add` on v8, 2026-12-14; files in the designer's scratchpad)
| Added to v8 | The portfolio's worst fall, its 24 coins (what the need step reads) | The worst fall at the factors, the common records' coins (what sets the size) | Size | Return at the accepted fall, all years |
|---|---|---|---|---|
| none (v8) | 17.23 % | 21.38 % | 0.9355 | 46.72 % |
| 122-02.d1 | 17.05 % (−0.18) | 20.70 % (−0.68) | 0.9662 | 48.86 % |
| 103-02.g1.d1.b1 | 17.16 % (−0.07) | 21.07 % (−0.31) | 0.9492 | 47.28 % |
| 047-01.b1 | 17.24 % (+0.01) | **21.64 % (+0.26)** | 0.9242 | 46.37 % |
| 028-04 | **16.94 % (−0.29)** | **23.11 % (+1.73)** | 0.8654 | 42.01 % |
**Verified.** On the portfolio's own coins, 047-01.b1 leaves the worst fall unchanged and 028-04 makes it smaller, as
the need step reads them; on the common records' coins at the factors, both deepen the worst fall, the size shrinks,
and the return at the accepted fall drops. The size effect alone: 028-04 −3.5 of its −4.7 points (46.72 × (1 −
0.8654 / 0.9355)); 047-01.b1 −0.56, more than its −0.35 (its own return adds about +0.2 at the same size).
**Cause:** "the portfolio's falls" in the need step are not the falls that decide "stronger": the size is set by the
worst fall at the factors, measured by `sizing.md` on the common records' coins (a rule of the portfolio creation,
level 2, not changed here).
**Fix proposed (one definition, one place):** the need step's loss periods are the 5 deepest falls of the series whose
worst fall sets the size (the sizing's own frame: common records' coins, at the factors), read with the sizing's code.
Then the four additions rerun: expected, all four coherent.

## The fix applied: the loss periods read in the sizing's frame (2026-12-14; the same frame with the strengths: `reasoning/room/needC_<v>_run/`)
`room.observations` now reads the sizing's own series (`Book.common_records`, `sizing.factors`, `sizing.combined`,
`sizing.at_coin_factors`; the books' terms checked to sum to the series): v8's worst fall there is 21.38 %, the size's
own. Targets with room: v8 34, v14 30, v21 44, v24 34 of 48 (before: 28, 28, 28, 30).
**Expected outcome ("all four additions coherent") not met by the fix alone.** In this frame 047-01.b1 makes −0.51 in
the falls and +7.66 the rest of the time, 028-04 −5.16 and +25.20: their points still say "help".
**What explains the judge, measured (each addition's points in each loss period; the judge's factors with and without):**
| Added | Points in the worst fall (fall 1, the one that sets the size) | The coins' normal-day swing (default coin factor, none → with) | Worst fall at the factors | Judge | Coherent with its need? |
|---|---|---|---|---|---|
| 122-02.d1 | **+0.52** | 1.282 → 1.273 | 21.38 → 20.70 | helps | yes: away from the losses, and earns in the worst fall |
| 047-01.b1 | **−0.46** | 1.282 → 1.282 | 21.38 → 21.64 | does not help | yes: its need said "stay out of the loss periods"; it loses in the worst one |
| 103-02.g1.d1.b1 | −0.57 (in v14) | 1.282 → **1.249** (it adds swing on normal days: every coin scaled down) | 21.38 → 21.07 | helps | partly: it helps through the swing, which the need does not read |
| 028-04 | **−2.68** | 1.282 → **1.350** (it calms normal days: every coin scaled up) | 21.38 → 23.11 | does not help | yes: it loses in every fall, and its calm is scaled back up (principle P4) |
**Reading.** Two mistakes of mine, now seen: (1) the comparison "points in the falls against points the rest of the
time" has no common unit: a point in the worst fall moves the size of everything (about 46.72 / 21.38 = 2.2 points of
yearly return per point of fall), while the rest of the time's points add up over ten years; (2) the size also follows
the normal-day swing (principle P4: a change that only calms the portfolio is scaled back up). Read on the worst fall,
4 of 4 additions behave as their need says; 103-02.g1.d1.b1's help comes through the swing. The need step says where
to search; whether a find makes the portfolio stronger stays the judge's measure.
**New instability seen:** in the sizing's frame the 4th and 5th falls are near ties (12.2 to 14.4 %), so a version
can swap one (2019-06-26 to 2019-12-05 enters v14, v21, v24): v21 gets 44 targets with room against 34 on v8.

## The median strengths adopted (the operator: "Go, adopt the median strengths"; `reasoning/room/needC_<v>_run/`)
Room is unchanged in sign (the median's sign is the 3-of-5 majority): v8 34, v14 30, v21 44, v24 34 targets. Each
target now carries its strength; the need sentence states it.
| Market type | Loss strength v8 / v14 / v21 / v24 | Away strength v8 / v14 / v21 / v24 |
|---|---|---|
| rising calm | 42 / 25 / 23 / 24 % | −246 / −65 / −56 / −65 % |
| choppy calm | 25 / 35 / 16 / 16 % | **+56 / −52 / +56 / −23 %** |
| unknown | 24 / 30 / 36 / 30 % | 18 / 0 / −12 / 0 % |
| falling calm | 0 / 14 / 9 / 17 % | **+100 / −29 / −31 / −29 %** |
| choppy agitated, falling agitated, rising agitated | 0 to 1 % | 73 to 100 % |
**Reading.** The borderline votes now weigh what they are (a loss strength of 1 % instead of a vote). A second source
of change remains, seen in the bold rows: which falls are among the 5 moves between versions (the 4th and 5th are
near ties, 12.2 to 14.4 %, between 4-day crashes and slides of 5 months: 2022-06-18 to 11-09 in v8 and v21,
2022-11-05 to 11-09 in v14 and v24; 2019-06-26 to 12-05 enters v14, v21, v24), and a long slide holds the market
types about as usual while a crash holds few. Not changed; to watch on the next versions.
**Words:** `direction.md` already uses "a box's need" for level 1's box chooser (the money a full position would make
there); the layer's "need" is the operator's "I need a strategy that ...": two meanings of one word, for the clean-up
list.
