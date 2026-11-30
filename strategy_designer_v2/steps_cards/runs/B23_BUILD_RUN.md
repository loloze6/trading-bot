# B23_BUILD (2026-11-29): the regime built into the workflow, and its proofs (written before the proofs)

**The operator (2026-11-29):** the go for B23 (the designer's brief: the rule as one shared calculation, the agitation
component in the bot, step 3 building the regime, the renaming in one pass, the regime's measures after each
backtest). Budget: the model calls of one step 3 capture (fixed answer) and of `b23_proof_run` (one idea through
`run_idea`); no loop, no night run; the final coins are not used.

## Purpose
One question: **does the workflow now read, build and measure the regime of `common/regime.md` exactly, and does it
leave unchanged what it did for an idea that names no regime?**

Why: the regime picture (`runs/REGIME_PICTURE_RUN.md`, third round) chose the rule; the legacy profile's states lasted
3 to 4 days. A build is proven by rerunning fixed inputs and comparing files, not by reading the code.

## Method
Scripts in `runs/b23_build/`; each reads closes only, up to each bar (why this cannot leak: every state and age uses
closes up to its own bar's close).
1. `proof_rule.py`: `common/regime.py` against `topics/57_review/regime/round3.py`, day by day, BTC, ETH, ADA daily.
2. `proof_component.py`: the bot's `VolatilityMedianAgeComponent` and `MovingAverageAgeComponent`, handed the rows up
   to each bar as the engine does, against the shared ages; the component step's standard checks; the bot's suite.
3. `proof_engine.py`: one config per state (rising, falling, choppy, agitated, calm, falling calm) from one plan, run by
   step 4 on the real engine; per bar, the bars where the strategy may hold a position (the detector's slot is not the
   flat one) against the bars the shared calculation puts in that regime.
4. Records: `rename_records.py` (one script, counted before it rewrites), `proof_records.py` before and after (the
   regime map, the target box rule's table, the earlier ideas each box takes, the side pass's ideas, the idea fields
   step 3 reads), the word "profile" read as "regime".
5. No regime: step 3's code before and after the build on one idea with a fixed model answer
   (`step3_fixed_answer.py`), then step 4's code before and after on the plan it wrote, compared file by file.
6. `b23_proof_run`: one real idea that names a regime, through `run_idea` end to end (its own purpose below).
7. The portfolio: the combine step's update with the new boxes, without publishing a version, against v6.

## Expected outcomes
| # | Outcome | Shown by | What it would mean |
|---|---|---|---|
| P1 | The rule is exact | 0 day differs from round3 on the days the rule has its history | the shared calculation is the reference |
| P2 | The component is exact | 0 bar differs; checks and suite pass | the bot reads the agitation as the rule |
| P3 | The engine holds positions only inside the regime | 0 bar differs on each of the 6 configs | step 3's mechanism carries the new rule |
| P4 | Nothing changes for an idea with no regime | the files identical but the named differences (the catalogue version; the regime measures) | the build is additive |
| P5 | The records' rename is clean | the readers' outputs identical, word for word, after the rename | the old records read the same |
| F | Any of these fails | the count of differences | stop, fix the general rule, rerun |

## During the run
- The cards' tests first failed on 9: the step 4 runner's tests use made-up bars without the engine's columns (the
  regime measures were left out of them by one fixture, and a test of the section added), and one step 1 test whose
  "unknown key" had become a real key by the rename (it now uses another word).
- The rule's agitation and trend order was set to the legacy order (calm before agitated; rising, choppy, falling), so
  that the regime map's rows keep their order.

## Reading
(2026-11-30, about 01:45 Paris; the scripts' outputs in this file; the files compared are in the session's scratch
folder, not committed)

**Outcome: P1 to P5 all held.**

| Proof | Counts |
|---|---|
| P1 the rule | trend 4,568 / 3,905 / 2,763 days (BTC / ETH / ADA), regime 4,313 / 3,650 / 2,508 days: 0 differ. The reference labels 20 trend days (and 19 regime days on ETH and ADA) before the rule's history: it counts the days before the 200-day mean exists as "under"; the rule says unknown there |
| P2 the component | agitation 4,313 / 3,650 / 2,508 bars, trend 4,568 / 3,905 / 2,763 bars: 0 differ. Standard checks: every check passed (146 classes). Bot's suite: 1,694 passed, 16 skipped (1,692 before) |
| P3 the engine | rising 8,156 bars compared (3,576 in the regime), falling 8,156 (3,028), choppy 8,156 (1,552), agitated 7,913 (2,854), calm 7,913 (3,621), falling calm 7,913 (1,442): 0 differ; 0 bar in a position outside the regime (horizon 1 bar). BTC, ETH, ADA on folds A to D (ADA 19 of 24 windows: no data on the venue for 5) |
| P4 no regime | step 3 (idea 039-01, fixed answer captured once, 0.99 USD): 4 files, identical but the plan's `catalogue:` version line (the catalogue has the new row). Step 4 on its plan, 6 coins x 24 windows: 795 files compared, 602 identical; the 193 others differ only by run ids, creation times, temporary paths and the git "dirty" flag in manifest.json (the old code ran while the tree was clean), and run.md by the regime section; one file new: regime_measures.json |
| P5 the records | 2,425 files rewritten by `rename_records.py` (1,930 header lines `profile:`, 485 plan lines `Profile:`, 5 json keys, 5 csv columns); 0 file in `backtests/`. Readers before and after: the target box rule's table, the earlier ideas of the 12 boxes, the side pass's ideas, the idea fields step 3 reads (6,864 idea files): identical. The regime map: identical but 2 header lines (the definitions' file, the column's name) |
| Cards' tests | 266 passed (260 before; 6 new) |
| b23_proof_run | R1, 1.47 USD (`B23_PROOF_RUN.md`) |

**The portfolio with the new boxes** (`b23_build/portfolio_new_boxes.py`, v6's 133 candidates through the same rules
and measures, nothing published; `portfolio_new_boxes.json`):
| | v6 as stored | the new boxes |
|---|---|---|
| Strategies kept | 11 | the same 11 (weights 0.11 to 0.17, against 0.14 to 0.25) |
| Sharpe | 1.914 | 1.898 |
| Yearly return | +21.0 % | +15.5 % |
| Worst fall | 9.7 % | 7.5 % |
| Falling years | 2025 (-1.7 %) | 2025 (-1.1 %) |
The boxes move (9 of 11 books change boxes; e.g. 005-02.g1 from rising/falling agitated to choppy/falling calm): the
new rule places days differently. The weights are lower (they sum to 1.33, against 1.87), which lowers the return
and the worst fall alike; why the weights fall was not measured.

**Untested:** other bar sizes (the lengths multiplied by the bars per day; the agitation component's speed on hourly
bars, a year of hourly swings ranked at every bar, not measured); the stored records of step 7's model answers
(`result.json`, `analysis.md`) and the briefs' bodies keep the word "profile" (no reader reads a field there).

**Step back.** The build does what the definition says, and nothing else changes for an idea without a regime. What
it changes elsewhere: the detector's warm-up is 950 days (790 before), so a new draw has fewer drawable coins (AVAX
6 of 14 check windows, needs 7) and a plan naming a regime leaves more windows out on young coins.
