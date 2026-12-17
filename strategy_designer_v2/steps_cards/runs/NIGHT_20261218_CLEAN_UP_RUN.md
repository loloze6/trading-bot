# Night of 2026-12-18, session F: the clean-up (documentation as-is, structure, names)

## State (updated at each stage)
2026-12-17 23:40 UTC: started. Branch `night20261218-clean-up` from the working branch `ccr-6624e33e-aakrpv` at
`1ba472b8d50`. Stage 1 (the picture) in progress. Nothing done yet. Next: the picture, then the list.

## The need
**Make the live trading (the portfolio and its coins) stronger: a higher yearly return at the accepted worst fall, on
years not used to choose.**

This session's own need: the repository says only what is true today, each thing is in one place named after what it
is, and every step and function follows the same layout. The operator (verbatim): "one last idea of session : cleaning
restructuring, standardization of the code. Knowing we made several improvments this week, might be good to step back
on what was documented and ensure it only reflect the as-is features. Plus checking and moving folder and code in a
structured way. Ensuring the naming/convention/cards are clean."

How it serves the night's need: a repository that says only what is true lets the next sessions build on the right
rule the first time (no session reads a replaced step's card and follows it).

## Purpose and expected outcomes (before starting)
| Outcome | Reading |
|---|---|
| (a) the picture measured, the list written, the safe parts done on this branch in separate commits, the tests as before | the list and the branch go to the operator for approval |
| (b) the picture and the list, but the moves too risky with five branches open | the list waits for the merges |
| (c) a fault found in a rule | listed under "found, not touched" |

Limits: no move or rename under `trading-bot/`, `orchestration/{combine,select_next,loop,run_idea,run_brief}`,
`components/`, `common/data_available.md`, `01_brief`, `02_ideation`, `03_test_plan` or the steps' prompts tonight
(other sessions change them); no run record or result deleted; nothing in `archive/`; no change of behaviour.

## Journal (UTC)
- 23:40 started; read CLAUDE.md, HOW_WE_DESIGN_A_CARD.md, the night's plan, the brief. A pinned venv built in the
  session's scratch folder (`trading-bot/requirements.txt`, pandas 2.3.3).
- 23:46 **the cards' tests before any change** (`pytest -q strategy_designer_v2/steps_cards -n 4`, 8 min 21 s):
  **652 passed, 5 failed, 2 skipped**. The 5 failures are the known v8 reference numbers
  (`common/test_portfolio_book.py` x2, `reasoning/judge/helper/test_judge.py` x1, `reasoning/replay/helper/test_part_sizing.py` x2;
  `NIGHT_20261217_RUN.md`, "the records and the reference no longer agree"); the 2 skipped are the night-merge tests
  that need commits absent from a clone (the "7 known" of the brief: 5 failures + 2 skipped here).
