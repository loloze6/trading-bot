# Reasoning: why the portfolio loses money, and what a new strategy must do about it (topic 72)

**Scope (the operator, 2026-12-16): the reasoning workflow is a loss-remediation workflow.** It starts from "why does
the portfolio lose money?" and works on one lever of a stronger portfolio: losing less in the portfolio's worst falls
(the falls that set its size). The other lever, earning more, is not covered.

**The question (R1, the operator, 2026-12-10): "How can we build a stronger portfolio?"**: standard, for any portfolio,
any time; never a question tied to a date or a decline. **Why it exists (R2):** the research workflow runs a brief and
builds the portfolio; the layer answers the third move: what the next research run should look for. **Where it sits
(R3):** on top of the research workflow (steps 1 to 7, `../orchestration/`) and the portfolio's creation (`combine`).
**What it does not do (R4):** "resoning is supposed to give direction to research workflow. Not challenging the whole
workflow or the portfolio creation logic". It changes nothing that trades.

## Today's chain (2026-12-16): code only, no model call
| Step | Folder | Question | Reads | Writes (`<step>/<C>_run/`, C a campaign) |
|---|---|---|---|---|
| the facts | `facts/` | when the portfolio loses money, what exactly happened? (for the operator; no step reads its files) | the portfolio in the sizing's frame, explore half (2016-2021) | `days.csv`, `facts.json`, `facts.md` |
| 1. the why | `why/` | why does the portfolio lose money? a chain of measured "because", down to an element of the held strategies' design | the engine's full records of the held strategies (`why/records/`, not in git), explore half | `chain.json`, `chain.md` |
| 2. the need | `need/` | what does the portfolio lack so that the cause weighs less? one metric (the why's level-1 loss in the 5 worst falls), its target, its split | `why/C_run/chain.json` | `need.json`, `need.md` |
| 3. the direction | `direction/` | what must a new strategy do, and where? the requirements and the same in words | `chain.json`, `need.json` | `direction.json`, `direction.md`, `research.txt` (the words), `command.md` (the research run's command) |
| (the research run) | `../orchestration/run_brief/` | the research workflow, on the direction's words | `research.txt` | the run's files; with `--need C`, `../orchestration/loop/<run>/need.json` |
| 4. the judge | `check/` | does this idea reduce the cause the why found? | `need.json`, `chain.json`, the idea's chart file | `check/C_run/<name>.json`, `.md`; inside a run, `../orchestration/run_idea/<run>/judge/<idea>.json` |

The judge runs inside a research run only when the run was started with `run_brief --need C`
(`check/helper/in_run.py`): then every idea the run backtests is judged after its backtest, whatever steps 5 and 6 say;
line 7.d and `select_next` read the answer. A run started without `--need` judges nothing. The command the direction
writes (`command.md`) passes `--need C` (since 2026-12-18, commit `46f20845dbc`); the research loop's conductor does not
(its runs target a box by the older direction: the reasoning layer is not wired into the loop).
```
VENV reasoning/facts/helper/facts.py --campaign C [--portfolio P]
VENV reasoning/why/helper/why.py --campaign C [--portfolio P]
VENV reasoning/need/helper/need.py --campaign C
VENV reasoning/direction/helper/direction.py --campaign C [--budget USD]
python3 orchestration/run_brief/helper/run_brief.py --run NAME_run --theme "$(cat reasoning/direction/C_run/research.txt)" --need C --data-use 2 --budget USD --python VENV
VENV reasoning/check/helper/check.py --campaign C (--key KEY ... | --chart CHART.csv.gz ... | --register) [--name N] [--out F]
```
VENV is the pinned environment (`../common/pinned_environment.md`). P defaults to the live portfolio,
`trading-bot/portfolios/v8_24coins/portfolio.json`. The live portfolio's arithmetic is one module,
`../common/portfolio_book.py`.

## The operator's tools (2026-12-10; called by hand, not by the chain)
| Folder | What it does | Today |
|---|---|---|
| `comparison/` | runs one comparison specification on the records (`../common/comparison.md`); its functions (`falls_of`, `market_regime_prev`, `sources_of`) are also imported by facts, why and the judge | built and proven 2026-12-10 |
| `judge/` | **the change judge**: judges one change to the portfolio (add, modify, remove) on its return at the accepted fall, over a band of settings (`../common/change.md`); not the chain's judge (`check/`) | built and proven 2026-12-10; called by `replay/` |
| `replay/` | runs one rule of the workflow again with one setting changed (step 5, admission, sizing, regime) and judges the portfolio it gives (`../common/replay.md`) | the frame and its four parts built, each with its proof (`replay/validation/`) |
| `information/` | the catalogue of what a strategy can read, by kind, coin and history (`../common/information.md`) | built 2026-12-10; read by no step of today's chain |
```
VENV reasoning/comparison/helper/compare.py SPEC.json --out RESULT.json
VENV reasoning/judge/helper/judge.py CHANGE.json --out RESULT.json
VENV reasoning/replay/helper/replay.py SPEC.json --out RESULT.json
VENV reasoning/information/helper/catalogue.py [--data DIR] [--out DIR]
```

## Earlier designs (replaced; nothing in today's chain calls them; their removal is row b1 of `../runs/NIGHT_20261218_CLEAN_UP_RUN.md`)
| Design | Folders | Replaced by |
|---|---|---|
| 2026-12-10, the cycle: diagnose, write hypotheses, plan a test, compare, read, challenge | `cycle/`, `plan_test/`, `read_test/`, `challenge/` | the 2026-12-13 design |
| 2026-12-13: diagnosis → hypotheses → the need by market type → rank, chained by `directions/` | `diagnosis/`, `hypotheses/`, `room/`, `rank/`, `directions/` | today's chain (the operator, 2026-12-15, topic 72: "the layer's order: fact, why, need, how"); `facts/` still imports `room/helper/room.py`'s `observations` |
| 2026-12-16 night: the how, the box, the theme | `how/`, `box/`, `theme/` | `direction/` (the operator, 2026-12-16: the how and the theme merged; the box absorbed by the why's "on which coins" level) |

## The layout (every step and tool)
`card.md`, `helper/` (the code and its tests, `test_<module>.py`), `validation/` once validated, `<campaign>_run/` (a
campaign's outputs). The facts, the why, the need, the direction and the judge have no `validation/` yet.
