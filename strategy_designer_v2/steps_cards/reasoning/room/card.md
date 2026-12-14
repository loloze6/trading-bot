# Function card: room (the reasoning layer's step 3; built 2026-12-13 on the decided design)

(Sections of `../../HOW_WE_DESIGN_A_CARD.md`, adapted: no model call, so no prompt, model or variants. The rules are
`../../common/hypothesis.md`, "The one check before research: is there room?"; this card applies them and adds no rule.)


**Since 2026-12-14 (adjustments A1 and A2, `../../runs/REASONING_LAYER_V2_TEST_RUN.md`): `--pairs` checks every
(box, position) pair first (`C_run/pairs.json`, all 48 kept with their numbers); each fall is one case: hedge / both
ways have room when the portfolio's points in the box are below zero in more falls than not (at least 3 of 5); rise
without cost when, in more falls than not, the box's share of the portfolio's coin-days in the fall is below its share
the rest of the time; never on the falls' days pooled. Where the table below says otherwise, this paragraph rules.**

## 0. In plain words (the operator's summary, 2026-12-14; steps 1 to 3 of the layer)
**The objective: a research direction focused by a need: "I need a strategy that ...".** The layer enriches the
portfolio with a new strategy; it never removes or re-weights the strategies it holds (R4).
1. **The loss periods:** the portfolio's 5 worst falls, each one vote.
2. **Each market type is sorted by the votes** (at least 3 of 5):
   - **a loss place**: the portfolio loses there during the loss periods;
   - **away from the losses**: the market type is rarer than usual during the loss periods.
   A type can be both, or neither (then dropped).
3. **The need, one sentence per market type kept:**
   - a loss place: **"I need: a strategy that earns in <market type> markets while the portfolio is falling"**
     (a remedy: the falls get smaller, so the account can be sized bigger and everything earns more);
   - away from the losses: **"I need: a strategy that earns in <market type> markets, while staying out of the
     portfolio's loss periods"** (an extra gain without extra loss).
Nothing guarantees the need is met in advance: the judge measures the strategy found inside the real portfolio
(today after the research run, by hand on 2026-12-10).
On the live v8 (2026-12-14): rising calm is a loss place (the portfolio lost there in 5 of 5 periods, −22.63 points);
falling agitated, long is away from the losses (rarer than usual in 4 of 5 periods; our one success, `122-02.d1`, is
there).
**Open (2026-12-14, the designer's review):** (a) the need is not yet written as a structured sentence: today the
direction's theme ends with a generic line ("What the portfolio needs: ..."); (b) the hedge rule reads the loss on the
same side as the box (a long strategy proposed where the longs lose): the loss to cut is the portfolio's in that
market type, and the remedy is the side that earns when it falls (to correct, on the operator's go).

## 1. Business objective, one question
**Does the portfolio leave room, in this box, for a new strategy in this position?** (`hypothesis.md`: the one check
before research; the portfolio's side only, never the market's.)

## 2. Input
- The campaign's hypotheses (`reasoning/hypotheses/C_run/H*.json`), those with status `open` and no verdict yet.
- The live portfolio's records (default `trading-bot/portfolios/v8_24coins/portfolio.json`), read by the comparison
  tool's own functions (`../comparison/helper/compare.py`: `load` with subject `strategies`, `falls_of`, and `label`
  for the `fall` and `box` splits): no second copy of a rule.

## 3. Output
```
reasoning/room/C_run/place.json      the place of every box (once per campaign): the falls, and per box the portfolio's
                                     coin-days and shares in the falls and the rest of the time, its points by fall and
                                     the rest of the time, the falls it lost in, each held strategy's points there; the
                                     market state's shares beside (shown, never in a rule)
reasoning/room/C_run/H<nnn>.json     one verdict per hypothesis: box, position, rule, room, verdict (supported /
                                     rejected), bar, numbers; rejected ones kept
reasoning/room/C_run/check_<slug>.json  a (box, position) checked by hand (--check)
```

## 4. What room is (`hypothesis.md`)
**The place** is what the portfolio itself does in a box, on its records. **The portfolio's falls** are its 5 deepest
falls (the diagnosis set's, `compare.falls_of`); **the rest of the time** every other day. **A box** is the coin's own
regime at the previous close and the side the portfolio held then (the comparison tool's `box` split). **Points**:
100 × the strategies' parts of the day's return, summed.
| Position | Room when (a sign or a comparison, no fitted number) |
|---|---|
| hedge, both ways | the portfolio's points in the box during its falls are below zero |
| rise without cost | the box's share of the portfolio's coin-days during the falls is below its share the rest of the time (shares of every coin-day of the portfolio, every box and side, unknown regimes included) |
| rise with cost | never refused: the bar is written |

## 5. The fields of a verdict
- **`room`, `verdict`**: true / supported, false / rejected. For: the chain (a direction, or a step back). Used by:
  step 4, step 2's step back. Without it: research on a box that leaves no room.
- **`numbers`**: every number the rule read, and the rest of the box's place. For: the rule replayed or challenged
  later (the operator, 2026-12-13: a "no room" verdict is never researched, so its error would stay invisible). Used by:
  the operator, `replay.md`. Without it: a rejection nobody can check.
- **`bar`**: "In <box>, the strategies the portfolio holds make X points the rest of the time and Y points in its 5
  deepest falls (lost in k of them), carried by n held strategies". For: the research direction (what a new strategy
  must beat). Used by: the chain's theme. Without it: a direction blind to what the portfolio already does there.

## 6. Storage and naming
`C_run/` per campaign; the place computed once per campaign and portfolio.

## 7. The AI
None: the verdict is code (`hypothesis.md`: "the verdict is given by code").

## 8. Quality criteria
The place agrees with the diagnosis's `falls_by_box` cell by cell; every verdict reproducible from its numbers.

## 9. Fixed inputs
v8; the hypotheses of `../hypotheses/v2test_20261213_run/`; the fixed check "falling agitated, long", rise without cost.

## 11. Who judges the output
The operator, on the kept numbers; the room rules are the operator's to change, proven by a rerun.

## 12. Done when
Tests pass (`helper/test_room.py`) and the validation meets `validation/expected.md` (`validation/reading.md`).

## 14. What this function does not do
It does not judge whether the market behaviour exists or pays (the research's steps 5 and 6), nor rank.
