# Step 2 (hypotheses): the reading (2026-12-14 ~00:40 UTC; expected outcomes: `expected.md`)

One call on campaign `v2test_20261213`'s facts (equal to the fourth campaign's): `claude-opus-5-5`, **0.4674 USD**, 64 s,
answer readable at once.
| Expected | Happened |
|---|---|
| 1. at most 1 USD, readable | yes: 0.47 USD, 1 call |
| 2. one position and a full address each | 9 of 9 written; 0 set aside as incomplete |
| 3. no two share (box, position) | 9 distinct pairs; 0 set aside |
| 4. none out of the step | 0 set aside by code; the 9 statements read by hand: each names a new strategy, none acts on held strategies or a rule |
| 5. counts | by position: both ways 2, rise without cost 3, rise with cost 2, hedge 2 (all four present); status: open 7, needs information 2 (H003, H005) |
| 6. 6 to 12 | 9 |
The 9 boxes, all different: 6 long (rising calm, rising agitated, choppy calm, choppy agitated, falling calm, falling
agitated), 3 short (rising agitated, choppy agitated, choppy calm).

**Finding (not fixed, for the designer):** H003 and H005 are `needs information` because their information reads
"price + volume (derivatives would help, but no data the workflow reads provides them today)": the code reads every kind
named, even one named as optional. A hypothesis that can be researched on price and volume is thus kept out of step 3.

The campaign `v2first_20261213`'s call (turn 1, the same facts): 10 written, 0 set aside, 0 needs information,
0.1836 USD; by position both ways 3, rise without cost 4, rise with cost 2, hedge 1.
