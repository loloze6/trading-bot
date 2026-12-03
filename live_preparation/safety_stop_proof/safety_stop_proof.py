"""The safety stop's proof (03_safety_stop.md): one backtest-mode run of v8's 12-coin folder on window w30, fixed inputs (the
research's price files, Kraken's steps as recorded on 2026-12-03), written under a given root.

    VENV_PYTHON live_preparation/safety_stop_proof/safety_stop_proof.py ROOT NAME [STOP_FALL|none]

STOP_FALL: absent or "none" runs the folder as it is; a number writes a copy of the folder with "stop_fall" set.
Why this cannot leak: it runs the backtest mode; the safety stop reads only the account's total after the orders."""
import json, shutil, sys
from pathlib import Path
HERE = Path(__file__).resolve().parent
BOT = HERE.parents[1] / "trading-bot"
sys.path.insert(0, str(BOT))
from live.portfolio_run import run_backtest_mode  # noqa: E402

root, name = Path(sys.argv[1]), sys.argv[2]
stop_fall = sys.argv[3] if len(sys.argv) > 3 else "none"
src = BOT / "portfolios" / "v8_12coins"
if stop_fall != "none":
    tmp = root / f"_folder_{name}"
    shutil.copytree(src, tmp)
    doc = json.loads((tmp / "portfolio.json").read_text())
    doc = {**doc, "stop_fall": json.loads(stop_fall)}
    (tmp / "portfolio.json").write_text(json.dumps(doc, indent=1) + "\n")
    src = tmp
raw = json.loads((HERE.parent / "parameters" / "steps_2026-12-03.json").read_text())
steps = {f"{c}USD": v["step"] for c, v in raw.items()}
print(run_backtest_mode(str(src / "portfolio.json"), name, "own", "windows", "w30-w30", 10000.0, steps,
                        root=root, workers=4))
