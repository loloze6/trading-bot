# strategy_designer_v2

The workflow lives in `steps_cards/`. Start with `steps_cards/HOW_WE_DESIGN_A_CARD.md`.

| Folder of `steps_cards/` | What it is |
|---|---|
| `01_brief` to `07g_patterns` | the research steps, one card each (there is no 07f) |
| `orchestration/` | the functions that chain the steps (`run_idea`, `loop`, `run_brief`, ...) and build the portfolio (`common_record`, `combine`) |
| `reasoning/` | the reasoning layer: why the portfolio loses money, what a new strategy must do, and the judge of a research run's ideas |
| `components/` | the components step: builds the measures a test plan lacked |
| `common/` | shared definitions (and the code they share) |
| `run_viewer/` | a page of the research runs |
| `runs/` | the runs' and builds' records (`INDEX.md`) and their working files |
| `topics/` | improvements, open and decided (`NEXT_STEPS.md`) |

The earlier draft of the workflow (run.py, steps/, tries/, runs/, records/, briefs/, the night of 2026-11-06, the
guided tour and its review, STEPBACK.md, CHANGES.md) was removed on 2026-11-16 as obsolete. It is in git at commit
`0594a78`: `git show 0594a78:strategy_designer_v2/<path>`.
