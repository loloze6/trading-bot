# Reasoning layer v2: each step tested against its objective, on several portfolio versions

(Written before any result, the designer, 2026-12-14 ~00:45 Paris. The operator: "test it on possibly several test
case - portfolio versions? Look at each step and see if it reaches its own objective or note adjustment. Then apply
adjustments and see if results improved. Remember that adjustment MUST be standard, not patching results.")
Build and first tests: session on branch `reasoning_layer_v2` (steps 2 to 4 of `common/hypothesis.md` and
`common/reasoning_cycle.md`, decided 2026-12-13).

## Purpose
Know, step by step, whether the layer's four steps reach their own objective on more than one portfolio, before any
research money follows its directions.

## Test cases (portfolio versions)
| Case | Why |
|---|---|
| live v8 (24 coins) | the portfolio the layer is for today |
| v24 (v23's 17 + 122-02.d1) | the same portfolio with the night's find: the room and the rank should move where the find sits |
| v14 and v21 (17 strategies each) | other compositions of the same generation |
| v6 (11 strategies, the older generation) | a different portfolio, to show the steps are not fitted to v8 |
| **out of time**: v8 with the research history cut at v8's date | the ranking uses only what was known then; read where later research found strategies that strengthen the portfolio |
A version the steps cannot run on (no sized portfolio file, no records) is reported with the reason, not forced.
**Why this can't leak:** the out-of-time case reads only tries and finds dated before the version; every room rule
reads the version's own records.

## Each step's objective, and what shows it is reached (fixed before)
| Step | Objective | Reached when |
|---|---|---|
| 1 Diagnosis | the version's facts, the same each time | a rerun gives identical facts, on every case |
| 2 Write hypotheses | strategies the portfolio lacks, each with one position and a full address, drawn from this portfolio's facts | every hypothesis in the frame; no two share (box, position); every fact it cites exists in the facts; the hypotheses differ between versions whose facts differ (not generic) |
| 3 Room | keep only positions the portfolio leaves room for | verdicts recomputed by hand agree; it keeps some and rejects some (a filter that keeps all or none on every case decides nothing); the night's success box (falling agitated, long, rise without cost) has room on v8 |
| 4 Rank | order the directions by expected gain | the same seed gives the same order; out of time: the boxes where later research found a strengthening strategy rank in the upper half more often than not (a weak test: report the counts) |

## Expected outcomes (before)
1. Steps 1 and 4's reproducibility hold on every case.
2. Step 2 meets its frame checks; the risk: hypotheses look the same across versions (generic), or cite facts loosely.
3. Step 3 discriminates (some kept, some rejected) on most cases.
4. Out of time, the rank is not better than chance (too few finds): reported as such, not as a failure of the rule.

## Adjustments: the rule
An adjustment is a change to a general definition (`common/`), justified by the step's objective it fails, the same
for every case, written with its expected effect before the rerun; never a number or a case-specific rule made to
pass one case. Proof: all cases rerun, before and after, compared.

## The plan in autonomy (the operator, 2026-12-14 ~00:50 Paris: "when you are reaching a state that you consider good
enough please launch a run following the direction output. Then analyze it and identify improvements ... I will go off")
1. Read the build session's results against the objectives above; decide the adjustments that are standard (the rule
   above); have them applied and every case rerun; compare before and after.
2. "Good enough" (the designer's bar, fixed now): steps 1 and 4 reproducible on every case; step 2 inside its frame on
   every case and not generic; step 3 discriminating on most cases; no open defect that changes a direction's box or
   theme. Not required: the out-of-time rank beating chance (too few finds to show it).
3. Then merge the branch into the working branch (no loop runs on it), and launch one research run on the top direction
   of the live portfolio (`run_brief --theme ... --target-box ... --data-use 2`, a 30 USD budget, as the night's runs),
   in a session so a container restart does not kill it; its purpose and expected outcomes written before it starts.
4. Read the run (ideas, real, paying, the judge on any find) and step back: improvements to the layer or elsewhere in
   the workflow, each with its evidence; written here, nothing built without the operator's go except fixes of defects
   the run reveals.

## Adjustments decided (the designer, 2026-12-14 ~02:50 Paris, before any rerun; the session's results: its branch)
| # | The objective it fails | Change (general definition) | Why it is standard | Expected effect |
|---|---|---|---|---|
| A1 | step 2 not reproducible (5 of 14 pairs shared on the same facts); step 3 decides nothing (38 of 38 kept) | `hypothesis.md`: code checks room on all 48 (box, position) pairs first; the AI writes behaviour and information for the pairs with room | a small finite grid is enumerated, not sampled | the same facts give the same pairs every time; room keeps some pairs and refuses others on every case |
| A2 | room reads the falls as one block (fall 1 holds 7,104 of 7,241 coin-days) | `hypothesis.md`: each fall is one case; room in at least 3 of the 5 falls, for **both** room rules (hedge too, one rule) | P6, already a principle: one episode is one case | falling agitated long, rise without cost: room on v8 (4 of 5 falls); fewer hedge pairs where only fall 1 lost |
| A3 | the chance undefined with no find (out of time cannot run) | `reasoning_cycle.md`: overall rate (finds + 1) / (tried + 2) | Laplace's rule of succession | out of time ranks |
| A4 | 8 of 47 hypotheses kept out by an optional kind of information | `hypothesis.md`: `information` lists only the kinds needed | a field means one thing | "needs information" only when a needed kind is missing |
| A5 | 92 of 113 finds placed nowhere (rank almost flat: every box about 4 %) | `reasoning_cycle.md`: tries and finds placed by rule 1 (`combine.boxes_of`, where the book's record holds positions) | the portfolio creation's own placement: one place for each thing | most finds placed; chances and gains differ between boxes |
Not decided by the result of one case: A2 applies P6 to both rules, whatever it does to the night's success box.

## Adjustment decided after the results (the designer, 2026-12-14 ~04:30 Paris, before its rerun)
| # | The objective it fails | Change (general definition) | Why it is standard | Expected effect |
|---|---|---|---|---|
| A6 | the chance's two counts come from different populations: every find is placed (A5), a try only when its book is in the register (1,606 of 2,039 tried ideas have none), so the rate reads 0.447 | `reasoning_cycle.md`, "the chance": until every tried idea carries its rule-1 boxes, the chance is the overall rate (finds + 1) / (tried + 2) over **all** tried ideas, the same for every box, one value drawn per campaign from Beta(finds + 1, tried − finds + 1); what a find adds stays per box (rule-1 placed finds) | a rate's two counts from the same population | the chance about 0.05 (114 / 2,041 = 0.056); the order of the boxes comes from the gain draws only. Rerun: v8 only, seed 20261214, before and after compared |
Reading 1 of the results after A1-A5 (the pairs hardly move between versions): **not a defect** (the designer): v8, v14,
v21 and v24 share most strategies and all 5 falls, so the same pairs are expected; a box absent from a short fall really
was absent. Kept as it is.

## Results, before the adjustments
(The build session, branch `reasoning_layer_v2`, 2026-12-14 ~01:00-01:40 UTC. Nothing adjusted after reading; one
defect of the build was fixed before any reading was used (room's coin-day count, below). Model spend on this addition:
1.47 USD (three step 2 calls); the whole session: 2.12 USD.)

### The cases
| Case | Portfolio file | Ran? |
|---|---|---|
| live v8 | `trading-bot/portfolios/v8_24coins/portfolio.json` | yes (campaigns `v2test_20261213`, `v2first_20261213`) |
| v24, v14, v21 | `runs/reasoning_layer_v2_test/portfolios/v<N>_24coins.json`: the live file with `research_version` v<N>, sized again for v<N>'s weights in the judge's frame (`Book.version_factors`, `make_portfolios.py`); check: the same build of v8 gives the live file's coin factors, correlation factor (1.5633) and size (0.9355 against 0.9357, rounding) | yes (campaigns `casev24_20261214`, `casev14_20261214`, `casev21_20261214`, seed 20261214) |
| v6 | none | **no**: v6 holds `night8_risingagitated_run__060-01.g1.d2.d1_own-range-close-height-fade_1d`, which is no longer in the rebuilt register (`books.json`): its records cannot be read (`KeyError` in `backtest.coin_days`). Not forced |
| v8 out of time (history before v8's `made_utc`, 2026-12-02T13:31Z) | steps 1 to 3: v8's (`v2first`); step 4 with `rank.py --until` (verdicts dated by their run's journal, step 5 line; the candidates of the last version made by then, v8's 122) | **step 4 fails**: 90 placed tries, **0 finds** (175 tries undated, left out): the overall rate is 0 and the chance's range Beta(finds + rate, ...) = Beta(0, ...) is undefined (`ValueError: a <= 0`) |

### Step by step, per case (counts)
| Step | Criterion | v8 | v24 | v14 | v21 | Reached? |
|---|---|---|---|---|---|---|
| 1 Diagnosis | a rerun gives identical facts | 16/16 equal (twice, and = `fourth_20261211_run`) | 16/16 equal | 16/16 equal | 16/16 equal | **yes** |
| 2 Hypotheses | in the frame; no two (box, position); every fact cited exists | 9 and 10 written, 0 set aside; citations 26 and 31, 0 unknown section, 0 number not in the facts | 10; 0 aside; 31 cit., 0 bad | 10; 0 aside; 34 cit., 0 bad | 8; 0 aside; 28 cit., 0 bad | **yes** |
| 2 | not generic: differs between versions whose facts differ | two calls on the **same** v8 facts share 5 of 14 (box, position) pairs | v8 vs v24: 6-7 of 12-14 shared | v8 vs v14: 5-9 of 11-14 | v8 vs v21: 3-5 of 12-15 | **cannot be shown**: the call's own variation (5 of 14 on the same facts) is as large as the variation between versions (3 to 9 shared) |
| 2 | (status) | needs information 2 and 0 | 2 | 3 | 1 | 8 of 47 hypotheses kept out of step 3, most for a kind named only as optional ("price + volume (derivatives would help...)") |
| 3 Room | hand check agrees | H002: −6.302 −6.044 −5.227 = −17.573 < 0 (room); the fixed check by hand: 495/7,241 ≥ 3,189/49,150 (no room) | the code's numbers equal `falls_by_box` 75/75 cells (v8) | | | **yes** |
| 3 | keeps some, rejects some | 7/7 and 10/10 with room | 8/8 | 7/7 | 7/7 | **no: 38 of 38 kept** on every case |
| 3 | the night's success box (falling agitated long, rise without cost) has room on v8 | **no room**: share 6.84 % in the falls vs 6.49 % the rest | no room (11.0 % vs 8.3 %) | no room (10.3 % vs 8.2 %) | no room (7.1 % vs 6.6 %) | **no** |
| 4 Rank | same seed, same order | identical (seed 20261214, twice) | identical | identical | identical | **yes** |
| 4 | rising calm long (finds all negative) ranks low over 1,000 draws | mean rank 11.97 / 12 | 11.99 | 11.97 | 11.98 | yes |
| 4 | out of time: later strengthening boxes in the upper half | — | | | | **not testable**: 0 finds before v8's date (above) |
The judge on the 21 placed finds, per case (what a find adds, the smaller of its two gains): v8 3 positive (122-02.d1
+1.25, 103-02.g1.d1.b1 +0.56, 103-02.d1.e2 +0.30); v24 (holds 122-02.d1: read by `remove`, +0.65) 3 positive; v14 3
positive (122-02.d1 +1.17); v21 2 positive (122-02.d1 +0.62). 0 judge errors in 84 runs.
Top direction per case (seed 20261214 for v24, v14, v21; the clock's 1912916039 for v8): v8 H002 choppy calm long, hedge;
v24 H003 choppy calm long, both ways; v14 H004 rising agitated long, hedge; v21 H001 choppy calm long, both ways. Every
expected gain is within ±0.5 point (the chance is about 4 % in every box).

### What the readings show
1. **Step 3 decides nothing as wired:** the model sees `falls_by_box` and writes only positions the facts already allow;
   rise with cost never fails. Applied to all 48 (box, position) pairs, the same rules give room to 28 (v8, v14, v21) and
   27 (v24) and refuse 20-21: the rules discriminate, the order of steps 2 and 3 does not let them.
2. **Step 2 is not reproducible enough to show it reads the portfolio:** on the same facts two calls share 5 of 14 pairs.
3. **"Rise without cost" reads the falls as one block:** fall 1 lasts ten months (7,104 of v8's 7,241 coin-days in the
   falls); falls 2 to 5 last 2 to 8 days. Falling agitated long is rarer than the rest of the time in **4 of the 5 falls**
   (0 coin-days in falls 2 to 5) and not rarer in fall 1 (6.97 %): the block's share is fall 1's.
4. **The chance is undefined with no find**, and 92 of 113 finds (82 %) are not placed at all (their plan names no
   regime, or a wider one, or the side is unknown); placing by `target_box.holds` (a wider regime holds its two
   narrower ones) would add 3 finds (24) and 97 tries (616): most unplaced finds name no regime.
5. **Information:** a kind named as optional sends the hypothesis out of step 3 (8 of 47).

### Adjustments proposed (each a change to a general definition, the same for every case; none applied)
| # | Definition | Change | Expected effect |
|---|---|---|---|
| A1 | `hypothesis.md`, the order of steps 2 and 3 (`reasoning/README.md`) | **The room is checked on every (box, position) pair first (code, 48 pairs); the model then writes the market behaviour and information for the pairs with room** (one call, the pairs given), instead of choosing pairs itself | step 3 discriminates by construction (28 of 48 kept on v8, 27 on v24); step 2's (box, position) become reproducible and move with the portfolio's place (on v24, falling agitated long hedge/both ways leave, +0.41 points in its falls); the model's variation is left to the behaviour's words |
| A2 | `hypothesis.md`, "the portfolio's falls" / the rise-without-cost rule | **Each fall is one case (P6, already in the card's words): room when the box is rarer than the rest of the time in more falls than not** (a sign across the 5 falls), not in their pooled coin-days | falling agitated long, rise without cost: room on v8 (rarer in 4 of 5 falls); one long fall no longer decides alone |
| A3 | `reasoning_cycle.md`, "the chance" | **The overall rate with one success and one failure added (Laplace): (finds + 1) / (tried + 2)**, so the range is defined when no find exists yet | out of time: a ranking exists (every box at the prior, the gain draw 0: the test stays weak, as expected); today: the rate moves from 0.0405 to 0.0422, the order unchanged in the 1,000-draw means (to verify by rerun) |
| A4 | `hypothesis.md`, the field `information` | **`information` lists only the kinds the strategy needs; a kind that would only help is not written** (the prompt and the field's words) | the 8 of 47 hypotheses kept out by an optional kind reach step 3 |
| A5 | the placement (`direction.md`, "tried and placed"; `target_box.failed_tries`) | not proposed now: placing by `holds` adds only 3 finds; the 89 others name no regime. **Noted for the operator**: the history the rank reads is a fifth of the finds | — |
A1 and A2 are the ones that change a direction's box; A3 and A4 change which cases can run. Proof, after the designer's
choice: every case rerun (seeds fixed), before and after compared.

## Results, after the adjustments
(Branch `reasoning_layer_v2`, 2026-12-14 ~01:00-03:40 UTC. A1 to A5 applied as decided, nothing else; every case rerun
with seed 20261214; campaigns `v8a_20261214` (live v8; `v8b_20261214`: a second step 2 call on the same facts),
`v24a_20261214`, `v14a_20261214`, `v21a_20261214`, `oota_20261214` (v8 out of time). Step 1's facts were not rerun:
A1 to A5 do not touch it; the proven facts were copied in. One defect of the chain fixed before reading (it computed
the finds' gains only when no gains file existed, so the first v8a ranking used the 21 old finds): the chain now judges
every placed find not judged yet; the rankings below use all 113. Model spend: 2.98 USD of the 4 (five step 2 calls:
v8a 0.6606, v8b 0.3088, v24a 0.7161, v14a 0.6428, v21a 0.6491; steps 3 and 4: none); the whole session 5.10 USD.)

### The cases
| Case | Ran? |
|---|---|
| live v8, v24, v14, v21 | yes, steps 2 to 4 |
| v6 | **no**, as before: its book `night8_risingagitated_run__060-01.g1.d2.d1_own-range-close-height-fade_1d` is not in the rebuilt register |
| v8 out of time (history cut at 2026-12-02T13:31:06Z for tries **and** finds; candidates of v8, 122; 175 undated tries left out) | **yes now** (A3) |

### Step by step, before and after, per case (counts)
| Step | Criterion | Before | After: v8 | v24 | v14 | v21 | Reached? |
|---|---|---|---|---|---|---|---|
| 1 | identical facts | 16/16 on every case | unchanged (not rerun) | | | | yes |
| 2 | in the frame; no two (box, position); facts cited exist | 47 written, 0 aside, 0 bad citation | 25 written (and 25 on v8b), 0 aside, 0 number not in the facts | 26, 0 aside, 0 bad | 25, 0, 0 | 25, 0, 0 | **yes** |
| 2 | reproducible: same facts, same pairs | 5 of 14 pairs shared | **25 of 25** (v8a vs v8b; `pairs.json` equal) | | | | **yes** (A1, by construction) |
| 2 | not generic: pairs move with the portfolio | cannot be shown | — | 25 shared with v8, +1 (choppy calm long, rise without cost) | 25 = v8's 25 | 25 = v8's 25 | **weak**: the pairs barely move between versions (below, reading 2); the behaviour's words were not compared |
| 2 | needs information | 8 of 47 | 0 of 25 (and 0 of 25) | 0 of 26 | 0 of 25 | 0 of 25 | yes (A4) |
| 3 | hand check agrees | yes | choppy calm long, hedge: points by fall −6.30, −6.04, −5.23, 0, 0, lost in 3 of 5, room; rise without cost: share 10.8 %, 27.2 %, 42.9 %, 0, 0 against 8.2 % the rest, rarer in 2 of 5, no room: the code agrees | | | | **yes** |
| 3 | keeps some, rejects some | 38 of 38 kept | **25 of 48** kept, 23 refused | 26 / 22 | 25 / 23 | 25 / 23 | **yes** (A1) |
| 3 | by position (v8; same on v14, v21) | — | both ways 2 kept / 10 refused; rise without cost 9 / 3; rise with cost 12 / 0; hedge 2 / 10 | rise without cost 10 / 2 | | | |
| 3 | falling agitated long, rise without cost, has room on v8 | no (6.84 % vs 6.49 %, pooled) | **room**: rarer in 4 of 5 falls | room | room | room | **yes** (A2) |
| 4 | same seed, same order | identical | identical (twice) | identical | identical | identical | **yes** |
| 4 | finds placed (A5) | 21 of 113 | **113 of 113**, in 352 placements; tries placed: 787 placements of 224 ideas | | | | yes |
| 4 | the chance differs between boxes | about 4 % everywhere | overall rate (352+1)/(787+2) = 0.447; box rates from 17/58 = 0.29 (falling calm short) to 7/7 (rising calm short) | | | | yes |
| 4 | finds the judge says strengthen | v8 3 of 21 | **17 of 113** (15 held, read by remove) | 16 of 113 (18 held) | 16 (17 held) | 15 (17 held) | |
| 4 | 1,000-draw mean rank, first and last box | rising calm long last, 11.97 | first choppy agitated long 3.92; last rising calm short 10.60 (7 finds of 7 tries, all negative); rising calm long 8.10 | first choppy calm short 3.73; last rising calm short 10.84 | choppy agitated long 4.03; rising calm short 10.75 | choppy calm short 3.86; rising calm short 10.96 | the order follows the gains, not the rates |
| 4 | top direction (seed 20261214) | v8 choppy calm long hedge; v24, v21 choppy calm long both ways; v14 rising agitated long hedge | H016 choppy agitated short, rise without cost (+0.54) | H017 the same box (+0.64) | H016 the same (+0.64) | H016 the same (+0.27) | the same box on every case |
| 4 | out of time: ranks at all | **no** (0 finds, Beta(0, ...)) | **yes**: 696 placements of 170 ideas, 273 find placements, rate 0.393; same seed identical (twice) | | | | yes (A3) |
| 4 | out of time: boxes where later research found a strengthening find rank in the upper half | not testable | **2 of 5** (choppy agitated long 2nd, falling calm short 3rd; rising agitated long 8th, falling agitated long 9th, choppy calm long 10th of 12, 1,000-draw means) | | | | **no better than chance**, as expected (outcome 4) |

### What the readings show
1. **A1 and A2 did what they were written for:** the same facts give the same pairs (25 of 25), room refuses about half
   of the grid on every case, and the night's success box has room on v8.
2. **The pairs hardly move between versions (25 shared of 25-26):** the room rules decide mostly by which falls a box is
   present in, and falls 2 to 5 are short (6 to 92 coin-days): a box absent from a short fall counts as rarer there
   (share 0 below its share the rest of the time), so rise without cost passes for 9-10 of 12 boxes; hedge and both
   ways pass only where the held strategies lost in 3 of the 5 falls (choppy calm long and rising calm long, on every case). The rule is
   the one decided; what "rarer" means when the box is absent from a fall that lasts a few days is a question for the
   designer (noted, not changed).
3. **A5 places every find but biases the rate:** a try is placed only if its book is in the register, and books are
   mostly made for confirmed ideas: of 2,039 tried ideas, 1,606 have no book (not placed) and 209 have one with no box
   at the PLACE presence; finds have a book far more often than failures, so the overall rate reads 0.447 (before: 0.04). The chances
   are therefore high everywhere and the order is set by the gain draws, as the 1,000-draw means show (the box with
   7 finds of 7 tries ranks last, its finds all lose). Placing the failed tries needs where they held positions, which
   only their own runs record (the fold records), not the register.
4. **One book counts in several boxes** (787 placements for 224 ideas, 3.5 each): a find adds its gain to every box
   where its record holds positions, as rule 1 says.
5. **The single draw and the means differ:** with seed 20261214 the top box is choppy agitated short on all four
   cases; over 1,000 draws it is choppy agitated long (v8, v14) or choppy calm short (v24, v21): the gains of a box with
   2 to 4 finds swing the draw.

### Against the designer's bar ("good enough")
Steps 1 and 4 reproducible on every case: yes. Step 2 inside its frame on every case: yes; not generic: weak (reading 2).
Step 3 discriminating: yes, on every case. Open defect that changes a direction's box or theme: none known; reading 3
(the rate's bias) changes the chances, not the order the gains set; the designer's call.

## Results, after A6 (v8 only, seed 20261214)
| | Before A6 | After A6 |
|---|---|---|
| counts the chance reads | 787 placements, 352 find placements (two populations) | 2,039 tried ideas, 113 finds (one population) |
| the overall rate | 0.447 | (113 + 1) / (2,039 + 2) = **0.056** |
| the chance drawn (seed 20261214) | 0.25 to 0.99, per box | **0.051**, one for every box |
| same seed, same ranking | identical | identical (twice) |
| top 3 directions (seed 20261214) | H016, H017 choppy agitated short (+0.54); H007 rising agitated short (+0.47) | H020, H021 falling calm short, rise without / with cost (+0.10); H012 choppy calm short, rise without cost (+0.02) |
| 1,000-draw mean rank, first 3 | choppy agitated long 3.92, choppy calm short 4.29, falling calm short 4.58 | choppy agitated long 3.62, choppy calm short 4.25, rising agitated short 5.18 |
| last | rising calm short 10.60 | rising calm short 9.35 |
Reading: as expected, the chance is about 0.05 and the same for all; the order comes from what a find adds. The
1,000-draw order barely moves (the first two and the last are unchanged; falling calm long goes from 6th to 10th, its
many losing finds now weigh with the same chance as the others); the expected gains shrink about tenfold (0.54 → 0.10
for the top direction), so they now read as points expected per campaign.

## The live campaign (`live_20261214`, live v8, after A1-A6)
Run as a real campaign: the chain from step 1 (facts recomputed: identical to v8a's), a fresh seed from the clock,
**1923686338** (recorded in `rank/live_20261214_run/ranking.json`), nothing picked or redrawn. 25 of 48 pairs with
room; 25 hypotheses written, 0 set aside; model spend 0.6375 USD (of 1). Directions, themes and commands:
`reasoning/directions/live_20261214_run/` (`report.md`). Chance drawn: 0.052 for every box. Top 3:
| Rank | Hypothesis | Box, position | Theme (one line) | Expected gain (draw) |
|---|---|---|---|---|
| 1 | H016 | choppy agitated, short; rise without cost | sharp rallies in agitated ranges are short-covering bursts that fade (price + volume) | +0.036 (gain drawn +0.69) |
| 2 | H017 | choppy agitated, short; rise with cost | an agitated range that breaks its low on heavy volume turns into a fast decline (price + volume) | +0.036 (+0.69) |
| 3 | H014 | choppy agitated, long; rise without cost | sharp down swings in agitated ranges overshoot and are bought back (price) | +0.008 (+0.15) |
Of the 25, 6 have a positive draw (choppy agitated short and long, falling calm short); 19 negative.
