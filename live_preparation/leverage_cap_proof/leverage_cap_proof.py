"""The cap's and fall.json's proof (topic 70, strategy_designer_v2/steps_cards/topics/70_structuring-leverage.md): one
backtest-mode run of v8's 12-coin folder on window w30, fixed inputs (the research's price files, Kraken's steps as
recorded on 2026-12-03), as the safety stop's proof, written under a given root.

    VENV_PYTHON live_preparation/leverage_cap_proof/leverage_cap_proof.py ROOT NAME ['{"max_leverage": 3, ...}']

The optional JSON is added to a copy of the folder's portfolio.json; absent, the folder runs as it is.
Why this cannot leak: it runs the backtest mode; the cap and the fall read only the hour's decided targets and totals."""
import json, shutil, sys
from pathlib import Path
HERE = Path(__file__).resolve().parent
BOT = HERE.parents[1] / "trading-bot"
sys.path.insert(0, str(BOT))
from live.portfolio_run import run_backtest_mode  # noqa: E402

root, name = Path(sys.argv[1]), sys.argv[2]
extra = json.loads(sys.argv[3]) if len(sys.argv) > 3 else {}
src = BOT / "portfolios" / "v8_12coins"
if extra:
    tmp = root / f"_folder_{name}"
    shutil.copytree(src, tmp)
    doc = json.loads((tmp / "portfolio.json").read_text())
    (tmp / "portfolio.json").write_text(json.dumps({**doc, **extra}, indent=1) + "\n")
    src = tmp
raw = json.loads((HERE.parent / "parameters" / "steps_2026-12-03.json").read_text())
steps = {f"{c}USD": v["step"] for c, v in raw.items()}
print(run_backtest_mode(str(src / "portfolio.json"), name, "own", "windows", "w30-w30", 10000.0, steps,
                        root=root, workers=4))
